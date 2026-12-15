import Goldbach.Spectra

/-! Logical certificates shared by the project's successive routes.
Every unproved analytic estimate occurs as an explicit argument. -/

namespace Goldbach
open scoped BigOperators
noncomputable section

/-- Uniform bound on sufficiently large even integers. -/
def UniformEvenBound (f scale : ℕ → ℝ) : Prop :=
  ∃ C : ℝ, 0 < C ∧ EventuallyEven (fun n => |f n| ≤ C * scale n)

def logScale (N : ℕ) : ℝ := Real.log (2 * (N : ℝ))

def errorScale (a : ℝ) (b : ℕ) (N : ℕ) : ℝ := (N : ℝ) ^ a * logScale N ^ b

def normalizedGW (W : Weight) (N : ℕ) : ℝ := GW W N / (N : ℝ)

/-- A signed lower bound for a prime-only count. -/
theorem pair_of_lower_bound {N : ℕ} {main residual err : ℝ}
    (h : main + residual - err ≤ G N) (hgap : err < main + residual) : Represents N := by
  apply represents_of_G_pos
  linarith

theorem eventual_of_lower_bound (main residual err : ℕ → ℝ)
    (h : EventuallyEven (fun n => main n + residual n - err n ≤ G n))
    (hgap : EventuallyEven (fun n => err n < main n + residual n)) : Eventual := by
  apply eventuallyEven_mono (eventuallyEven_and h hgap)
  intro n _ hn
  exact pair_of_lower_bound hn.1 hn.2

/-- Covers O5–O19 once each route's own decomposition and error budget is proved.
The same residual and error must occur in both premises. -/
theorem eventual_of_signed_residual (main residual err : ℕ → ℝ)
    (h : EventuallyEven (fun n => main n - residual n - err n ≤ G n))
    (hgap : EventuallyEven (fun n => residual n + err n < main n)) : Eventual := by
  apply eventuallyEven_mono (eventuallyEven_and h hgap)
  intro n _ hn
  apply represents_of_G_pos
  linarith [hn.1, hn.2]

/-- Transfer of the square-root envelope, without asserting it. -/
theorem eventual_of_normalized_envelope (err : ℕ → ℝ)
    (hS : EventuallyEven (fun n => 0 < singular n))
    (hE : EventuallyEven (fun n => |G n / singular n - (n : ℝ)| ≤ err n))
    (hgap : EventuallyEven (fun n => err n < (n : ℝ))) : Eventual := by
  apply eventuallyEven_mono (eventuallyEven_and (eventuallyEven_and hS hE) hgap)
  intro n _ hn
  have hpos : 0 < G n / singular n := by
    have hl := (abs_le.mp hn.1.2).1
    linarith [hn.2]
  apply represents_of_G_pos
  by_contra hno
  have hz : G n ≤ 0 := le_of_not_gt hno
  have := div_nonpos_of_nonpos_of_nonneg hz (le_of_lt hn.1.1)
  linarith

/-- General comparison theorem (O20), with an explicitly dominated transfer error. -/
theorem eventual_of_comparison (W : Weight) (D err : ℕ → ℝ)
    (htransfer : EventuallyEven (fun n => |normalizedGW W n - D n| ≤ err n))
    (hgap : EventuallyEven (fun n => err n < D n)) : Eventual := by
  apply eventuallyEven_mono (eventuallyEven_and htransfer hgap)
  intro n ht hn
  have hpos : 0 < normalizedGW W n := by
    have hl := (abs_le.mp hn.1).1
    linarith [hn.2]
  apply represents_of_GW_pos (W := W)
  unfold normalizedGW at hpos
  by_contra hno
  have hz : GW W n ≤ 0 := le_of_not_gt hno
  have := div_nonpos_of_nonpos_of_nonneg hz (show (0 : ℝ) ≤ (n : ℝ) by positivity)
  linarith

/-- Exact statement of the transfer estimate (51.3), for the actual zero catalogues. -/
def ComparisonTransfer (W : Weight) (A : SpectrumFamily) : Prop :=
  ∃ C : ℝ, 0 < C ∧ EventuallyEven (fun n =>
    |normalizedGW W n - delta W A n| ≤ C * errorScale (-(1/4 : ℝ)) 3 n)

/-- O20 is open. It is a proposition, not an assumed global theorem. -/
def O20 (W : Weight) (A : SpectrumFamily) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ δ < 1/4 ∧ EventuallyEven (fun n =>
    (n : ℝ) ^ (-(1/4 : ℝ) + δ) ≤ delta W A n)

/-- This elementary analytic domination is isolated for a later Mathlib proof. -/
def PowerLogDominance : Prop := ∀ (C δ : ℝ), 0 < C → 0 < δ →
  EventuallyEven (fun n => C * errorScale (-(1/4 : ℝ)) 3 n <
    (n : ℝ) ^ (-(1/4 : ℝ) + δ))

theorem eventual_from_O20 (W : Weight) (A : SpectrumFamily)
    (transfer : ComparisonTransfer W A) (gap : O20 W A)
    (dom : PowerLogDominance) : Eventual := by
  obtain ⟨C, hC, ht⟩ := transfer
  obtain ⟨δ, hδ, _, hg⟩ := gap
  have hdom := dom C δ hC hδ
  have hgap : EventuallyEven (fun n => C * errorScale (-(1/4 : ℝ)) 3 n < delta W A n) := by
    apply eventuallyEven_mono (eventuallyEven_and hdom hg)
    intro n _ hn
    exact lt_of_lt_of_le hn.1 hn.2
  exact eventual_of_comparison W (delta W A) (fun n => C * errorScale (-(1/4 : ℝ)) 3 n) ht hgap

/-- Effective form: an explicitly checked interval and the identical threshold. -/
theorem strong_from_O20_at (W : Weight) (A : SpectrumFamily) (B : ℕ) (C : ℝ)
    (finite : missing B = ∅)
    (transfer : ∀ n, B ≤ n → Target n →
      |normalizedGW W n - delta W A n| ≤ C * errorScale (-(1/4 : ℝ)) 3 n)
    (gap : ∀ n, B ≤ n → Target n → C * errorScale (-(1/4 : ℝ)) 3 n < delta W A n) : Strong := by
  apply strong_of_threshold finite
  intro n hn ht
  have hp := (abs_le.mp (transfer n hn ht)).1
  have hg := gap n hn ht
  have hpos : 0 < normalizedGW W n := by linarith
  apply represents_of_GW_pos (W := W)
  unfold normalizedGW at hpos
  by_contra hno
  have hz : GW W n ≤ 0 := le_of_not_gt hno
  have := div_nonpos_of_nonpos_of_nonneg hz (show (0 : ℝ) ≤ (n : ℝ) by positivity)
  linarith

end
end Goldbach
