"""Run from any directory. Fail closed on missing tools, partial searches or empty traces."""
from pathlib import Path
import json, os, re, subprocess, sys, tempfile
from charts import generate, publish, sources
from audit import audit
from scenarios import check_scenarios
ROOT = Path(__file__).resolve().parent
CACHE = Path(os.environ.get("LOOP_CACHE",Path.home()/".cache/posthuman-loop")).resolve()
BIN = CACHE / "lean-4.37.1-linux/bin"
os.environ["PATH"] = f"{BIN}:{CACHE}/node_modules/.bin:" + os.environ["PATH"]
os.environ["JAVA_TOOL_OPTIONS"] = "-XX:ActiveProcessorCount=4 -Xmx4g"
JAR = Path.home()/".quint/apalache-dist-0.62.4/apalache/lib/apalache.jar"
CONFIG = {"Loop": ("init","step","safe"), "Review": ("init","step","safe"),
          "Learning": ("start","evolve","consistent"), "Shared": ("start","evolve","consistent"), "Graph": ("init","step","safe"), "System": ("start","evolve","consistent")}
def require(cond, msg):
    if not cond: raise ValueError(msg)
def cmd(args, cwd, ok=True):
    p = subprocess.run(args,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=240)
    if ok and p.returncode: raise RuntimeError(p.stdout[-3000:])
    return p
def explore(name, src, work, mutant=False):
    first,step,inv = CONFIG[name]
    spec = src / (name+".qnt")
    work.mkdir(parents=True,exist_ok=True)
    if not mutant:
        cmd(["quint","typecheck",spec],work)
        if name not in ("Loop", "Learning", "Shared"):
            print(cmd(["quint","test",spec,"--backend=typescript"],work).stdout.strip(),flush=True)
    # Quint's TLC backend uses the Apalache distribution. Running TLC directly
    # on the very same translation also gives us its entire DOT state graph.
    if not JAR.exists():
        cmd(["quint","verify",spec,"--backend=tlc","--invariant="+inv,
             "--init="+first,"--step="+step],work)
    p = cmd(["quint","compile",spec,"--target=tlaplus","--invariant="+inv,
             "--init="+first,"--step="+step],work)
    start = re.search(r"^-+ MODULE "+name+r" -+",p.stdout,re.M)
    require(start,p.stdout[-1200:])
    code = p.stdout[start.start():]
    (work/(name+".tla")).write_text(code[:code.rindex("====")+4]+"\n")
    (work/(name+".cfg")).write_text("INIT q_init\nNEXT q_step\nINVARIANT q_inv\n")
    dot = work/(name+".dot")
    args = ["java","-cp",JAR,"tlc2.TLC","-workers","2","-deadlock","-dump","dot,actionlabels",dot,work/(name+".tla")]
    p = cmd(args,work,False)
    (work/"tlc.log").write_text(p.stdout)
    if mutant == "safety":
        require(p.returncode and "Invariant q_inv is violated" in p.stdout,p.stdout[-1400:])
        return
    require(not p.returncode and "Model checking completed. No error" in p.stdout,p.stdout[-1400:])
    count = int(re.search(r"(\d+) distinct states found, 0 states left",p.stdout)[1])
    print(name,count,"states",flush=True)
    return dot,count

def lean(edges,work):
    require(edges,"empty certificate")
    work.mkdir(parents=True,exist_ok=True)
    def table(rows):
        return ",\n".join("  ⟨"+", ".join(str(x).lower() for x in e)+"⟩" for e in sorted(rows))
    literal = table({e[:10] for e in edges})
    conflicts = table({e[10:] for e in edges})
    proof = (ROOT/"Proofs.lean").read_text()
    require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b",proof),"untrusted proof")
    code = proof+"\nopen LoopProof\ndef observed : List Edge := [\n"+literal+"""
]
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
theorem observedSafe : Safe observed := sound observed (by decide) (by decide)
def conflicts : List ConflictEdge := [
"""+conflicts+"""
]
theorem observedConflict {c t : Bool} (p : Pending conflicts c t) :
    c = true ∧ t = false := pendingConflict (by decide : conflicts.all preserves = true) p
#print axioms observedConflict
#print axioms observedSafe
#print axioms LoopProof.versionSafety
#print axioms LoopProof.independentPurpose
#print axioms LoopProof.canSettle
#print axioms LoopProof.cannotSkip
"""
    src=work/"Certificate.lean"
    src.write_text(code)
    output=cmd(["lean",src],work).stdout
    require("sorryAx" not in output and "observedSafe" in output,output)
    print(output,flush=True)
    return output.splitlines()

