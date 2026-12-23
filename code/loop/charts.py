"""Render checked behavior, never a hand-maintained second transition graph."""
from collections import defaultdict, Counter
from pathlib import Path
import hashlib, json, re, subprocess, sys
import xml.etree.ElementTree as ET
from audit import STAGES, TERMINAL, check

ROOT=Path(__file__).resolve().parent
PREFIX="code/loop/"
STATUS=["Deferred","Blocked","Achieved","Abandoning"]
def sources():
    paths=[*ROOT.iterdir(), *(ROOT/"tests").glob("*.py")]
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths) if p.suffix in (".qnt",".lean",".py")}

def reference():
    # The independently written domain reference is a regression oracle:
    # deleting a whole event from Quint must not silently narrow coverage.
    rows=[]
    for line in (ROOT/"Transitions.md").read_text().splitlines():
        if line.startswith("## "):
            name=re.sub(r"^## (?:\d\d )?","",line)
            starts=STAGES[1:] if name.startswith("Interrupts") else [name]
        match=re.match(r"^- \*\*(\w+) → ([^.]+)\.\*\*",line)
        if match:
            event,target=match.groups()
            rows.extend((origin,event,target) for origin in starts)
    return Counter(rows)

def title(s):
    if s in STAGES: return f"{STAGES.index(s)+1:02}   {s}"
    return s

def node(key,label,main=False):
    if main: bg,fg,stroke="#154567","white","#154567"
    elif label in ("Reflection","Intent"): bg,fg,stroke="#F2EBFB","#512F78","#9563BB"
    elif label in ("Achieved","Completed"): bg,fg,stroke="#DCF5E8","#155337","#38956E"
    elif label in ("Decision","Abandoning","Abandoned"): bg,fg,stroke="#FFF0DB","#75420D","#BE7728"
    elif label not in STAGES: bg,fg,stroke="#EDF1F5","#364359","#728096"
    else: bg,fg,stroke="#E5F3FA","#133F60","#598FB5"
    return f'{key} [label="{title(label)}" fillcolor="{bg}" fontcolor="{fg}" color="{stroke}"];'

def render(lines,lr=False):
    head='''digraph Paths {
    graph [bgcolor="#FCFDFC" pad="0.28" nodesep="0.23" ranksep="0.46" outputorder="edgesfirst"]
    node [fontname="Noto Sans" fontsize=14 penwidth=1.5 style="rounded,filled" shape=box margin="0.19,0.12"]
    edge [fontname="Noto Sans" fontsize=12 fontcolor="#223D52" color="#547283" arrowsize=0.73 penwidth=1.3]
    '''
    if lr: head+='rankdir=LR;\n'
    dot=head+"\n".join(lines)+"\n}\n"
    cmd=subprocess.run(["dot","-Tsvg"],input=dot,text=True,capture_output=True,check=True)
    check(not cmd.stderr,cmd.stderr)
    xml=ET.fromstring(cmd.stdout)
    check(xml.tag.endswith("svg"),"invalid SVG")
    return cmd.stdout.replace('font-size="12.00"','font-size="12.00" stroke="#fcfdfc" stroke-width="2.5" stroke-linejoin="round" paint-order="stroke"')

def unpack(svg):
    # Read back actual SVG text and directed edges, not just the input list.
    xml=ET.fromstring(svg)
    labels={}
    links=[]
    for g in xml.iter():
        kind=g.get("class")
        if kind not in ("node","edge"): continue
        key=g.findtext("{*}title")
        words=[t.text for t in g.findall("{*}text")]
        if kind=="node": labels[key]=words if key.startswith("ev") else words[0].replace("\xa0"," ")
        else:
            a,b=key.split("->")
            check(b.startswith("ev") or g.find("{*}polygon") is not None,"missing arrowhead")
            links.append((a,b,words))
    result=[]
    for a,b,words in links:
        if b.startswith("ev"):
            ends=[dst for src,dst,_ in links if src==b]
            check(len(ends)==1,"broken event")
            result.extend((labels[a],e,labels[ends[0]]) for e in labels[b])
        elif not a.startswith("ev"):
            result.extend((labels[a],e,labels[b]) for e in words)
    return result

def local(name,rows):
    groups=defaultdict(list)
    for a,e,b in rows:
        if a==name: groups[b].append(e)
    lines=[node("src",name,True)]
    for i,(b,events) in enumerate(sorted(groups.items(),key=lambda x:title(x[0]))):
        dest="src" if name==b else f"dst{i}"
        if dest!="src": lines.append(node(dest,b))
        label="\\n".join(sorted(events))
        if dest=="src":
            lines.append(f'src -> src [label="{label}"];')
        else:
            lines.append(f'ev{i} [shape=plain style="" fontsize=12 fontcolor="#263E52" label="{label}"];')
            lines.append(f'src -> ev{i} [arrowhead=none];')
            lines.append(f'ev{i} -> {dest};')
    return render(lines,True)

