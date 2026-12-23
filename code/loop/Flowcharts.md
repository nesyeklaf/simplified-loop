# Flowcharts

[[Simplified Loop.md|System map]] · [[code/loop/Transitions.md|Transition rules]] · [[code/loop/Coverage.md|Coverage]] · [[code/loop/Plan.md|Plan]]

Generated from [[code/loop/results.json|the verified graph]] by [[code/loop/charts.py|charts.py]]. Run 5f9d89b80375. 423 snapshots, 1,339 edges, 80 distinct routes and 61 named events.

Start with a single run, then inspect the alternatives at each Stage. A route is possible in at least one snapshot. The charts do not imply that every combination is legal.

[[#Execution and feedback|Execution and feedback]] · [[#An unexpected conflict|An unexpected conflict]] · [[#One action, two purposes|One action, two purposes]] · [[#One receipt is not enough|One receipt is not enough]] · [[#Adopting a method|Adopting a method]]

[[#Awareness|Awareness]] · [[#Sensemaking|Sensemaking]] · [[#Intent|Intent]] · [[#Reflection|Reflection]] · [[#Success Criteria|Success Criteria]] · [[#Gap Analysis|Gap Analysis]]

[[#Exploration|Exploration]] · [[#Evaluation|Evaluation]] · [[#Decision|Decision]] · [[#Planning|Planning]] · [[#Execution|Execution]]

[[#Deferred|Deferred]] · [[#Blocked|Blocked]] · [[#Achieved|Achieved]] · [[#Abandoning|Abandoning]]

## Execution and feedback

A result meets both Contract and Intent. The Actor settles outstanding work before closure.

![[code/loop/charts/loop-execution.svg]]

## An unexpected conflict

The first comparison reveals a conflict. Reflection keeps it open. Only Decision rejects the uncommitted pursuit.

![[code/loop/charts/loop-conflict.svg]]

## One action, two purposes

Excerpt from a checked Shared run. A benefits, B loses. The Child returns to Reflection. The new comparison must cover both Parents again.

![[code/loop/charts/loop-assessment.svg]]

## One receipt is not enough

Excerpt from a checked Shared run. The Child has achieved its result. Both Parents acknowledge the report before the Child settles. The reverse order is also legal.

![[code/loop/charts/loop-receipts.svg]]

## Adopting a method

Excerpt from a checked Learning run. The method ran in this episode. Its outcome passed Verification and Validation without an interruption. Adoption is optional.

![[code/loop/charts/loop-learning.svg]]

## Awareness

[[code/loop/Transitions.md#01 Awareness|When can I move?]] · 1 route · [[#Flowcharts|Index]]

![[code/loop/charts/loop-01.svg]]

Next: [[#Sensemaking|Sensemaking]]

## Sensemaking

[[code/loop/Transitions.md#02 Sensemaking|When can I move?]] · 10 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-02.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Deferred|Deferred]] · Dismissed · [[#Gap Analysis|Gap Analysis]] · [[#Intent|Intent]] · [[#Reflection|Reflection]]

## Intent

[[code/loop/Transitions.md#03 Intent|When can I move?]] · 5 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-03.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Reflection|Reflection]] · [[#Sensemaking|Sensemaking]]

## Reflection

[[code/loop/Transitions.md#04 Reflection|When can I move?]] · 12 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-04.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Deferred|Deferred]] · Dismissed · [[#Gap Analysis|Gap Analysis]] · [[#Intent|Intent]] · [[#Sensemaking|Sensemaking]] · [[#Success Criteria|Success Criteria]]

## Success Criteria

[[code/loop/Transitions.md#05 Success Criteria|When can I move?]] · 5 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-05.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Gap Analysis|Gap Analysis]] · [[#Reflection|Reflection]]

## Gap Analysis

[[code/loop/Transitions.md#06 Gap Analysis|When can I move?]] · 8 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-06.svg]]

Next: [[#Achieved|Achieved]] · [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Exploration|Exploration]] · [[#Reflection|Reflection]] · [[#Success Criteria|Success Criteria]]

## Exploration

[[code/loop/Transitions.md#07 Exploration|When can I move?]] · 5 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-07.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Evaluation|Evaluation]] · [[#Gap Analysis|Gap Analysis]]

## Evaluation

[[code/loop/Transitions.md#08 Evaluation|When can I move?]] · 6 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-08.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Decision|Decision]] · [[#Exploration|Exploration]] · [[#Reflection|Reflection]]

## Decision

[[code/loop/Transitions.md#09 Decision|When can I move?]] · 9 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-09.svg]]

Next: [[#Abandoning|Abandoning]] · [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Deferred|Deferred]] · Dismissed · [[#Evaluation|Evaluation]] · [[#Intent|Intent]] · [[#Planning|Planning]]

## Planning

[[code/loop/Transitions.md#10 Planning|When can I move?]] · 6 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-10.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Evaluation|Evaluation]] · [[#Execution|Execution]] · [[#Exploration|Exploration]]

## Execution

[[code/loop/Transitions.md#11 Execution|When can I move?]] · 6 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-11.svg]]

Next: [[#Awareness|Awareness]] · [[#Blocked|Blocked]] · [[#Planning|Planning]]

## Deferred

[[code/loop/Transitions.md#Deferred|When can I move?]] · 1 route · [[#Flowcharts|Index]]

![[code/loop/charts/loop-12.svg]]

Next: [[#Awareness|Awareness]]

## Blocked

[[code/loop/Transitions.md#Blocked|When can I move?]] · 1 route · [[#Flowcharts|Index]]

![[code/loop/charts/loop-13.svg]]

Next: [[#Awareness|Awareness]]

## Achieved

[[code/loop/Transitions.md#Achieved|When can I move?]] · 3 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-14.svg]]

Next: [[#Achieved|Achieved]] · [[#Awareness|Awareness]] · Completed

## Abandoning

[[code/loop/Transitions.md#Abandoning|When can I move?]] · 2 routes · [[#Flowcharts|Index]]

![[code/loop/charts/loop-15.svg]]

Next: Abandoned · [[#Abandoning|Abandoning]]

## Scope

Dismissed, Completed and Abandoned have no next move. Active is represented by the current Stage. The local charts cover the core Loop. Roles, notices, method trials and per-parent receipts are separate checks. See [[code/loop/Coverage.md|the composition scenarios]].
