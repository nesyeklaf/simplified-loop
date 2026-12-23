# The Loop

[[Simplified Loop.md|The drawing]] links each Stage to its outgoing routes via Flow and to their conditions via Rules. The blue arrows trace one possible path. Five cards below the map explain method trials, conflicts, effects on two Intents, reporting commitments and competition for one execution slot. [[code/loop/Transitions.md|The transition reference]] gives the reasons for all 61 named events. Six Quint modules define the checked behavior.

- [[code/loop/Flowcharts.md|Generated flowcharts]] show one source at a time, two end-to-end runs and three excerpts from Shared and Learning.
- [[code/loop/Coverage.md|Requirements and open questions]] distinguishes enforced rules from Actor judgments. See [[code/loop/Plan.md|the review plan]] for the stopping criterion.

## What changes

A Stage describes what an Actor is doing. A Transition describes when the Actor may move on and what that move changes. A Path relates several Transitions to a question. A Loop State describes the status of the pursuit. An Actor can change without starting another Loop.

A Loop starts at Awareness at any level of abstraction. An observation can concern the environment, another Actor, a result, or the method of this very Loop. Context determines which retained information matters now. Memory can outlast the event. Learning is a durable change in understanding or behavior, not the mere storage of evidence.

### Purpose, evidence and closure

- A draft can return to Awareness or Sensemaking. Formulating an Intent always enters Reflection. A review applies to that version alone. A stale response never authorizes a newer version.
- Reflection asks about Purpose, Alignment and Conflict. A conflict goes through Success Criteria, Gap Analysis, Exploration and Evaluation. Decision resolves the trade-off. An Actor may consider doing nothing or stopping. Doubt alone never cancels a commitment.
- Success Criteria join the Contract with its Proof requirement. Specifying evidence is different from obtaining it. Verification compares the observed result with the Contract. Validation compares it with the Intent. Neither check implies the other. The order can vary and neither requires a preceding Execution.
- Achieved requires both checks on the same outcome and no unresolved conflict. Completed also requires settlement. Changed clears the plan and observed results. Blocking clears approval immediately. Unblock also clears old evidence. Material changes to the Intent invalidate the review and criteria too.
- Before a commitment, an Actor can dismiss a pursuit. After commitment, stopping requires a Decision, then Abandoning, then Abandoned. Settle means the last outstanding obligation was acknowledged. It may require another complete Loop. An accepted transfer can discharge an obligation; an offer cannot.
- Deferred is a choice. Blocked means a condition prevents action. Both resume at Awareness when circumstances permit. The initiating signal and the quality of that judgment come from outside the core. Final states end this episode, not the surrounding system.

### Recursion, interaction and self-reference

