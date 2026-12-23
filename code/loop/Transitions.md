# Transition reference

[[Simplified Loop.md|The drawing]] uses the event names below. The chart generator compares every event, source and destination below with the reachable graph. [[code/loop/Flowcharts.md|Browse the generated routes]]. The explanations state what the Actor or Environment supplies. Quint checks the structural guards, not the truth of those judgments. See [[code/loop/README.md|model scope and verification]].

Only Active Loops move between Stages. A status change preserves the last Stage for audit. Resume, Unblock and Reopen start again at Awareness. Every Stage from 02 through 11 also allows the two [[#Interrupts at Stages 02 through 11|interrupts]]. A listed route is possible in at least one reachable state, not necessarily in the current one.

## 01 Awareness

- **Notice → Sensemaking.** Something enters Awareness. Route it to Sensemaking without judging relevance first.

## 02 Sensemaking

- **Observe → Awareness.** The input does not yet support an interpretation. Seek another observation.
- **Want → Intent.** A change is wanted. Use Want unless the last event was Clarify. Immediately after Clarify, only Reframe can lead directly back to Intent. Invalidate the old review, criteria and evidence, not outstanding work.
- **Reframe → Intent.** After Clarify, a materially different interpretation is available. The same draft is not new input.
- **Question → Reflection.** An existing Intent itself is in doubt. Invalidate its review and all downstream results.
- **Validate → Reflection.** Compare an outcome with a reviewed Intent for which Success Criteria exist. Keep the current observation.
- **Verify → Gap Analysis.** Compare evidence against existing Success Criteria for an already reviewed Intent.
- **Ignore → Dismissed.** No Intent exists and no commitment has been made. There is nothing to pursue.
- **Defer → Deferred.** The matter is meaningful but its agreed return condition has not occurred.

## 03 Intent

- **Formulate → Reflection.** A draft becomes an Intent. Enter Reflection, including when a conflict is known.
- **NeedInput → Awareness.** The draft depends on a fact that is missing.
- **Clarify → Sensemaking.** The meaning behind the draft is unclear. Returning to Intent now requires Reframe.

## 04 Reflection

Reflection requires an Intent. Without current Success Criteria, the Actor may Affirm it. With current criteria, Fits and Misses evaluate the outcome instead. An open conflict rules out Decline, even after Revise or Postpone. [[code/loop/Flowcharts.md#An unexpected conflict|Follow a conflict through Reflection.]]

- **Affirm → Success Criteria.** After a purpose review, keep this Intent. Not a substitute for validating an existing outcome.
- **Conflict → Success Criteria.** Record that pursuing one Intent may undermine another. Do not select a winner here.
- **Reconsider → Success Criteria.** A commitment is already in force and the reason to continue is doubtful. Treat withdrawal as an option to evaluate.
- **Fits → Gap Analysis.** The outcome serves the current Intent. Compare the Contract too, or carry forward the Match already established.
- **Misses → Success Criteria.** The result misses the purpose. Rework the Contract or Proof without treating prior evidence as success.
- **Investigate → Awareness.** The reason for acting is unclear because observations are missing.
- **Reinterpret → Sensemaking.** A new interpretation calls the current understanding into question.
- **Revise → Intent.** The desired outcome has materially changed. Start a new draft without discharging commitments.
- **Postpone → Deferred.** Return to the purpose question later. Invalidate the interrupted review.
- **Decline → Dismissed.** The Actor has reflected, sees no unresolved conflict and has not committed. Stop before taking responsibility.

## 05 Success Criteria

- **Define → Gap Analysis.** Both the Contract and a way to establish Proof exist. Defining evidence does not produce it.
- **Why → Reflection.** A proposed criterion exposes a problem with the purpose. Reopen Reflection.
- **MissingBasis → Awareness.** Observations needed to define a meaningful criterion are missing.

## 06 Gap Analysis

This Stage requires a reviewed Intent and current Success Criteria. An open conflict blocks both Match and Satisfy. TradeOff is available only while a conflict is open.

- **Gap → Exploration.** The Contract is not met. An already verified observation cannot take this transition.
- **TradeOff → Exploration.** Even without a Contract gap, an unresolved Intent Conflict requires options.
- **Match → Reflection.** The Contract holds, no conflict is open and Validation is still missing. Record Verification and ask about the purpose. If Validation came first, use Satisfy instead.
- **Unknown → Awareness.** Proof is inconclusive. Observe again rather than invent a gap or declare success.
- **RepairCriteria → Success Criteria.** The measure is defective. Clear the criteria and both outcome checks.
- **Satisfy → Achieved.** Validation already holds for this outcome and no conflict is open. Confirm the Contract now. This can be the first Verification or confirm a previous Match.

## 07 Exploration

- **Options → Evaluation.** Candidates exist. Alternatives may include doing nothing, transferring, changing or stopping.
- **RethinkGap → Gap Analysis.** New information changes the gap assessment.
- **SeekOptions → Awareness.** The search needs further observations.

## 08 Evaluation

- **Compared → Decision.** Effects, risks and constraints for each affected Intent have been assessed. In [[code/loop/Flowcharts.md#One action, two purposes|Shared]], both effects must be known for this option. Harm requires an open conflict. After Alternatives or CompareAgain, assess both effects afresh.
- **Alternatives → Exploration.** The comparison reveals a missing alternative.
- **Uncertain → Awareness.** Material effects are unknown. Gather fresh evidence.
- **NewConflict → Reflection.** Evaluation exposes a purpose conflict. Keep it open across Reflection, revision and interruption. Only Proceed, Inaction, ChangeIntent, Reject or Stop at Decision can clear it.

## 09 Decision

A reviewed Intent and current Success Criteria are required. Wait and CompareAgain leave conflicts open. The other five choices resolve them but do not discharge outstanding obligations.

- **Proceed → Planning.** Accept the trade-offs, authorize a plan and take responsibility for its consequences.
- **Inaction → Awareness.** Choose not to intervene now. Observe what happens. Existing obligations remain.
- **Wait → Deferred.** Deliberately defer the choice under a return condition. Do not mark the conflict resolved.
- **ChangeIntent → Intent.** Choose to reformulate. Any new Intent needs its own review.
- **CompareAgain → Evaluation.** A changed valuation requires another comparison.
- **Reject → Dismissed.** Reject pursuit before making any commitment.
- **Stop → Abandoning.** Decide to end a previously committed pursuit. This starts winding down, not immediate abandonment.

## 10 Planning

Planning requires approval. In the [[code/loop/Coverage.md#Loop States und Beziehungen|three-Loop scenarios]], Ready also requires the single shared execution slot to be free. Act releases it. This capacity limit applies to these scenarios only.

- **Ready → Execution.** A concrete plan and the required prerequisites exist.
- **Dependency → Blocked.** A prerequisite cannot be obtained right now. Drop the plan approval and wait.
- **Infeasible → Exploration.** Planning reveals that the selected option is not feasible. Explore again.
- **Reprice → Evaluation.** Actual planning costs change the relative valuation of the options.

## 11 Execution

Execution requires a plan. In [[code/loop/Flowcharts.md#Adopting a method|Learning]], only Act starts a method trial. Partial and Failed still produce observations, but neither proves that the method worked.

- **Act → Awareness.** Perform the plan. Return through Awareness even if the expected effect occurs.
- **Partial → Awareness.** Some effects occurred. Observe the actual result before taking further action.
- **Failed → Awareness.** The attempt failed. Inspect side effects rather than assuming the world is unchanged.
- **Replan → Planning.** Before acting, new constraints require a different plan under the same decision.

## Interrupts at Stages 02 through 11

- **Changed → Awareness.** Fresh external evidence interrupts the current activity. Drop approval and outcome checks, not the Intent or obligations.
- **BlockedBySeam → Blocked.** An Actor cannot continue under current capability, responsibility, authority or consent.

In [[code/loop/System.qnt|System]], a pending notification or delegation offer pauses normal progress. The Actor needs capability, authority, responsibility and either autonomy or current consent. Missing permission can block progress even at Awareness, where the Actor waits rather than entering Blocked.

## Deferred

- **Resume → Awareness.** The return condition occurs. Re-enter through Awareness, not a stale plan.

## Blocked

- **Unblock → Awareness.** The missing prerequisite or authorization becomes available, or a new way to proceed is available.

## Achieved

Settle is available only while something is due. In [[code/loop/Flowcharts.md#One receipt is not enough|Shared]], Proceed renews both reporting commitments. The Child needs ReceiptA and ReceiptB in either order before Settle. This also applies during Abandoning.

- **Reopen → Awareness.** Before closure, a new observation challenges the achieved outcome.
- **Settle → Achieved.** Acknowledge the last outstanding obligation, notice or transfer. Stay in the same Loop State until closure.
- **Close → Completed.** The outcome is achieved and no responsibility remains outstanding in this episode.

## Abandoning

As in [[#Achieved]], Settle requires an outstanding obligation. A new one blocks Release again.

- **Settle → Abandoning.** Acknowledge the last outstanding obligation, notice or transfer. Stay in the same Loop State until closure.
- **Release → Abandoned.** The decision to stop stands and all consequences have been handled.

Dismissed, Completed and Abandoned end this episode. A later stimulus can start a new Loop. In the composed model, MoreDue records newly discovered consequences during Abandoning. It never undoes a stop decision.

## Witness paths

These are executable event sequences, not mandatory paths. The graph audit follows each one from Awareness.

- Notice → Ignore
- Notice → Defer → Resume → Notice → Ignore
- Notice → Want → Formulate → Affirm → Define → Match → Fits → Satisfy → Close
- Notice → Want → Formulate → Conflict → Define → TradeOff → Options → Compared → Reject
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Ready → Act → Notice → Verify → Match → Fits → Satisfy → Settle → Close
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Ready → Act → Notice → Validate → Fits → Satisfy → Settle → Close
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Ready → Act → Notice → Verify → Match → Misses → Define → Gap → Options → Compared → Stop → Settle → Release
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Ready → Act → Notice → Question → Reconsider → Define → TradeOff → Options → Compared → Stop → Settle → Release
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Dependency → Unblock → Notice → Verify → Match → Fits → Satisfy → Reopen → Notice → Verify
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Ready → Partial → Notice → Verify → Unknown → Notice → Question → Revise → Formulate → Affirm
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Proceed → Ready → Failed → Notice → Verify → Gap → Options → Compared → ChangeIntent → Formulate → Conflict
- Notice → Want → Formulate → Affirm → Define → Gap → Options → Compared → Inaction → Notice → Validate → Fits → Satisfy → Close
- Notice → Want → Formulate → Affirm → Define → Gap → Options → NewConflict → Affirm → Define → TradeOff → Options → Compared → Reject
- Notice → Want → Formulate → Affirm → Define → Gap → Options → NewConflict → Postpone → Resume → Notice → Question → Affirm → Define → TradeOff → Options → Compared → Wait → Resume → Notice → Verify → TradeOff → Options → Compared → Inaction
