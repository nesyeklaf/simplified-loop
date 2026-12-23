// Composition: one focal Loop, two parent interests and two Actors.
// The surroundings can change between ANY two Stage moves. Authority
// belongs to a role, not to the existence of a parent or a Child Loop.
module System {
  import Loop.* from "./Loop"
  var owner: str
  var offered: bool
  // One representative missing prerequisite at a time; the permission
  // predicate itself is also exercised for simultaneous missing grants.
  var grant: str
  var parentA: bool
  var parentB: bool
  var alert: bool

  pure def permitted(capable: bool, authority: bool, responsible: bool,
                     autonomous: bool, consent: bool): bool =
    capable and authority and responsible and (autonomous or consent)
  // Principal acts independently. Delegate must obtain current consent.
  pure val profiles = Set("Ready", "Incapable", "Unauthorized", "Unassigned", "NeedsConsent")
  val allowed = permitted(grant != "Incapable", grant != "Unauthorized",
    grant != "Unassigned", owner == "Principal", grant != "NeedsConsent")
  action start = all {
    init, owner' = "Principal", offered' = false, grant' = "Ready",
    parentA' = true, parentB' = true, alert' = false
  }
  action stableRole = all { owner' = owner, offered' = offered, grant' = grant }
  action stableLinks = all { parentA' = parentA, parentB' = parentB, alert' = alert }
  action still = all { s' = s, via' = via }
  action changeRole = all {
    still, stableLinks, any {
      all { not(offered), allowed, offered' = true, owner' = owner, grant' = grant },
      all { offered, allowed, offered' = false, grant' = "NeedsConsent",
        owner' = if (owner == "Principal") "Delegate" else "Principal" },
      all { offered, offered' = false, owner' = owner, grant' = grant },
      {
        nondet nextGrant = profiles.oneOf()
        all { nextGrant != grant, grant' = nextGrant, owner' = owner, offered' = false }
      }
    }
  }
  // An edge can disappear in either order. The notification does not
  // retire the Child. Peer communication produces the same kind of input.
  action outside = all {
    still, stableRole, alert' = true, any {
      all { parentA, parentA' = false, parentB' = parentB },
      all { parentB, parentB' = false, parentA' = parentA },
      all { not(alert), parentA' = parentA, parentB' = parentB }
    }
  }
  action deliver = all {
    alert, stableRole, parentA' = parentA, parentB' = parentB, alert' = false,
    any {
      all { active, move("Changed", "Awareness", fresh(s)) },
      all { not(active), s.status != "Abandoning", wake },
      // Stopping is irreversible in this episode; added consequences must
      // still be acknowledged, even after an earlier settlement.
      all { s.status == "Abandoning",
        state("MoreDue", "Abandoning", { ...s, due: true }) }
    }
  }
  action advance = all {
    not(alert), stableRole, stableLinks,
    any {
      all { allowed, step, not(finalState), not(offered) },
      all { not(allowed), active, s.stage != "Awareness",
        state("BlockedBySeam", "Blocked", clearPlan(s)) }
    }
  }
  action evolve = all { not(finalState), any { advance, changeRole, outside, deliver } }
  val consistent = safe and (finalState implies (not(alert) and not(offered)))
  run permissionTest = all {
    assert(not(permitted(false, false, false, false, false))),
    assert(not(permitted(false, true, true, true, true))),
    assert(not(permitted(true, false, true, true, true))),
    assert(not(permitted(true, true, false, true, true))),
    assert(not(permitted(true, true, true, false, false))),
    assert(permitted(true, true, true, false, true)), start
  }
}
