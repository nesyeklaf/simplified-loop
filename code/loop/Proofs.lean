import Std

/- The checker appends the distinct projections of all reachable Loop edges
   to a temporary copy. Lean checks the table by kernel reduction. The bridge
   trusts TLC, the compiler, the DOT reader and the field projection. -/
namespace LoopProof

structure Edge where
  beforeReview : Bool
  fromReflection : Bool
  revision : Bool
  reviewed : Bool
  bindingStage : Bool
  terminal : Bool
  due : Bool
  completed : Bool
  verified : Bool
  validated : Bool

def ok (e : Edge) : Bool :=
  (!e.reviewed || (!e.revision && (e.beforeReview || e.fromReflection))) &&
  (!e.bindingStage || e.reviewed) &&
  (!e.terminal || !e.due) &&
  (!e.completed || (e.verified && e.validated))

-- A second history bit records whether Reflection occurred since revision.
-- It is NOT read from the model's reviewed field.
def update (seen : Bool) (e : Edge) : Bool :=
  !e.revision && (seen || e.fromReflection)

inductive Path (edges : List Edge) : Bool → Bool → Prop
  | start : Path edges false false
  | extend {seen : Bool} (e : Edge) (mem : e ∈ edges)
      (prev : Path edges e.beforeReview seen) :
      Path edges e.reviewed (update seen e)

theorem history {es : List Edge} (cert : es.all ok = true)
    {r seen : Bool} (p : Path es r seen) : r = true → seen = true := by
  induction p with
  | start => simp
  | @extend seen e mem _ ih =>
    have h := List.all_eq_true.mp cert e mem
    simp [ok] at h
    intro rev
    have d := h.1.1.1
    simp [rev] at d
    simp [update, d.1]
    exact d.2.imp ih id

def Safe (es : List Edge) : Prop :=
  ∀ (e : Edge) (seen : Bool), e ∈ es → Path es e.beforeReview seen →
    (e.bindingStage = true → seen = true) ∧
    (e.terminal = true → e.due = false) ∧
    (e.completed = true → e.verified = true ∧ e.validated = true)

theorem sound (es : List Edge) (cert : es.all ok = true)
    (source : es.all (fun e => !e.bindingStage || !e.fromReflection) = true) :
    Safe es := by
  intro e seen mem p
  have h := List.all_eq_true.mp cert e mem
  have hs := List.all_eq_true.mp source e mem
  simp [ok] at h
  refine ⟨?_, ?_, ?_⟩
  · intro binding
    simp [binding] at hs
    have r := h.1.1.2
    simp [binding] at r
    have g := h.1.1.1
    simp [r, hs] at g
    exact history cert p g.2
  · intro last
    have g := h.1.2
    simpa [last] using g
  · intro success
    simpa [success] using h.2

-- Unbounded counterpart of Review.qnt, without the three-version cutoff.
-- A stale completion is allowed, but only a matching version can be chosen.
structure Review where
  version : Nat
  pending : Nat
  reviewed : Nat
  chosen : Nat

inductive Reach : Review → Prop
  | start : Reach ⟨1, 0, 0, 0⟩
  | beginReview {s : Review} : Reach s → s.chosen = 0 → s.pending = 0 →
      s.reviewed ≠ s.version → Reach { s with pending := s.version }
  | revise {s : Review} : Reach s → s.chosen = 0 →
      Reach { s with version := s.version + 1, reviewed := 0 }
  | finish {s : Review} : Reach s → s.chosen = 0 → 0 < s.pending →
      Reach { s with reviewed := s.pending, pending := 0 }
  | decide {s : Review} : Reach s → s.chosen = 0 → 0 < s.version →
      s.version = s.reviewed → Reach { s with chosen := s.version }

theorem versionSafety {s : Review} (p : Reach s) :
    0 < s.version ∧ s.pending ≤ s.version ∧ s.reviewed ≤ s.version ∧
    (s.chosen ≠ 0 → s.chosen = s.version ∧ s.chosen = s.reviewed) := by
  induction p <;> simp_all <;> omega

-- Removing one purpose is not a decision for any other purpose.
def detach (supports : Nat → Nat → Prop) (retired child parent : Nat) : Prop :=
  child ≠ retired ∧ parent ≠ retired ∧ supports child parent

theorem independentPurpose (supports : Nat → Nat → Prop) (r c p : Nat)
    (hc : c ≠ r) (hp : p ≠ r) :
    detach supports r c p ↔ supports c p := by
  simp [detach, hc, hp]

-- An arbitrary finite set of obligations represented by an outstanding count.
-- This proves progress per acknowledgement, not arrival of acknowledgements.
inductive Stop : Nat → Nat → Prop
  | release : Stop 0 1
  | settle {n k : Nat} : Stop n k → Stop (n + 1) (k + 1)

theorem canSettle (n : Nat) : Stop n (n + 1) := by
  induction n with
  | zero => exact Stop.release
  | succ _ ih => exact Stop.settle ih

theorem cannotSkip {n k : Nat} (h : Stop n k) : k = n + 1 := by
  induction h <;> simp_all

-- After NewConflict, no path made only of non-resolving moves
-- can reach a final state or lose the recorded conflict.
structure ConflictEdge where
  before : Bool
  detected : Bool
  resolved : Bool
  after : Bool
  terminal : Bool

def preserves (e : ConflictEdge) : Bool :=
  (!(e.detected || (e.before && !e.resolved)) || e.after) &&
  (!e.after || !e.terminal)

inductive Pending (es : List ConflictEdge) : Bool → Bool → Prop
  | detected (e : ConflictEdge) (mem : e ∈ es) (found : e.detected = true) :
      Pending es e.after e.terminal
  | more (e : ConflictEdge) (mem : e ∈ es) (waits : e.resolved = false)
      {t : Bool} (prev : Pending es e.before t) : Pending es e.after e.terminal

theorem pendingConflict {es : List ConflictEdge} (cert : es.all preserves = true)
    {c t : Bool} (p : Pending es c t) : c = true ∧ t = false := by
  induction p with
  | detected e mem found =>
    have h := List.all_eq_true.mp cert e mem
    simp [preserves, found] at h
    exact ⟨h.1, by simpa [h.1] using h.2⟩
  | more e mem waits prev ih =>
    have h := List.all_eq_true.mp cert e mem
    simp [preserves, waits, ih.1] at h
    exact ⟨h.1, by simpa [h.1] using h.2⟩

end LoopProof
