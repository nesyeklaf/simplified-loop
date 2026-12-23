// A meta-loop whose subject is the method of another Loop. Its workflow
// is the imported Loop, not a shortened "reflection" subroutine.
// One experience, one proposed change. Durable learning is optional.
module Learning {
  import Loop.* from "./Loop"
  var retained: bool
  var relevant: bool
  // A method trial belongs to one uninterrupted observation of Act.
  // A completed purpose by itself is not evidence that the method ran.
  var trial: bool
  var methodChanged: bool
  var sourceNotified: bool

  action start = all { init, trial' = false, retained' = false, relevant' = false,
                       methodChanged' = false, sourceNotified' = false }
  action remember = all { not(retained), trial' = false, retained' = true, relevant' = true,
    s' = s, via' = via, methodChanged' = false, sourceNotified' = false }
  action context = all { trial' = trial, retained, retained' = true, relevant' = not(relevant),
    s' = s, via' = via, methodChanged' = methodChanged, sourceNotified' = sourceNotified }
  action consider = all { retained, relevant, step,
    // Consume the event that led to the current snapshot. Close is the
    // last event; it cannot change the observed outcome.
    trial' = (via == "Act" or (trial and Set("Notice", "Validate", "Verify",
      "Match", "Fits", "Satisfy", "Settle", "Close").contains(via))),
    retained' = retained, relevant' = relevant, methodChanged' = false, sourceNotified' = false }
  action adopt = all { s.status == "Completed", not(methodChanged), relevant, s.committed,
    trial, trial' = trial, s' = s, via' = via, retained' = retained, relevant' = relevant,
    methodChanged' = true, sourceNotified' = true }
  action evolve = any { remember, context, consider, adopt }
  val consistent = safe and (relevant implies retained) and
    (methodChanged implies (trial and retained and s.status == "Completed" and s.committed
      and s.reviewed and s.verified and s.validated and not(s.due))) and
    (sourceNotified == methodChanged)
}
