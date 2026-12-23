// A Loop is a protocol, not a prescribed itinerary. Each named action
// records the reason for the move. External judgments are choices, not facts
// inferred by the checker. A changed scope invalidates all dependent evidence.
module Loop {
  type Snapshot = {
    stage: str, status: str, intent: bool, reviewed: bool, criteria: bool,
    verified: bool, validated: bool, conflict: bool, committed: bool,
    due: bool, approved: bool, planned: bool
  }
  var s: Snapshot
  var via: str

  pure val initial = {
    stage: "Awareness", status: "Active", intent: false, reviewed: false,
    criteria: false, verified: false, validated: false, conflict: false,
    committed: false, due: false, approved: false, planned: false
  }
  action init = all { s' = initial, via' = "Enter" }
  val active = s.status == "Active"
  def at(p: str): bool = active and s.stage == p
  pure def clearPlan(x: Snapshot): Snapshot =
    { ...x, approved: false, planned: false }
  pure def fresh(x: Snapshot): Snapshot =
    { ...clearPlan(x), verified: false, validated: false }
  pure def invalidate(x: Snapshot): Snapshot =
    { ...fresh(x), reviewed: false, criteria: false }
  action move(event: str, dst: str, x: Snapshot): bool =
    all { s' = { ...x, stage: dst }, via' = event }
  action state(event: str, status: str, x: Snapshot): bool =
    all { s' = { ...x, status: status }, via' = event }

  // 01 Awareness. Input may originate outside this Loop, including a Seam.
  action notice = all { at("Awareness"), move("Notice", "Sensemaking", s) }

  // 02 Sensemaking. Ignore is never a way to erase an earlier commitment.
  action interpret = all {
    at("Sensemaking"),
    any {
      move("Observe", "Awareness", fresh(s)),
      all { not(s.committed), not(s.intent), state("Ignore", "Dismissed", s) },
      state("Defer", "Deferred", s),
      // After Clarify a new interpretation must arrive, not the same draft.
      all { via != "Clarify", move("Want", "Intent", invalidate(s)) },
      all { via == "Clarify", move("Reframe", "Intent", invalidate(s)) },
      all { s.intent, move("Question", "Reflection", invalidate(s)) },
      all { s.reviewed, s.criteria, move("Verify", "Gap Analysis", s) },
      all { s.reviewed, s.criteria, move("Validate", "Reflection", s) }
    }
  }

  // 03 Intent. Drafting is not adoption. No reviewed evidence survives a revision.
  action formulate = all {
    at("Intent"),
    any {
      move("NeedInput", "Awareness", s),
      move("Clarify", "Sensemaking", s),
      move("Formulate", "Reflection", { ...invalidate(s), intent: true })
    }
  }

  // 04 Reflection. A conflicting or unwanted committed Intent is still
  // reviewed. It needs options, not a hidden decision in Reflection.
  action reflect = all {
    at("Reflection"), s.intent,
    any {
      move("Investigate", "Awareness", invalidate(s)),
      move("Reinterpret", "Sensemaking", invalidate(s)),
      move("Revise", "Intent", invalidate(s)),
      state("Postpone", "Deferred", invalidate(s)),
      all { not(s.committed), not(s.conflict), state("Decline", "Dismissed",
        { ...invalidate(s), reviewed: true }) },
      // Match asks for Validation. Reaffirming the original purpose
      // alone would permit an endless Affirm / Define / Match cycle.
      all { not(s.criteria),
        move("Affirm", "Success Criteria", { ...invalidate(s), reviewed: true }) },
      move("Conflict", "Success Criteria",
        { ...invalidate(s), reviewed: true, conflict: true }),
      all { s.committed, move("Reconsider", "Success Criteria",
        { ...invalidate(s), reviewed: true, conflict: true }) },
      all { s.reviewed, s.criteria,
        move("Fits", "Gap Analysis", { ...s, validated: true }) },
      all { s.reviewed, s.criteria,
        move("Misses", "Success Criteria", { ...fresh(s), criteria: false }) }
    }
  }

  // 05 Success Criteria means both Contract and a way to establish Proof.
  action specify = all {
    at("Success Criteria"), s.reviewed,
    any {
      move("Define", "Gap Analysis", { ...fresh(s), criteria: true }),
      move("Why", "Reflection", invalidate(s)),
      move("MissingBasis", "Awareness", fresh(s))
    }
  }

  // 06 Gap Analysis. Unknown is neither a gap nor evidence of success.
  // Fits and Match can arrive in either order for the same observation.
  action compare = all {
    at("Gap Analysis"), s.reviewed, s.criteria,
    any {
      move("Unknown", "Awareness", fresh(s)),
      move("RepairCriteria", "Success Criteria", { ...fresh(s), criteria: false }),
      all { not(s.verified), move("Gap", "Exploration", fresh(s)) },
      all { s.conflict, move("TradeOff", "Exploration", fresh(s)) },
      all { not(s.conflict), not(s.validated),
        move("Match", "Reflection", { ...s, verified: true }) },
      all { not(s.conflict), s.validated,
        state("Satisfy", "Achieved", { ...s, verified: true }) }
    }
  }

