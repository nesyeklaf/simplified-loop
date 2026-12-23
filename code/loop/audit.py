"""Independent graph checks on TLC's dump. Only requirement: Python 3.10+."""
from collections import defaultdict, deque
import re
from pathlib import Path

TERMINAL = {"Completed","Abandoned","Dismissed"}
STAGES = ["Awareness","Sensemaking","Intent","Reflection","Success Criteria",
          "Gap Analysis","Exploration","Evaluation","Decision","Planning","Execution"]
FIELDS = "stage status intent reviewed criteria verified validated conflict committed due approved planned".split()

def check(test, note):
    if not test: raise ValueError(note)

def read_dot(path, count):
    states, edges, starts = {}, set(), []
    for line in path.open():
        edge = re.match(r'^(-?\d+) -> (-?\d+)',line)
        if edge:
            edges.add(edge.groups())
            continue
        node = re.match(r'^(-?\d+) \[label="(.*?)",(?:style|tooltip)',line)
        if not node: continue
        i, raw = node.groups()
        data = raw.replace(r'\"','"').replace(r'\n',' ')
        pairs = re.findall(r'(\w+) (?:=|\|->) ("[^"]*"|TRUE|FALSE|\d+|\{[^}]*\}|<<[^>]*>>)',data)
        def value(t):
            if t.startswith('"'): return t[1:-1]
            if t in ('TRUE','FALSE'): return t == 'TRUE'
            if t.startswith('{'): return frozenset(map(int,re.findall(r'\d+',t)))
            if t.startswith('<<'): return tuple(map(value,re.findall(r'\{[^}]*\}',t)))
            return int(t)
        states[i] = {k:value(v) for k,v in pairs}
        if 'style = filled' in line: starts.append(i)
    check(count == len(states) and len(starts)==1,(path,len(states),count,starts))
    check(all(a in states and b in states for a,b in edges),"incomplete graph")
    return states,edges,starts[0]

def distances(seeds,adj):
    d = dict.fromkeys(seeds,0)
    q = deque(d)
    while q:
        i = q.popleft()
        for j in adj[i]:
            if j not in d:
                d[j] = d[i]+1
                q.append(j)
    return d

def projection(x):
    return tuple(x[k] for k in FIELDS)

