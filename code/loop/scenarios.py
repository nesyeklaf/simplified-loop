"""Interleave real TLC paths. The scheduling assumptions here are not Quint invariants."""
from collections import defaultdict, deque
from itertools import product
from audit import check, read_dot, projection, distances

def load_graph(cache, name, report):
    states, edges, start = read_dot(cache/name/(name+".dot"),report[name]["states"])
    steps=defaultdict(dict)
    for i,j in edges:
        a,b=states[i],states[j]
        event=b["via"]
        if projection(a)==projection(b) and a["via"]==event:
            if name=="Shared":
                for who in "AB":
                    k="effect"+who
                    if a[k]!=b[k]: event=who+":"+b[k]
                    if a["owes"+who]!=b["owes"+who]: event="Receipt"+who
            elif name=="Learning":
                if a["retained"]!=b["retained"]: event="Remember"
                elif a["methodChanged"]!=b["methodChanged"]: event="Adopt"
                else: event="Context"
        check(event not in steps[i] or steps[i][event]==j,("ambiguous action",name,event))
        steps[i][event]=j
    def trace(events, reject=False):
        pos=start
        path=[states[pos]]
        for k,event in enumerate(events.split()):
            if event not in steps[pos]:
                check(reject and k==len(events.split())-1,("missing step",name,events,event))
                return
            pos=steps[pos][event]
            path.append(states[pos])
        check(not reject,("forbidden path",name,events))
        return path
    return trace

def interleave(a,b,c,partial_order=True,capacity=True):
    # The Child is commissioned by both Parents. Its report unlocks each
    # parent. A receipt is enabled only after that Parent has noticed it.
    scripts=[s.split() for s in (a,b,c)]
    goal=tuple(map(len,scripts))
    begin=(0,0,0)
    def next_event(i,p):
        return scripts[i][p[i]] if p[i]<goal[i] else None
    def passed(i,p,event):
        return event in scripts[i][:p[i]]
    def holds(i,p):
        return next_event(i,p)=="Act"
    todo=deque([begin])
    seen={begin}
    rev=defaultdict(set)
    edges=0
    while todo:
        p=todo.popleft()
        check(sum(holds(i,p) for i in range(3))<=1,"overbooked execution")
        for i in (0,1):
            if passed(2,p,"Receipt"+"AB"[i]):
                check(p[i]>=scripts[i].index("Unblock")+2,"receipt before notice")
        for i in range(3):
            event=next_event(i,p)
            if not event: continue
            if i==2 and not all(passed(k,p,"Dependency") for k in (0,1)): continue
            if i!=2 and event=="Unblock" and not any(passed(2,p,e) for e in ("Stop","Satisfy")): continue
            if event.startswith("Receipt") and partial_order:
                k="AB".index(event[-1])
                if p[k]<scripts[k].index("Unblock")+2: continue
            if capacity and event=="Ready" and any(holds(k,p) for k in range(3)): continue
            q=tuple(n+(j==i) for j,n in enumerate(p))
            rev[q].add(p)
            edges+=1
            if q not in seen:
                todo.append(q)
                seen.add(q)
    check(goal in seen and len(distances([goal],rev))==len(seen),"schedule stuck")
    return len(seen),edges

def check_scenarios(cache,report):
    loop,shared,learning=(load_graph(cache,m,report) for m in ("Loop","Shared","Learning"))
    pre="Notice Want Formulate Affirm Define Gap Options "
    for trace in (loop,shared):
        for suffix in ("Decline","Affirm Define Match","Postpone Resume Notice Question Decline",
                       "Revise Formulate Decline","Reinterpret Want Formulate Decline"):
            trace(pre+"NewConflict "+suffix,True)
    decide=pre+"Compared Proceed "
    complete="Notice Verify Match Fits Satisfy Settle Close"
    learning("Remember "+decide+"Changed "+complete+" Adopt",True)
    for event in ("Failed","Partial","Act Notice Changed","Act Notice Verify Unknown"):
        learning("Remember "+decide+"Ready "+event+" "+complete+" Adopt",True)
    learn="Remember "+decide+"Ready Act "+complete+" Adopt"
    check(learning(learn)[-1]["sourceNotified"],"no method notice")
    # Delivery at an active source must invalidate its earlier plan.
    source=loop(decide+"Ready Changed Notice")
    check(source[-1]["stage"]=="Sensemaking" and not source[-1]["approved"],"old method still approved")
    shared(pre+"A:Supports Compared",True)
    shared(pre+"B:Supports Compared",True)
    shared(pre+"A:Supports B:Undermines Compared",True)
    shared(pre+"A:Supports B:Neutral Alternatives Options Compared",True)
    child=pre+"A:Supports B:Undermines NewConflict Affirm Define TradeOff Options A:Supports B:Undermines Compared Proceed Ready Act Notice Verify "
    success=child+"Match Fits Satisfy "
    stop=child+"Gap Options A:Neutral B:Neutral Compared Stop "
    shared(success+"ReceiptA Settle",True)
    shared(stop+"ReceiptB Settle",True)
    parent=decide+"Dependency Unblock Notice Verify "
    parents=[parent+"Gap Options Compared Proceed Ready Act "+complete,
             parent+"Gap Options Compared Stop Settle Release"]
    for script in parents: loop(script)
    schedules=[]
    for (outcome,base,end),receipts,(a,b) in product(
          [("Completed",success,"Close"),("Abandoned",stop,"Release")],
          ["ReceiptA ReceiptB","ReceiptB ReceiptA"],product(parents,repeat=2)):
        c=base+receipts+" Settle "+end
        check(shared(c)[-1]["status"]==outcome,"child did not finish")
        count,edges=interleave(a,b,c)
        schedules.append(dict(child=outcome,receipts=receipts,A=a.split()[-1],B=b.split()[-1],
                              states=count,edges=edges))
    for fault,reason in [({"capacity":False},"overbooked execution"),({"partial_order":False},"receipt before notice")]:
        try: interleave(parents[0],parents[0],success+"ReceiptA ReceiptB Settle Close",**fault)
        except ValueError as ex: check(str(ex)==reason,str(ex))
        else: raise ValueError("ineffective schedule test")
    def segment(replay,script,first,last):
        events=script.split()
        lo=events.index(first)
        hi=events.index(last,lo)+1
        def display(x):
            if x.get("methodChanged"): return "Method adopted"
            return x["stage"] if x["status"]=="Active" else x["status"]
        labels=[display(x) for x in replay(script)]
        return [(labels[k],events[k],labels[k+1]) for k in range(lo,hi)]
    delivered=success+"ReceiptA ReceiptB Settle Close"
    return dict(schedules=schedules, negativeControls=2, learning=learn, shared=delivered,
                excerpts={"assessment":segment(shared,delivered,"A:Supports","Compared"),
                          "receipts":segment(shared,delivered,"Satisfy","Close"),
                          "learning":segment(learning,learn,"Act","Adopt")})
