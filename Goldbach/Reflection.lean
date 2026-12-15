import Goldbach.Basic

/-! Chs. 01, 04, 05, 06, 17, 41 and 50: exact finite reflection algebra.
Normalization: the character odd energy in Ch. 50 is D-G, i.e. twice
ordinary squared norm of the antisymmetric projection. -/

namespace Goldbach

open scoped BigOperators
noncomputable section

/-- Reflection p ↦ N-p on {0,...,N}. Endpoints have zero prime weights. -/
def reflection (N : ℕ) : Fin (N + 1) ≃ Fin (N + 1) where
  toFun i := ⟨N - i.val, by omega⟩
  invFun i := ⟨N - i.val, by omega⟩
  left_inv i := by
    apply Fin.ext
    change N - (N - i.val) = i.val
    have hi := i.isLt
    omega
  right_inv i := by
    apply Fin.ext
    change N - (N - i.val) = i.val
    have hi := i.isLt
    omega

@[simp] theorem reflection_val (N : ℕ) (i : Fin (N + 1)) :
    (reflection N i).val = N - i.val := rfl

@[simp] theorem reflection_involution (N : ℕ) (i : Fin (N + 1)) :
    reflection N (reflection N i) = i := by
  apply Fin.ext
  simp only [reflection_val]
  have hi := i.isLt
  omega

variable {ι : Type*} [Fintype ι]

def diagonal (f : ι → ℝ) : ℝ := ∑ i, f i ^ 2

def reflected (J : ι → ι) (f g : ι → ℝ) : ℝ := ∑ i, f i * g (J i)

def oddProjection (J : ι → ι) (f : ι → ℝ) (i : ι) : ℝ := (f i - f (J i)) / 2

def evenProjection (J : ι → ι) (f : ι → ℝ) (i : ι) : ℝ := (f i + f (J i)) / 2

theorem split_vector (J : ι → ι) (f : ι → ℝ) (i : ι) :
    evenProjection J f i + oddProjection J f i = f i := by
  unfold evenProjection oddProjection
  ring

theorem reflected_nonneg (J : ι → ι) (f : ι → ℝ) (hf : ∀ i, 0 ≤ f i) :
    0 ≤ reflected J f f := by
  unfold reflected
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hf i) (hf (J i)))

theorem diagonal_nonneg (f : ι → ℝ) : 0 ≤ diagonal f := by
  unfold diagonal
  exact Finset.sum_nonneg (fun i _ => sq_nonneg (f i))

/-- Square expansion giving the reflected correlation, without analytic inputs. -/
theorem projection_difference (J : ι → ι) (f : ι → ℝ) :
    diagonal (evenProjection J f) - diagonal (oddProjection J f) = reflected J f f := by
  unfold diagonal reflected
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold evenProjection oddProjection
  ring

theorem diagonal_comp (J : ι ≃ ι) (f : ι → ℝ) :
    (∑ i, f (J i) ^ 2) = diagonal f := by
  unfold diagonal
  exact Equiv.sum_comp J (fun i => f i ^ 2)

/-- Exact chapter-50 energy relation in reflection coordinates. -/
theorem twice_odd_projection (J : ι ≃ ι) (f : ι → ℝ) :
    2 * diagonal (oddProjection J f) = diagonal f - reflected J f f := by
  have h : (∑ i, f (J i) ^ 2) = diagonal f := diagonal_comp J f
  calc
    2 * diagonal (oddProjection J f) =
        (∑ i, (f i ^ 2 + f (J i) ^ 2 - 2 * (f i * f (J i)))) / 2 := by
      unfold diagonal oddProjection
      rw [Finset.mul_sum, ← Finset.sum_div]
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = diagonal f - reflected J f f := by
      rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, h]
      unfold diagonal reflected
      ring

theorem reflected_sub_expand (J : ι → ι) (a b : ι → ℝ) :
    reflected J (fun i => a i - b i) (fun i => a i - b i) =
      reflected J a a - reflected J a b - reflected J b a + reflected J b b := by
  unfold reflected
  rw [← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem reflected_split (J : ι → ι) (f : ι → ℝ) :
    reflected J (fun i => 1 + f i) (fun i => 1 + f i) =
      (Fintype.card ι : ℝ) + (∑ i, f i) + (∑ i, f (J i)) + reflected J f f := by
  unfold reflected
  calc
    (∑ i, (1 + f i) * (1 + f (J i))) =
        ∑ i, (1 + f i + f (J i) + f i * f (J i)) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by simp [Finset.sum_add_distrib]

/-- A strict gap, not mere positive semidefiniteness, is necessary. -/
theorem positive_of_projection_gap (J : ι → ι) (f : ι → ℝ)
    (h : diagonal (oddProjection J f) < diagonal (evenProjection J f)) :
    0 < reflected J f f := by
  rw [← projection_difference]
  linarith

end
end Goldbach
