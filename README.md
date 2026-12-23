# Simplified Loop

The Loop models how an Actor notices a change, reflects on an Intent, chooses what to do and checks the outcome. The 11 Stages describe activities, not a mandatory sequence. An Actor can reach the intended outcome without acting, but cannot claim to have tested a method that way.

[Full-size map](simplified-loop.png) · [Editable Excalidraw file](Simplified%20Loop.excalidraw) · [Obsidian source](Simplified%20Loop.md) · [Transition rules](code/loop/Transitions.md)

[![System map of the Loop, its Stages, relationships and decision rules](simplified-loop.png)](simplified-loop.png)

## Follow a path

- [Execution and feedback](code/loop/charts/loop-execution.svg)
- [An unexpected conflict](code/loop/charts/loop-conflict.svg)
- [One action, two purposes](code/loop/charts/loop-assessment.svg)
- [One receipt is not enough](code/loop/charts/loop-receipts.svg)
- [Adopting a method](code/loop/charts/loop-learning.svg)

Stages: [Awareness](code/loop/charts/loop-01.svg) · [Sensemaking](code/loop/charts/loop-02.svg) · [Intent](code/loop/charts/loop-03.svg) · [Reflection](code/loop/charts/loop-04.svg) · [Success Criteria](code/loop/charts/loop-05.svg) · [Gap Analysis](code/loop/charts/loop-06.svg) · [Exploration](code/loop/charts/loop-07.svg) · [Evaluation](code/loop/charts/loop-08.svg) · [Decision](code/loop/charts/loop-09.svg) · [Planning](code/loop/charts/loop-10.svg) · [Execution](code/loop/charts/loop-11.svg)

Other states with outgoing transitions: [Deferred](code/loop/charts/loop-12.svg) · [Blocked](code/loop/charts/loop-13.svg) · [Achieved](code/loop/charts/loop-14.svg) · [Abandoning](code/loop/charts/loop-15.svg)

For navigation inside the drawing, open this folder as an Obsidian vault with the Excalidraw plugin and open **Simplified Loop.md**. Choose **Flow** for reachable routes or **Rules** for their conditions. The PNG and standalone Excalidraw file are snapshots. The original drawing and [chart index](code/loop/Flowcharts.md) use Obsidian links.

## Check the model

[Quint models and verification instructions](code/loop/README.md) · [Lean proofs](code/loop/Proofs.lean) · [Results](code/loop/results.json) · [Coverage and open questions](code/loop/Coverage.md) · [Review plan](code/loop/Plan.md)

Run these commands from the repository root with the dependencies listed in the verification instructions:

```sh
python3 -B code/loop/check.py
python3 -B code/loop/charts.py --verify
```

The first command checks six finite models, runs the Lean proofs and acceptance tests, and regenerates the flowcharts. The second compares the committed charts with a fresh render of the recorded results. Neither command changes the hand-drawn system map.

The checks establish properties of the modeled choices. They do not prove that an observation is true or that every interaction between arbitrarily many Loops is safe.