def walkthrough(steps):
    # Repeated visits stay separate. These are consecutive edges on ONE run.
    labels=[steps[0][0]]
    lines=[]
    expected=[]
    for name,event,target in steps:
        check(labels[-1]==name,"nonconsecutive trace")
        i=len(labels)
        lines.append(f'n{i-1} -> n{i} [label="{event}"];')
        expected.append((title(name),event,title(target)))
        labels.append(target)
    lines.extend(node(f"n{i}",n,i==0) for i,n in enumerate(labels))
    # Fold into two columns. Every return edge still points in execution order.
    mid=(len(labels)+1)//2
    for i in range(len(labels)-1):
        j=i+1
        if i>=mid:
            lines[i]=f'n{i} -> n{j} [constraint=false label="{steps[i][1]}"];'
    for i in range(len(labels)//2):
        lines.append('{rank=same; n'+str(i)+'; n'+str(len(labels)-1-i)+';}')
    svg=render(lines)
    return svg,expected

def generate(report):
    check(report["sha256"]==sources(),"sources changed: run check.py")
    loop=report["Loop"]
    rows=[(a,e,b) for e,pairs in loop["routes"].items() for a,b in pairs]
    diff=Counter(rows)
    spec=reference()
    check(diff==spec,("transition reference mismatch",diff-spec,spec-diff))
    lookup={(a,e):b for a,e,b in rows}
    check(len(rows)==len(lookup),"ambiguous stage projection")
    files={}
    readback=[]
    for i,name in enumerate(STAGES+STATUS,1):
        svg=local(name,rows)
        readback.extend(unpack(svg))
        files[f"charts/loop-{i:02}.svg"]=svg
    check(Counter(readback)==Counter((title(a),e,title(b)) for a,e,b in rows),"chart changed an edge")
    digest=hashlib.sha256(json.dumps(report,sort_keys=True).encode()).hexdigest()[:12]
    page=["# Flowcharts","",f"[[Simplified Loop.md|System map]] · [[code/loop/Transitions.md|Transition rules]] · [[code/loop/Coverage.md|Coverage]] · [[code/loop/Plan.md|Plan]]","",
          f"Generated from [[code/loop/results.json|the verified graph]] by [[code/loop/charts.py|charts.py]]. Run {digest}. "
          f"{loop['states']} snapshots, {loop['edges']:,} edges, {len(lookup)} distinct routes and {len(loop['routes'])} named events.","",
          "Start with a single run, then inspect the alternatives at each Stage. A route is possible in at least one snapshot. The charts do not imply that every combination is legal.",""]
    def jump(name): return "[[#"+name+"|"+name+"]]"
    def embed(path): return "![["+PREFIX+path+"]]"
    page.extend([" · ".join(map(jump,["Execution and feedback","An unexpected conflict","One action, two purposes","One receipt is not enough","Adopting a method"])),""," · ".join(map(jump,STAGES[:6])),""," · ".join(map(jump,STAGES[6:])),
                 ""," · ".join(map(jump,STATUS)),""])
    for filename,heading,fragment,caption in (
        ("execution","Execution and feedback","Act Notice Verify Match Fits Satisfy Settle Close",
         "A result meets both Contract and Intent. The Actor settles outstanding work before closure."),
        ("conflict","An unexpected conflict","NewConflict Affirm Define TradeOff Options Compared Reject",
         "The first comparison reveals a conflict. Reflection keeps it open. Only Decision rejects the uncommitted pursuit.")):
        path=next(p for p in loop["witnesses"] if p.endswith(fragment))
        name="Awareness"
        steps=[]
        for event in path.split():
            target=lookup[name,event]
            steps.append((name,event,target))
            name=target
        svg,expected=walkthrough(steps)
        check(Counter(unpack(svg))==Counter(expected),"walkthrough changed an edge")
        fname="charts/loop-"+filename+".svg"
        files[fname]=svg
        page.extend(["## "+heading,"",caption,"",embed(fname),""])
    for key,heading,caption in (
        ("assessment","One action, two purposes","A benefits, B loses. The Child returns to Reflection. The new comparison must cover both Parents again."),
        ("receipts","One receipt is not enough","The Child has achieved its result. Both Parents acknowledge the report before the Child settles. The reverse order is also legal."),
        ("learning","Adopting a method","The method ran in this episode. Its outcome passed Verification and Validation without an interruption. Adoption is optional.")):
        svg,expected=walkthrough(report["scenarios"]["excerpts"][key])
        check(Counter(unpack(svg))==Counter(expected),"excerpt changed an edge")
        fname="charts/loop-"+key+".svg"
        files[fname]=svg
        page.extend(["## "+heading,"","Excerpt from a checked "+("Learning" if key=="learning" else "Shared")+" run. "+caption,"",embed(fname),""])
    for i,name in enumerate(STAGES+STATUS,1):
        entries=[(e,b) for a,e,b in rows if a==name]
        ref=title(name).replace("   "," ")
        page.extend(["## "+name,"",f"[[code/loop/Transitions.md#{ref}|When can I move?]] · {len(entries)} {'route' if len(entries)==1 else 'routes'} · [[#Flowcharts|Index]]","",
                     embed(f"charts/loop-{i:02}.svg"),"",
                     "Next: "+" · ".join(jump(n) if n not in TERMINAL else n for n in sorted(set(b for e,b in entries))),""])
    page.extend(["## Scope","",
                 "Dismissed, Completed and Abandoned have no next move. Active is represented by the current Stage. The local charts cover the core Loop. Roles, notices, method trials and per-parent receipts are separate checks. See [[code/loop/Coverage.md|the composition scenarios]].",""])
    files["Flowcharts.md"]="\n".join(page)
    return files

def publish(files,verify=False):
    for name,data in files.items():
        path=ROOT/name
        if path.exists() and path.read_text()==data: continue
        check(not verify,("missing or stale output",name))
        path.parent.mkdir(exist_ok=True)
        path.write_text(data)
    print("Verified" if verify else "Rendered",len(files)-1,"SVG charts and Flowcharts.md")

if __name__=="__main__":
    report=json.loads((ROOT/"results.json").read_text())
    publish(generate(report),"--verify" in sys.argv)
