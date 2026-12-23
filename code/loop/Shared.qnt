// A shared Child runs the full Loop. A and B have different purposes.
// Evaluate one candidate relative to inaction, separately for both.
// An unknown effect does not count as a neutral effect.
module Shared {
  import Loop.* from "./Loop"
  var effectA: str
  var effectB: str
  var owesA: bool
  var owesB: bool

  pure val effects = Set("Supports", "Neutral", "Undermines")
  val assessed = effectA != "Unknown" and effectB != "Unknown"
  val harm = effectA == "Undermines" or effectB == "Undermines"
  val readyToCompare = assessed and (not(harm) or s.conflict)
  action clear = all { effectA' = "Unknown", effectB' = "Unknown" }
  action keep = all { effectA' = effectA, effectB' = effectB }
  action sameDebt = all { owesA' = owesA, owesB' = owesB }
  action start = all { init, effectA' = "Unknown", effectB' = "Unknown", owesA' = false, owesB' = false }
  action inspectEffect = all {
    at("Evaluation"), s' = s, via' = via, sameDebt, {
      nondet effect = effects.oneOf()
      any {
        all { effectA == "Unknown", effectA' = effect, effectB' = effectB },
        all { effectB == "Unknown", effectB' = effect, effectA' = effectA }
      }
    }
  }
  // An acknowledgement can arrive in either order. A new commitment
  // renews both promises, regardless of earlier acknowledgements.
  action receipt = all {
    Set("Achieved", "Abandoning").contains(s.status),
    s' = s, via' = via, keep, any {
      all { owesA, owesA' = false, owesB' = owesB },
      all { owesB, owesB' = false, owesA' = owesA }
    }
  }
  action evolve = any {
    inspectEffect, receipt,
    all { readyToCompare, compareOption, keep, sameDebt },
    all { proceed, clear, owesA' = true, owesB' = true },
    all { not(owesA), not(owesB), settle, clear, sameDebt },
    all { other, clear, sameDebt }
  }
  val consistent = safe and (at("Decision") implies readyToCompare) and
    ((owesA or owesB) implies s.due)
}