  // 07 and 08. Inaction, changing course, transfer and stop are options.
  action explore = all { at("Exploration"), any {
    move("Options", "Evaluation", s),
    move("RethinkGap", "Gap Analysis", s),
    move("SeekOptions", "Awareness", fresh(s))
  } }
  action compareOption = all { at("Evaluation"), move("Compared", "Decision", s) }
  action evaluate = all { at("Evaluation"), any {
    move("Alternatives", "Exploration", s),
    move("Uncertain", "Awareness", fresh(s)),
    move("NewConflict", "Reflection", { ...invalidate(s), conflict: true })
  } }

  // 09 Decision resolves the trade-off, never silently releases obligations.
  val resolved = { ...s, conflict: false }
  action proceed = all { at("Decision"), s.reviewed, s.criteria,
    move("Proceed", "Planning",
      { ...resolved, approved: true, committed: true, due: true }) }
  action choose = all { at("Decision"), s.reviewed, s.criteria, any {
    move("ChangeIntent", "Intent", invalidate(resolved)),
    move("CompareAgain", "Evaluation", s),
    state("Wait", "Deferred", s),
    move("Inaction", "Awareness", fresh(resolved)),
    all { not(s.committed), state("Reject", "Dismissed", resolved) },
    all { s.committed, state("Stop", "Abandoning", resolved) }
  } }

  // 10 Planning. Decomposing may create a Child; it is not Delegation.
  action plan = all { at("Planning"), s.approved, any {
    move("Ready", "Execution", { ...s, planned: true }),
    move("Infeasible", "Exploration", clearPlan(s)),
    move("Reprice", "Evaluation", clearPlan(s)),
    state("Dependency", "Blocked", clearPlan(s))
  } }

  // 11 Execution. Partial effects and failures also return via Awareness.
  action perform = all { at("Execution"), s.planned, any {
    move("Act", "Awareness", fresh(s)),
    move("Partial", "Awareness", fresh(s)),
    move("Failed", "Awareness", fresh(s)),
    move("Replan", "Planning", { ...s, planned: false })
  } }

  // An observation that invalidates a decision can interrupt any active
  // Stage after Awareness. Missing authority is a blocker, not abandonment.
  action interrupt = all { active, s.stage != "Awareness", any {
    move("Changed", "Awareness", fresh(s)),
    state("BlockedBySeam", "Blocked", clearPlan(s))
  } }
  action wake = any {
    all { s.status == "Deferred", move("Resume", "Awareness",
      { ...fresh(s), status: "Active" }) },
    all { s.status == "Blocked", move("Unblock", "Awareness",
      { ...fresh(s), status: "Active" }) },
    all { s.status == "Achieved", move("Reopen", "Awareness",
      { ...fresh(s), status: "Active" }) }
  }

  // An outstanding commitment includes any unfinished transfer or notice.
  // Settle is the acknowledgement of the last one, not a timer.
  action settle = all { s.due, Set("Achieved", "Abandoning").contains(s.status),
      state("Settle", s.status, { ...s, due: false }) }
  action close = any {
    all { s.status == "Achieved", not(s.due), state("Close", "Completed", s) },
    all { s.status == "Abandoning", not(s.due), state("Release", "Abandoned", s) }
  }
  action other = any {
    notice, interpret, formulate, reflect, specify, compare, explore,
    evaluate, choose, plan, perform, interrupt, wake, close
  }

  action step = any { other, compareOption, proceed, settle }

  val needsReview = Set("Success Criteria", "Gap Analysis", "Exploration",
    "Evaluation", "Decision", "Planning", "Execution").contains(s.stage)
  val needsContract = needsReview and s.stage != "Success Criteria"
  val adopted = active and Set("Planning", "Execution").contains(s.stage)
  val success = Set("Achieved", "Completed").contains(s.status)
  val finalState = Set("Completed", "Abandoned", "Dismissed").contains(s.status)
  val safe = and {
    (via == "NewConflict") implies s.conflict,
    s.conflict implies (s.intent and not(finalState)),
    s.reviewed implies s.intent,
    s.criteria implies s.reviewed,
    (s.verified or s.validated) implies s.criteria,
    needsReview implies s.reviewed, needsContract implies s.criteria,
    s.approved == adopted, s.planned == (active and s.stage == "Execution"),
    adopted implies (s.committed and not(s.conflict)),
    s.due implies s.committed,
    success implies (s.verified and s.validated and not(s.conflict)),
    s.status == "Dismissed" implies (not(s.committed) and (not(s.intent) or s.reviewed)),
    Set("Abandoning", "Abandoned").contains(s.status) implies
      (s.committed and s.stage == "Decision" and not(s.conflict)),
    finalState implies not(s.due)
  }
}