def audit(name,path,count,root,core=None):
    states,edges,start = read_dot(path,count)
    forw,rev = defaultdict(set),defaultdict(set)
    for i,j in edges:
        forw[i].add(j)
        rev[j].add(i)
    check(len(distances([start],forw))==count,"unreachable state in dump")
    out = {"states":count,"edges":len(edges)}
    terminal = {
      "Loop":lambda x:x["status"] in TERMINAL,
      "System":lambda x:x["status"] in TERMINAL,
      "Shared":lambda x:x["status"] in TERMINAL,
      "Review":lambda x:x["chosen"]!=0,
      "Graph":lambda x:len(x["retired"])==3,
      "Learning":lambda x:x["status"] in TERMINAL
    }[name]
    ends = {i for i,x in states.items() if terminal(x)}
    d = distances(ends,rev)
    check(len(d)==count,(name,"no exit",next((x for i,x in states.items() if i not in d),None)))
    out["maxShortestExit"] = max(d.values())
    if name!="Learning":
        check(ends=={i for i in states if not forw[i]},(name,"unexpected halt or terminal move"))
    vals = list(states.values())
    if name=="Review":
        check({x["chosen"] for x in vals}=={0,1,2,3},"unreachable version")
        check(any(0<x["reviewed"]<x["version"] for x in vals),"no stale review")
        check(all(x["chosen"] in (0,x["version"]) for x in vals),"wrong revision")
    if name=="Graph":
        check(any(len(x["parents"][2])==2 for x in vals),"no shared child")
    if name in ("Loop","System","Learning","Shared"):
        check({x["stage"] for x in vals}==set(STAGES),"stage missing")
        check({x["status"] for x in vals}==TERMINAL|{"Active","Deferred","Blocked","Achieved","Abandoning"},"state missing")
    if name=="System":
        check(any(x["owner"]=="Delegate" and x["status"]=="Completed" for x in vals),"delegation useless")
        check(any(not x["parentA"] and not x["parentB"] and x["status"]=="Completed" for x in vals),"orphan cannot finish")
    if name=="Learning":
        check(any(x["methodChanged"] and not x["relevant"] for x in vals),"no persistent learning")
    if name=="Shared":
        effects={"Supports","Neutral","Undermines"}
        pairs={(x["effectA"],x["effectB"]) for x in vals if x["stage"]=="Decision" and x["status"]=="Active"}
        check(pairs=={(a,b) for a in effects for b in effects},"missing effect pair")
        check({(x["owesA"],x["owesB"]) for x in vals if x["status"]=="Abandoning"}==
              {(a,b) for a in (True,False) for b in (True,False)},"missing receipt order")
        out["decisionPairs"]=len(pairs)
    if name=="Learning":
        # Independent trace monitor. Approval or an interrupted trial cannot
        # substitute for observing the effect of this Act.
        seen=set()
        todo=[(start,False)]
        while todo:
            i,tested=todo.pop()
            if (i,tested) in seen: continue
            seen.add((i,tested))
            a=states[i]
            check(not a["methodChanged"] or tested,"untested adoption")
            for j in forw[i]:
                b=states[j]
                same=projection(a)==projection(b) and a["via"]==b["via"]
                event=b["via"]
                keep=event in "Notice Validate Verify Match Fits Satisfy Settle Close".split()
                todo.append((j,tested if same else event=="Act" or tested and keep))
        out["monitorStates"]=len(seen)
    routes = defaultdict(set)
    lean = set()
    for i,j in edges:
        a,b = states[i],states[j]
        if name=="Graph":
            old,new=a["retired"],b["retired"]
            check(old<=new and len(new-old)<=1,"cascading retirement")
            for r in new-old:
                for k,ps in enumerate(a["parents"],1):
                    check(b["parents"][k-1] == (set() if r==k else ps-{r}),"lost other parents")
                    if k in a["parents"][r-1] or r in ps:
                        check(k in b["inbox"],"silent disconnect")
            continue
        if name=="Review": continue
        event=b["via"]
        same=projection(a)==projection(b) and a["via"]==event
        if name=="Learning":
            check(not a["retained"] or b["retained"],"forgotten")
            check(not a["methodChanged"] or b["methodChanged"],"lost learning")
            if same: continue
        if name=="Shared":
            old=a["owesA"],a["owesB"]
            new=b["owesA"],b["owesB"]
            if same:
                if old!=new:
                    check(a["status"] in ("Achieved","Abandoning") and sum(old)==sum(new)+1,"bad receipt")
                else:
                    check(a["stage"]=="Evaluation" and a["status"]=="Active" and
                          sum(a[k]=="Unknown" and b[k]!="Unknown" for k in ("effectA","effectB"))==1
                          and all(a[k]=="Unknown" or a[k]==b[k] for k in ("effectA","effectB")),"bad assessment")
                continue
            check(new==((True,True) if event=="Proceed" else old),"lost promise")
            if event=="Settle": check(not any(old),"missing receipt")
            if event=="Compared":
                pair=a["effectA"],a["effectB"]
                check("Unknown" not in pair and ("Undermines" not in pair or a["conflict"]),"incomplete comparison")
                check(pair==(b["effectA"],b["effectB"]),"lost comparison")
            else: check(b["effectA"]==b["effectB"]=="Unknown","stale comparison")
        if name=="System":
            check(not (a["owner"]!=b["owner"] and not a["offered"]),"unaccepted delegation")
            if a["parentA"]!=b["parentA"] or a["parentB"]!=b["parentB"]:
                check(b["alert"] and same,"cascade")
            if same: continue
            if a["alert"]:
                check(not b["alert"] and (b["stage"]=="Awareness" or event=="MoreDue"),"missed notice")
            elif event!="BlockedBySeam":
                allowed = a["grant"]=="Ready" or (a["grant"]=="NeedsConsent" and a["owner"]=="Principal")
                check(allowed and not a["offered"],"unauthorized transition")
        if event=="Gap": check(not a["verified"],"contradictory comparison")
        if not a["reviewed"] and b["reviewed"]:
            check(a["stage"]=="Reflection" and a["status"]=="Active","review bypass")
        if event in ("NewConflict","Conflict","Reconsider"): check(b["conflict"],"unrecorded conflict")
        if a["conflict"] and not b["conflict"]:
            check(event in {"Proceed","ChangeIntent","Inaction","Reject","Stop"},"silent conflict loss")
            check(a["stage"]=="Decision" and a["status"]=="Active","unresolved trade-off")
        if a["due"] and not b["due"]: check(event=="Settle","silent release")
        if b["status"]=="Abandoned": check(a["status"]=="Abandoning" and not a["due"],"unsafe stop")
        if b["status"]=="Completed": check(a["status"]=="Achieved" and not a["due"],"premature closure")
        if event in {"Act","Failed","Partial"}: check(a["planned"] and a["approved"],"unplanned action")
        if event in {"Want","Reframe","Formulate","ChangeIntent","Revise"}:
            check(not any(b[k] for k in ("verified","validated","criteria","reviewed","approved")),"stale evidence")
        if name!="Loop": continue
        def display(x): return x["stage"] if x["status"]=="Active" else x["status"]
        routes[event].add((display(a),display(b)))
        lean.add((a["reviewed"],a["stage"]=="Reflection" and a["status"]=="Active",
                  event in {"Want","Reframe","Formulate","ChangeIntent","Revise"},b["reviewed"],
                  b["stage"] in {"Decision","Planning","Execution"},b["status"] in TERMINAL,
                  b["due"],b["status"]=="Completed",b["verified"],b["validated"],
                  a["conflict"],event=="NewConflict",a["stage"]=="Decision" and a["status"]=="Active" and
                  event in {"Proceed","ChangeIntent","Inaction","Reject","Stop"},b["conflict"],b["status"] in TERMINAL))
    if core is not None and name in ("Loop","System","Learning","Shared"):
        keys={i:(*projection(x),x["via"]) for i,x in states.items()}
        observed={(keys[i],keys[j]) for i,j in edges if keys[i]!=keys[j]}
        if name=="Loop":
            core.update(observed)
        check(core and not core-observed,("missing core transitions",name,len(core-observed)))
        extras=observed-core
        for a,b in extras:
            check(name=="System" and (
                (a[:2]==("Awareness","Active") and b[:2]==a[:2] and b[-1]=="Changed") or
                (a[1]==b[1]=="Abandoning" and (b[-1]=="MoreDue" or
                 (a[-1]=="MoreDue" and b[-1]=="Settle")))),("unexplained extension",name,a,b))
        out["projectedCoreEdges"]=len(core)
        out["extraEdges"]=len(extras)
    if name=="Loop":
        # Check each eligible snapshot rather than just the union of routes.
        for i,x in states.items():
            events={states[j]["via"] for j in forw[i]}
            status=x["status"]
            if status=="Active":
                if x["stage"]=="Awareness": check(events=={"Notice"},"entry bypass")
                else: check({"Changed","BlockedBySeam"}<=events,"missing interrupt")
            if status in ("Deferred","Blocked"):
                check(events==({"Resume"} if status=="Deferred" else {"Unblock"}),"bad wake")
            if status in ("Achieved","Abandoning"):
                allowed={"Reopen"} if status=="Achieved" else set()
                allowed.add("Settle" if x["due"] else "Close" if status=="Achieved" else "Release")
                check(events==allowed,("wrong closure",events,allowed))
        expected=set(re.findall(r'(?:state|move)\("(\w+)"',(root/"Loop.qnt").read_text()))
        check(set(routes)==expected,("disabled or unexpected",expected^set(routes)))
        out["routes"]={k:sorted(v) for k,v in sorted(routes.items())}
        # A stopping episode has strict progress, provided a move is made.
        for i,x in states.items():
            if x["status"]=="Abandoning":
                check(d[i]==1+int(x["due"]) and all(d[j]<d[i] for j in forw[i]),"stop loop")
        # A retry needs a new observation, proposal, assessment or wake-up.
        # Removing those input edges must leave an acyclic internal protocol.
        inputs = set(("Notice Changed Resume Reopen Unblock Revise Reinterpret Reframe "
          "Why RepairCriteria Misses RethinkGap Alternatives NewConflict "
          "CompareAgain ChangeIntent Infeasible Reprice Replan").split())
        internal = {i:{j for j in forw[i] if states[j]["via"] not in inputs} for i in states}
        layers = 0
        while internal:
            sinks = {i for i,nexts in internal.items() if not nexts}
            check(sinks,("unexplained internal cycle",{states[k]["via"] for k in internal}))
            internal = {i:nexts-sinks for i,nexts in internal.items() if i not in sinks}
            layers+=1
        out["maxInternalSteps"]=layers-1
        out["newInputEvents"]=sorted(inputs)
        def witness(events):
            ids={start}
            for event in events.split():
                ids={j for i in ids for j in forw[i] if states[j]["via"]==event}
                check(ids,(event,events))
        prefix = "Notice Want Formulate Affirm Define "
        decide = prefix+"Gap Options Compared Proceed "
        act = decide+"Ready Act Notice "
        traces = [
          "Notice Ignore","Notice Defer Resume Notice Ignore",
          prefix+"Match Fits Satisfy Close",
          "Notice Want Formulate Conflict Define TradeOff Options Compared Reject",
          act+"Verify Match Fits Satisfy Settle Close",
          act+"Validate Fits Satisfy Settle Close",
          act+"Verify Match Misses Define Gap Options Compared Stop Settle Release",
          act+"Question Reconsider Define TradeOff Options Compared Stop Settle Release",
          decide+"Dependency Unblock Notice Verify Match Fits Satisfy Reopen Notice Verify",
          decide+"Ready Partial Notice Verify Unknown Notice Question Revise Formulate Affirm",
          decide+"Ready Failed Notice Verify Gap Options Compared ChangeIntent Formulate Conflict",
          prefix+"Gap Options Compared Inaction Notice Validate Fits Satisfy Close",
          prefix+"Gap Options NewConflict Affirm Define TradeOff Options Compared Reject",
          prefix+"Gap Options NewConflict Postpone Resume Notice Question Affirm Define TradeOff Options Compared Wait Resume Notice Verify TradeOff Options Compared Inaction"
        ]
        for trace in traces: witness(trace)
        out["witnesses"]=traces
    return out,sorted(lean)
