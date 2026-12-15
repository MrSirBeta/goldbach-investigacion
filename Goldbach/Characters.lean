import Goldbach.Weights

/-! Chs. 03, 05, 28, 32, 36, 48, 50: finite character orthogonality.
The inverse-character kernel is proved using Mathlib's full-character
orthogonality. The conversion to the normalized complex inner product on
prime supports is stated separately until all transport lemmas are ported. -/

namespace Goldbach
open scoped BigOperators
noncomputable section

abbrev Character (N : ℕ) := DirichletCharacter ℂ N

def oddCharacters (N : ℕ) : Finset (Character N) := by
  classical
  exact Finset.univ.filter (fun χ => χ (-1 : ZMod N) = -1)

theorem parity_values {N : ℕ} (χ : Character N) :
    χ (-1 : ZMod N) = 1 ∨ χ (-1 : ZMod N) = -1 := by
  have hs : χ (-1 : ZMod N) * χ (-1 : ZMod N) = 1 := by
    rw [← map_mul]
    simp
  have hprod : (χ (-1 : ZMod N) - 1) * (χ (-1 : ZMod N) + 1) = 0 := by
    calc
      _ = χ (-1 : ZMod N) * χ (-1 : ZMod N) - 1 := by ring
      _ = 0 := by rw [hs]; ring
  rcases mul_eq_zero.mp hprod with h | h
  · exact Or.inl (sub_eq_zero.mp h)
  · right
    linear_combination h

/-- The actual odd-character kernel, before division by totient N. -/
def parityKernel (N : ℕ) (a b : ZMod N) : ℂ :=
  ∑ χ : Character N, (1 - χ (-1 : ZMod N)) * (χ a⁻¹ * χ b)

theorem parityKernel_eq (N : ℕ) [NeZero N] (a b : ZMod N) (ha : IsUnit a) :
    parityKernel N a b =
      (if a = b then (Nat.totient N : ℂ) else 0) -
      (if a = -b then (Nat.totient N : ℂ) else 0) := by
  classical
  unfold parityKernel
  calc
    _ = ∑ χ : Character N, (χ a⁻¹ * χ b - χ a⁻¹ * χ (-b)) := by
      apply Finset.sum_congr rfl
      intro χ _
      have hm : χ (-b) = χ (-1 : ZMod N) * χ b := by
        calc
          χ (-b) = χ ((-1 : ZMod N) * b) := by rw [neg_one_mul]
          _ = _ := map_mul χ _ _
      rw [hm]
      ring
    _ = _ := by
      rw [Finset.sum_sub_distrib,
        DirichletCharacter.sum_char_inv_mul_char_eq ℂ ha b,
        DirichletCharacter.sum_char_inv_mul_char_eq ℂ ha (-b)]

/-- Parity weighting is exactly twice summing over the odd characters. -/
theorem signed_sum_eq_odd (N : ℕ) (F : Character N → ℂ) :
    (∑ χ : Character N, (1 - χ (-1 : ZMod N)) * F χ) =
      2 * (∑ χ ∈ oddCharacters N, F χ) := by
  classical
  unfold oddCharacters
  rw [Finset.sum_filter, Finset.mul_sum]
  -- The equality is discharged term by term by character parity.
  apply Finset.sum_congr rfl
  intro χ _
  rcases parity_values χ with h | h
  · simp [h] <;> norm_num
  · simp [h] <;> ring

/-- Real sequence transform at a character, with the exact finite support. -/
def charTransform (N : ℕ) (f : Fin (N + 1) → ℝ) (χ : Character N) : ℂ :=
  ∑ i, (f i : ℂ) * χ (i.val : ZMod N)

def oddInner (N : ℕ) (F G : Character N → ℂ) : ℂ :=
  (2 : ℂ) / (Nat.totient N : ℂ) *
    (∑ χ ∈ oddCharacters N, F χ * star (G χ))

def oddEnergy (N : ℕ) (F : Character N → ℂ) : ℝ :=
  (2 : ℝ) / (Nat.totient N : ℝ) *
    (∑ χ ∈ oddCharacters N, ‖F χ‖ ^ 2)

theorem oddEnergy_nonneg (N : ℕ) (F : Character N → ℂ) : 0 ≤ oddEnergy N F := by
  unfold oddEnergy
  exact mul_nonneg (div_nonneg (by norm_num) (by positivity))
    (Finset.sum_nonneg (fun χ _ => sq_nonneg ‖F χ‖))

def UnitSupport (N : ℕ) (f : Fin (N + 1) → ℝ) : Prop :=
  ∀ i, ¬Nat.Coprime i.val N → f i = 0

/-- Exact analytic/algebraic interface (50.1). This is a statement, not a proof.
The kernel theorem above supplies the principal orthogonality step. -/
def OddParseval : Prop :=
  ∀ N : ℕ, 2 < N → ∀ f g : Fin (N + 1) → ℝ,
    UnitSupport N f → UnitSupport N g →
      oddInner N (charTransform N f) (charTransform N g) =
        (((∑ i, f i * g i) - reflected (reflection N) f g : ℝ) : ℂ)

/-- Once the exact odd-energy formula is available, its strict deficit proves
an ordinary prime pair. No spectral statistical assumption is hidden here. -/
theorem pair_of_odd_energy_deficit (W : Weight) (N : ℕ) (E : ℝ)
    (hidentity : E = diagonal (fun i : Fin (N + 1) => weightedPrime W N i.val) - GW W N)
    (hgap : E < diagonal (fun i : Fin (N + 1) => weightedPrime W N i.val)) : Represents N := by
  apply represents_of_GW_pos (W := W)
  linarith

end
end Goldbach
