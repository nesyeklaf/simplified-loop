// Concurrency cut: one review can return after its Intent changes.
// Generation 0 is absent. A fresh Intent always receives a fresh identity.
module Review {
  var version: int
  var pending: int
  var reviewed: int
  var chosen: int

  pure def valid(v: int, r: int): bool = v > 0 and v == r
  action init = all { version' = 1, pending' = 0, reviewed' = 0, chosen' = 0 }
  action begin = all {
    pending == 0, reviewed != version,
    pending' = version, version' = version, reviewed' = reviewed, chosen' = 0
  }
  action revise = all {
    version < 3, version' = version + 1, pending' = pending, reviewed' = 0, chosen' = 0
  }
  action finish = all {
    pending > 0, pending' = 0, reviewed' = pending, version' = version, chosen' = 0
  }
  action decide = all {
    valid(version, reviewed), chosen' = version,
    version' = version, pending' = pending, reviewed' = reviewed
  }
  action step = all { chosen == 0, any { begin, revise, finish, decide } }
  val safe = chosen == 0 or chosen == reviewed
  run staleTest = init.then(begin).then(revise).then(finish)
    .then(all { assert(not(valid(version, reviewed))), begin }).then(finish).then(decide)
    .then(all { assert(chosen == 2), version' = version, pending' = pending, reviewed' = reviewed, chosen' = chosen })
}
