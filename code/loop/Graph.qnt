// Three arbitrary Loops. parents.get(c) contains every purpose served by c.
// Discovery (Why) and decomposition (How) insert the SAME directed edge.
// Notification, peer feedback and delegation are not purpose edges.
module Graph {
  pure val ids = Set(1, 2, 3)
  var parents: int -> Set[int]
  var retired: Set[int]
  var inbox: Set[int]
  var interpreting: Set[int]

  action init = all {
    parents' = ids.mapBy(_ => Set()), retired' = Set(),
    inbox' = Set(), interpreting' = Set()
  }
  def open(i: int): bool = not(retired.contains(i))
  def reaches(a: int, b: int): bool =
    parents.get(a).contains(b) or
      parents.get(a).exists(p => parents.get(p).contains(b))
  def adjacent(i: int): Set[int] =
    parents.get(i).union(ids.filter(j => parents.get(j).contains(i)))

  action link(c: int, p: int): bool = all {
    open(c), open(p), c != p, not(reaches(p, c)), not(parents.get(c).contains(p)),
    parents' = parents.set(c, parents.get(c).union(Set(p))),
    inbox' = inbox.union(Set(c, p)), retired' = retired, interpreting' = interpreting
  }
  action unlink(c: int, p: int): bool = all {
    parents.get(c).contains(p),
    parents' = parents.set(c, parents.get(c).exclude(Set(p))),
    inbox' = inbox.union(Set(c, p)), retired' = retired, interpreting' = interpreting
  }
  // Release exactly one Loop and its edges. A newly orphaned Loop is
  // still active. The closing Loop has already settled its own obligations.
  action retire(i: int): bool = all {
    open(i), not(inbox.contains(i)), not(interpreting.contains(i)),
    parents' = ids.mapBy(j => if (i == j) Set() else parents.get(j).exclude(Set(i))),
    retired' = retired.union(Set(i)), inbox' = inbox.union(adjacent(i)),
    interpreting' = interpreting
  }
  action receive(i: int): bool = all {
    inbox.contains(i), not(interpreting.contains(i)),
    inbox' = inbox.exclude(Set(i)), interpreting' = interpreting.union(Set(i)),
    parents' = parents, retired' = retired
  }
  action understood(i: int): bool = all {
    interpreting.contains(i), interpreting' = interpreting.exclude(Set(i)),
    parents' = parents, retired' = retired, inbox' = inbox
  }
  action step = {
    nondet i = ids.oneOf()
    nondet j = ids.oneOf()
    any { link(i, j), unlink(i, j), retire(i), receive(i), understood(i) }
  }
  val safe = and {
    ids.forall(i => not(reaches(i, i))),
    ids.forall(i => parents.get(i).forall(p => not(reaches(p, i)))),
    retired.forall(i => adjacent(i).size() == 0 and
      not(inbox.contains(i)) and not(interpreting.contains(i)))
  }
  run sharedTest = init.then(link(3, 1)).then(link(3, 2))
    .then(receive(1)).then(understood(1)).then(retire(1))
    .then(all { assert(open(3) and parents.get(3) == Set(2) and inbox.contains(3)), receive(3) })
}
