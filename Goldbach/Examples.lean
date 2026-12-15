import Goldbach.RouteStatements

namespace Goldbach

/-! Small exact natural-number tests. No numerical approximation to real zeros
is considered a proof here. `decide` produces a kernel-checkable proof. -/

example : pairCount 4 = 1 := by decide
example : pairCount 6 = 1 := by decide
example : pairCount 8 = 2 := by decide
example : pairCount 10 = 3 := by decide
example : pairCount 20 = 4 := by decide
example : missing 32 = ∅ := by decide

example : Represents 100 := by
  exact ⟨47, 53, by decide, by decide, by decide⟩

-- No positivity follows from an arbitrary PSD reflection alone.
example : reflected (reflection 4) (fun _ => 0) (fun _ => 0) = 0 := by
  simp [reflected]

end Goldbach
