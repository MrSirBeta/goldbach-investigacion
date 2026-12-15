import Goldbach.Characters

/-! Ch. 52: averaging on fibres of chi ↦ chi². This part is finite algebra.
No distribution of zeros or probabilistic independence is used. -/

namespace Goldbach
open scoped BigOperators
noncomputable section

variable {α β : Type*}

def fibre (s : Finset α) (k : α → β) (x : α) : Finset α := by
  classical
  exact s.filter (fun y => k y = k x)

def fibreAverage (s : Finset α) (k : α → β) (F : α → ℂ) (x : α) : ℂ :=
  (∑ y ∈ fibre s k x, F y) / ((fibre s k x).card : ℂ)

theorem mem_fibre_self (s : Finset α) (k : α → β) {x : α} (hx : x ∈ s) :
    x ∈ fibre s k x := by
  classical
  simp [fibre, hx]

theorem fibre_eq_of_key_eq (s : Finset α) (k : α → β) {x y : α}
    (h : k x = k y) : fibre s k x = fibre s k y := by
  classical
  ext z
  simp [fibre, h]

theorem fibreAverage_const (s : Finset α) (k : α → β) (H : β → ℂ)
    {x : α} (hx : x ∈ s) :
    fibreAverage s k (fun y => H (k y)) x = H (k x) := by
  classical
  have hcard : 0 < (fibre s k x).card := Finset.card_pos.mpr ⟨x, mem_fibre_self s k hx⟩
  have hn : ((fibre s k x).card : ℂ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hcard)
  have hsum : (∑ y ∈ fibre s k x, H (k y)) =
      ∑ _y ∈ fibre s k x, H (k x) := by
    apply Finset.sum_congr rfl
    intro y hy
    have hk : k y = k x := (Finset.mem_filter.mp (show y ∈ s.filter (fun z => k z = k x) from hy)).2
    rw [hk]
  unfold fibreAverage
  rw [hsum, Finset.sum_const, nsmul_eq_mul]
  field_simp [hn] <;> ring

theorem fibreAverage_idempotent (s : Finset α) (k : α → β) (F : α → ℂ)
    {x : α} (hx : x ∈ s) :
    fibreAverage s k (fibreAverage s k F) x = fibreAverage s k F x := by
  classical
  have hcard : 0 < (fibre s k x).card := Finset.card_pos.mpr ⟨x, mem_fibre_self s k hx⟩
  have hn : ((fibre s k x).card : ℂ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hcard)
  have hsum : (∑ y ∈ fibre s k x, fibreAverage s k F y) =
      ∑ _y ∈ fibre s k x, fibreAverage s k F x := by
    apply Finset.sum_congr rfl
    intro y hy
    have hk : k y = k x := (Finset.mem_filter.mp (show y ∈ s.filter (fun z => k z = k x) from hy)).2
    unfold fibreAverage
    rw [fibre_eq_of_key_eq s k hk]
  -- Unfold only the outer average (the inner averages must stay grouped).
  change (∑ y ∈ fibre s k x, fibreAverage s k F y) /
    ((fibre s k x).card : ℂ) = fibreAverage s k F x
  rw [hsum, Finset.sum_const, nsmul_eq_mul]
  field_simp [hn] <;> ring

def charSquare {N : ℕ} (χ : Character N) : Character N := χ ^ 2

def squareProjection (N : ℕ) (F : Character N → ℂ) (χ : Character N) : ℂ :=
  fibreAverage (oddCharacters N) charSquare F χ

/-- Exact cancellation (I-Pi) of any function depending only on chi². -/
theorem square_component_eliminated (N : ℕ) (H : Character N → ℂ)
    {χ : Character N} (hχ : χ ∈ oddCharacters N) :
    H (charSquare χ) - squareProjection N (fun ψ => H (charSquare ψ)) χ = 0 := by
  unfold squareProjection
  rw [fibreAverage_const (oddCharacters N) charSquare H hχ]
  ring

end
end Goldbach
