"""Independent acceptance checks on the graph dumps of the latest full run."""

import json, sys
from pathlib import Path
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check import ROOT, CACHE
from audit import check, read_dot, STAGES, TERMINAL
from charts import reference, sources

report = json.load(sys.stdin) if "--candidate" in sys.argv else json.loads((ROOT / "results.json").read_text())
check(report["sha256"] == sources(), "model changed: run check.py first")


def graph(name):
    data = report[name]
    result = read_dot(CACHE / "check" / name / (name + ".dot"), data["states"])
    check(len(result[1]) == data["edges"], "wrong graph size")
    return result


def enabled_events():
    states, edges, start = graph("Loop")
    routes = reference()
    enabled = defaultdict(set)
    for i, j in edges:
        enabled[i].add(states[j]["via"])
    count = 0
    denied = 0
    outcomes = Counter()
    for i, x in states.items():
        node = x["stage"] if x["status"] == "Active" else x["status"]
        outcomes[node] += 1
        possible = {evt for a, evt, b in routes if a == node}
        rules = dict(
            Ignore=not x["committed"] and not x["intent"],
            Want=x["via"] != "Clarify",
            Reframe=x["via"] == "Clarify",
            Question=x["intent"],
            Verify=x["criteria"],
            Validate=x["criteria"],
            Fits=x["criteria"],
            Misses=x["criteria"],
            Affirm=not x["criteria"],
            Reconsider=x["committed"],
            Decline=not x["committed"] and not x["conflict"],
            TradeOff=x["conflict"],
            Gap=not x["verified"],
            Match=not x["conflict"] and not x["validated"],
            Satisfy=x["validated"] and not x["conflict"],
            Stop=x["committed"],
            Reject=not x["committed"],
            Release=not x["due"],
            Close=not x["due"],
            Settle=x["due"],
        )
        expect = {e for e in possible if rules.get(e, True)}
        check(enabled[i] == expect, (x, enabled[i] ^ expect))
        denied += len(possible - expect)
        count += len(expect)
    for i, j in edges:
        a, b = states[i], states[j]
        via = b["via"]
        if via in {
            "Observe",
            "Reopen",
            "Changed",
            "Resume",
            "Unblock",
            "Act",
            "Partial",
            "Failed",
            "Unknown",
            "SeekOptions",
            "Uncertain",
        }:
            check(
                not any(b[k] for k in ("verified", "validated", "approved", "planned")),
                "old result",
            )
        if a["committed"]:
            check(b["committed"], "erased investment")
        if b["stage"] == "Awareness" and via != "Enter":
            check(not b["planned"], "stale execution")
        if via == "Match":
            check(not b["validated"] and b["verified"], "mixed")
        if via == "Fits":
            check(b["validated"] and b["verified"] == a["verified"], "evidence")
        if via == "Settle":
            check(not b["due"] and a["status"] == b["status"], "settle")
    print("per-snapshot enabled, forbidden, total", count, denied, count + denied)
    print(outcomes)
    print("directed requirements", sum(routes.values()))


enabled_events()


def interactions():
    # Project from the affected Actor or Parent, not from the controller.
    st, edges, _ = graph("System")
    handed = set()
    deliveries = set()
    for i, j in edges:
        a, b = st[i], st[j]
        if a["owner"] != b["owner"]:
            check(
                a["offered"] and not b["offered"] and b["grant"] == "NeedsConsent",
                "role inherited permission",
            )
            if a["status"] == "Active":
                handed.add(a["stage"])
        if a["alert"] and not b["alert"]:
            deliveries.add(a["status"])
            if a["status"] == "Abandoning":
                check(
                    b["due"] and b["status"] == "Abandoning", "ignored late obligation"
                )
            else:
                check(
                    b["stage"] == "Awareness" and b["status"] == "Active",
                    "notification skipped Awareness",
                )
                check(
                    not any(
                        b[k] for k in ("verified", "validated", "approved", "planned")
                    ),
                    "stale notification",
                )
        if a["alert"] or a["offered"]:
            check(b["status"] not in TERMINAL, "closed early")
        if a["owner"] == "Delegate" and a["grant"] == "NeedsConsent":
            check(
                not (
                    a["stage"] == "Execution"
                    and b["via"] in ("Act", "Failed", "Partial")
                ),
                "delegate acted",
            )
    check(
        handed == set(STAGES)
        and deliveries == {"Active", "Deferred", "Blocked", "Achieved", "Abandoning"},
        "missing interaction",
    )
    print("Handovers by stage:", len(handed), "notice contexts:", len(deliveries))
    st, edges, _ = graph("Shared")
    pairs = set()
    for i, j in edges:
        a, b = st[i], st[j]
        if a["stage"] == "Decision" and a["status"] == "Active":
            pair = (a["effectA"], a["effectB"])
            check(
                "Unknown" not in pair and ("Undermines" not in pair or a["conflict"]),
                "unreviewed impact",
            )
            pairs.add(pair)
        if b["status"] in TERMINAL:
            check(not (b["owesA"] or b["owesB"]), "lost obligation")
        if a["stage"] == "Evaluation" and b["via"] == "Alternatives":
            check(b["effectA"] == b["effectB"] == "Unknown", "old evaluation")
    check(len(pairs) == 9, "incomplete effect set")
    # Walk BACKWARDS from adoption. Every route must encounter its own Act
    # before a change of proposal, retry, failure, new observation or origin.
    st, edges, start = graph("Learning")
    rev = defaultdict(set)
    for i, j in edges:
        rev[j].add(i)
    seen = set()
    todo = [i for i, x in st.items() if x["methodChanged"]]
    trials = set()
    while todo:
        j = todo.pop()
        if j in seen:
            continue
        seen.add(j)
        check(j != start, "untested adoption")
        b = st[j]
        if b["via"] == "Act":
            trials.add(j)
            continue
        check(
            b["via"]
            in "Notice Validate Verify Match Fits Satisfy Settle Close".split(),
            "interrupted adoption",
        )
        todo.extend(rev[j])
    check(trials, "no trial leads to adoption")
    print("Effect pairs:", len(pairs), "backward trial cone:", len(seen), "snapshots")


interactions()