A Holon is a whole within a larger whole. Ask why in Reflection to discover a Parent. Ask how in Planning to create or reuse a Child. Both operations describe the same purpose relationship. Multiple Parents may share a Child. Purpose edges form an acyclic graph by design. Feedback, coordination and influence may be cyclic. A Loop may examine its own method without being its own Parent. See [Every part is a whole](https://falkeysen.com/writing/every-part-is-a-whole/).

Retiring a Loop removes its own purpose edges. It alerts the remaining neighbors in both directions. Each notified neighbor must receive and interpret the change before retiring. It keeps its other purposes and makes its own decision. A peer can send the same kind of observation without any Parent relationship.

A Seam carries expectations between Actors. Communication supplies information. Coordination aligns dependencies. Delegation changes responsibility on acceptance. Collaboration can contribute evidence and options without transferring responsibility. Recursion changes the scope of work. None of these by itself grants Authority.

The Actor needs Capability, Authority and Responsibility, plus Autonomy or current consent. The Actor may differ between Stages. In the composed model an outstanding offer pauses normal work; withdrawing the offer restores the previous assignment. Acceptance does not carry the old Actor's consent across the Seam.

The Shared model gives one Child two distinct Parent interests. It records how one candidate affects each relative to inaction. A harmful effect requires a conflict before comparison. A new comparison needs fresh assessments. Proceed renews both reporting obligations. Both receipts are necessary for settlement, in either order. These are assumptions of this particular Seam, not obligations imposed on every Loop.

The Learning model distinguishes getting the desired outcome from testing the method. Adoption requires Act in the same episode, then uninterrupted observation, successful checks and closure. Failed, Partial or an unrelated change may still be informative, but do not authorize adopting the method.

## Verification record

Checked 23 December 2026. A state includes the last event where the next action needs that distinction. Edges count distinct ordered pairs of states, not distinct action names. Each row is a separate finite exploration. Do not add the counts as if they were one proof.

| Quint source | Boundary | Reachable states | Edges | Longest shortest exit |
|---|---|---:|---:|---:|
| [[code/loop/Loop.qnt\|Loop]] | One episode, 11 Stages, 8 Loop States | 423 | 1,339 | 11 |
| [[code/loop/Review.qnt\|Review]] | Three revisions, one outstanding review | 21 | 27 | 4 |
| [[code/loop/Graph.qnt\|Graph]] | Three Loops, all acyclic purpose graphs, notices in flight | 1,757 | 11,436 | 12 |
| [[code/loop/System.qnt\|System]] | One focal Loop, two Actors, two parent interests, five grant profiles | 43,505 | 311,595 | 12 |
| [[code/loop/Shared.qnt\|Shared]] | Full Child workflow, two effects and two receipts | 1,257 | 5,760 | 15 |
| [[code/loop/Learning.qnt\|Learning]] | One retained experience, one proposed method change, same Loop protocol | 913 | 2,366 | 12 |

An exit means a terminal episode, a chosen version in Review, or retirement of all three Loops in Graph. Learning may still change Context or adopt a method after the inner episode ends. The other five graphs have no outgoing edge from a terminal state. The audit checks that all nonterminal states have a path to an exit. This is existential, not a promise that an Actor will take it.

The core has no cycle after removing 19 event types that require fresh input, a revised assessment or a wake-up. At most 14 consecutive steps remain. The exact input set is in [[code/loop/results.json|results.json]]. This is a modeling assumption: an Actor must not relabel an unchanged opinion as fresh evidence. Without settlement, permission or a new observation, a real Loop may wait indefinitely. With no new obligations and a next move, Abandoning needs at most one Settle and one Release in the core.

The checker reaches every named core event and replays 14 witness paths. It rejects 13 deliberate model faults: stale review, early release, disabled entry, two retry cycles, a purpose cycle, missing Validation, a contradictory gap, a delegate acting without consent, losing a new conflict, untested adoption, incomplete comparison and premature settlement with one receipt missing.

[[code/loop/scenarios.py|The interleaving check]] replays actual paths of two Parents and one Shared Child. It explores all permitted orderings of the selected paths in 16 scenarios. Two separate negative controls remove the capacity constraint or permit early acknowledgement. These checks cover selected paths, not the unrestricted product of three graphs.

### What Lean checks

[[code/loop/Proofs.lean|Proofs.lean]] defines a separate history bit for visits to Reflection since revision. The audit projects every reachable core edge to ten Boolean fields, yielding 41 distinct rows. Lean checks the table by reduction and proves by induction that every compatible path into Decision, Planning or Execution has a Reflection since revision. It also checks that no terminal state owes work and that Completed carries both outcome checks. A second certificate uses 10 distinct five-field projections. By induction from NewConflict, the conflict stays recorded and the episode cannot end before a resolving Decision.

The other theorems cover a separate review protocol over unbounded natural-number revisions, preservation of independent purposes on detachment, and the number of settlement steps for an arbitrary finite outstanding count. These are mathematical abstractions. They do not prove that the entire Quint translation is correct. The bridge trusts the Quint compiler, TLC, its state fingerprints, and the Python reader and projection. No proof placeholders, custom axioms or external solver answers are used.

### What remains a judgment

The models do not infer which Intent is worthwhile, whether evidence is truthful, whether an Actor actually has permission, or whether an assessment is genuinely new. They do not prescribe a utility function. A Boolean summarizes all outstanding obligations in the core. Shared separately tracks the two receipts. The graph and review cuts are checked separately, not as the product of arbitrarily many concurrent Loops. The meta-loop models one method change, not an infinite tower of observers. Unconditional termination and universal freedom from error are not claimed.

## Reproduce

From the repository root, run:

```sh
python3 -B code/loop/check.py
python3 -B code/loop/tests/coverage.py
python3 -B code/loop/charts.py --verify
```

The first command runs all checks, including [[code/loop/tests/coverage.py|acceptance checks]], and rebuilds the graphs, results and diagrams. The second repeats only the acceptance checks against the local graphs. The third compares every generated file with a fresh render without writing. Run [[code/loop/charts.py|charts.py]] without the flag to regenerate just the diagrams from matching results. Rendering uses Graphviz dot 14.1.2 with Noto Sans. Other font or renderer versions may change the layout.

The runner uses Quint 0.35.0, its Apalache 0.62.4 distribution containing TLC, Lean 4.37.1, Java 25, Node 22 and Python 3.14. Quint and Lean are installed under `~/.cache/posthuman-loop`. The Quint distribution cache is under `~/.quint`. No Python packages are needed. On another machine put the same Quint and Lean versions on PATH and provide Java and Node. The first verification downloads the pinned Apalache distribution if absent.

[[code/loop/check.py|check.py]] typechecks the sources, compiles each to the Temporal Logic of Actions (TLA+), runs TLC to exhaustion and saves its graph. TLC's blanket deadlock alarm is disabled because terminal states are intentional. [[code/loop/audit.py|audit.py]] checks terminal behavior, reachability, edge effects, input-free cycles and witnesses independently. The runner checks the Lean certificate, interleaves selected paths, runs the acceptance checks and challenges the checks with disposable faulty copies. Before publishing results the runner checks source hashes, matches the routes to the transition reference and reads the rendered SVG labels and arrows back. The certificate is in `~/.cache/posthuman-loop/check/lean/Certificate.lean`. The optional `--reuse` mode only rechecks cached graphs and cannot substantiate a source change.

[[code/loop/drawing.js|drawing.js]] takes a fresh ExcalidrawAutomate instance targeting the view, the results object and the previous scene. It returns editable elements without saving. The layout groups the 80 reachable event/source/destination combinations into Stage cards, shared interrupts and lifecycle branches. It rejects missing or differently routed events. The drawing is a reviewed snapshot, not an automatic write on every verification run.