def mutations():
    # A rejected mutation must fail for its stated reason, not a syntax error.
    cases=[
      ("Loop",'move("NewConflict", "Reflection", { ...invalidate(s), conflict: true })','move("NewConflict", "Reflection", invalidate(s))',"safety"),
      ("Learning","trial, trial' = trial, s'","true, trial' = trial, s'","safety"),
      ("Shared","readyToCompare, compareOption","true, compareOption","safety"),
      ("Shared","not(owesA), not(owesB), settle","not(owesA), true, settle","safety"),
      ("Review","valid(version, reviewed), chosen","reviewed > 0, chosen","safety"),
      ("Loop",'not(s.due), state("Release"','true, state("Release"',"safety"),
      ("Loop",'at("Awareness"), move("Notice"','false, move("Notice"',"no exit"),
      ("Loop",'not(s.criteria),\n        move("Affirm"','true,\n        move("Affirm"',"unexplained internal cycle"),
      ("Loop",'via != "Clarify", move("Want"','true, move("Want"',"unexplained internal cycle"),
      ("Graph","not(reaches(p, c)), not(parents","true, not(parents","safety"),
      ("Loop",'not(s.conflict), s.validated,','not(s.conflict), true,',"safety"),
      ("Loop",'not(s.verified), move("Gap"','true, move("Gap"',"contradictory comparison"),
      ("System",'owner == "Principal", grant != "NeedsConsent"','owner == "Principal", true',"unauthorized transition")
    ]
    for n,old,new,expected in cases:
        with tempfile.TemporaryDirectory(dir=CACHE) as td:
            p=Path(td)
            src=(ROOT/(n+".qnt")).read_text()
            require(src.count(old)==1,old)
            (p/(n+".qnt")).write_text(src.replace(old,new))
            if n in ("System","Shared","Learning"): (p/"Loop.qnt").write_text((ROOT/"Loop.qnt").read_text())
            result=explore(n,p,p,expected)
            if result:
                try: audit(n,*result,p)
                except ValueError as ex: require(expected in str(ex),(expected,ex))
                else: raise RuntimeError("surviving mutation: "+old)
            print("rejected",old.strip(),expected,flush=True)
    return len(cases)

if __name__ == "__main__":
    CACHE.mkdir(parents=True,exist_ok=True)
    initial_sources=sources()
    report = {}
    core=set()
    for n in CONFIG:
        work=CACHE/"check"/n
        if "--reuse" in sys.argv:
            info=work/(n+".dot"),int(re.search(r"(\d+) distinct states found",(work/"tlc.log").read_text())[1])
        else: info=explore(n,ROOT,work)
        result,edges=audit(n,*info,ROOT,core)
        report[n]=result
        if n=="Loop":
            report["proofs"]=lean(edges,CACHE/"check"/"lean")
            report["projections"]=len({e[:10] for e in edges})
            report["conflictProjections"]=len({e[10:] for e in edges})
    report["scenarios"]=check_scenarios(CACHE/"check",report)
    print("Schedules",len(report["scenarios"]["schedules"]),flush=True)
    if "--reuse" not in sys.argv:
        report["sha256"]=initial_sources
        subprocess.run([sys.executable,"-B",ROOT/"tests"/"coverage.py","--candidate"],
                       input=json.dumps(report),text=True,check=True)
        report["mutations"]=mutations()
        files=generate(report)
        (ROOT/"results.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
        publish(files)
        publish(files,verify=True)
    print("All checks passed" if "--reuse" not in sys.argv else "Cached graph audit only")

