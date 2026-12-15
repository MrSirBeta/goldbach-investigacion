import Goldbach.Reflection

/-! Prime weights, square removal, and the bridge from a positive REAL sum
 to a pair of NATURAL prime numbers. Chs. 01, 05, 17, 41, 50–52. -/

namespace Goldbach

open scoped BigOperators
noncomputable section

abbrev Weight := ℝ → ℝ

def primeWeight (p : ℕ) : ℝ := if Nat.Prime p then Real.log (p : ℝ) else 0

def weightedPrime (W : Weight) (N p : ℕ) : ℝ :=
  if Nat.Coprime p N then primeWeight p * W ((p : ℝ) / (N : ℝ)) else 0

def mangoldtWeight (W : Weight) (N p : ℕ) : ℝ :=
  if Nat.Coprime p N then ArithmeticFunction.vonMangoldt p * W ((p : ℝ) / (N : ℝ)) else 0

def squarePart (W : Weight) (N p : ℕ) : ℝ := by
  classical
  exact if ∃ r : ℕ, p = r ^ 2 then mangoldtWeight W N p else 0

def oddPrimePowerPart (W : Weight) (N p : ℕ) : ℝ :=
  mangoldtWeight W N p - squarePart W N p

def G (N : ℕ) : ℝ :=
  reflected (reflection N) (fun i => primeWeight i.val) (fun i => primeWeight i.val)

def R (N : ℕ) : ℝ :=
  reflected (reflection N) (fun i => ArithmeticFunction.vonMangoldt i.val)
    (fun i => ArithmeticFunction.vonMangoldt i.val)

/-- Ch. 51's unit-restricted, ordered, doubly weighted prime count. -/
def GW (W : Weight) (N : ℕ) : ℝ :=
  reflected (reflection N) (fun i => weightedPrime W N i.val)
    (fun i => weightedPrime W N i.val)

theorem primeWeight_support {p : ℕ} (h : primeWeight p ≠ 0) : Nat.Prime p := by
  by_contra hp
  exact h (by simp [primeWeight, hp])

theorem weightedPrime_support {W : Weight} {N p : ℕ} (h : weightedPrime W N p ≠ 0) :
    Nat.Prime p := by
  by_contra hp
  exact h (by simp [weightedPrime, primeWeight, hp])

theorem weightedPrime_nonneg (W : Weight) (hW : ∀ x, 0 ≤ W x) (N p : ℕ) :
    0 ≤ weightedPrime W N p := by
  unfold weightedPrime primeWeight
  split_ifs with hc hp
  · have h1 : (1 : ℝ) ≤ (p : ℝ) := by exact_mod_cast (show 1 ≤ p by have := hp.two_le; omega)
    exact mul_nonneg (Real.log_nonneg h1) (hW _)
  all_goals simp

theorem positive_reflection_yields_pair (N : ℕ) (f : Fin (N + 1) → ℝ)
    (support : ∀ i, f i ≠ 0 → Nat.Prime i.val)
    (h : 0 < reflected (reflection N) f f) : Represents N := by
  by_contra hno
  have hz : reflected (reflection N) f f = 0 := by
    unfold reflected
    apply Finset.sum_eq_zero
    intro i _
    by_cases h1 : f i = 0
    · simp [h1]
    by_cases h2 : f (reflection N i) = 0
    · simp [h2]
    exfalso
    apply hno
    refine ⟨i.val, (reflection N i).val, support i h1, support (reflection N i) h2, ?_⟩
    simp only [reflection_val]
    have hi := i.isLt
    omega
  linarith

theorem represents_of_G_pos {N : ℕ} (h : 0 < G N) : Represents N := by
  exact positive_reflection_yields_pair N (fun i => primeWeight i.val)
    (fun _ hi => primeWeight_support hi) h

theorem represents_of_GW_pos {W : Weight} {N : ℕ} (h : 0 < GW W N) : Represents N := by
  exact positive_reflection_yields_pair N (fun i => weightedPrime W N i.val)
    (fun _ hi => weightedPrime_support hi) h

theorem GW_nonneg (W : Weight) (hW : ∀ x, 0 ≤ W x) (N : ℕ) : 0 ≤ GW W N := by
  exact reflected_nonneg _ _ (fun i => weightedPrime_nonneg W hW N i.val)

theorem primeWeight_nonneg (p : ℕ) : 0 ≤ primeWeight p := by
  unfold primeWeight
  split_ifs with hp
  · have h : (1 : ℝ) ≤ (p : ℝ) := by
      exact_mod_cast (show 1 ≤ p by have := hp.two_le; omega)
    exact Real.log_nonneg h
  · exact le_rfl

theorem primeWeight_pos_of_prime {p : ℕ} (hp : Nat.Prime p) : 0 < primeWeight p := by
  rw [primeWeight, if_pos hp]
  apply Real.log_pos
  exact_mod_cast (show 1 < p by have := hp.two_le; omega)

theorem G_pos_iff (N : ℕ) : 0 < G N ↔ Represents N := by
  constructor
  · exact represents_of_G_pos
  · rintro ⟨p, q, hp, hq, hpq⟩
    let i : Fin (N+1) := ⟨p, by omega⟩
    have hi : (reflection N i).val = q := by
      rw [reflection_val]
      change N - p = q
      omega
    have ht : 0 < primeWeight i.val * primeWeight (reflection N i).val := by
      rw [hi]
      exact mul_pos (primeWeight_pos_of_prime hp) (primeWeight_pos_of_prime hq)
    unfold G reflected
    exact lt_of_lt_of_le ht (Finset.single_le_sum
      (f := fun j : Fin (N+1) => primeWeight j.val * primeWeight (reflection N j).val)
      (fun j _ => mul_nonneg (primeWeight_nonneg _) (primeWeight_nonneg _)) (Finset.mem_univ i))

theorem G_le_R (N : ℕ) : G N ≤ R N := by
  have h : ∀ p : ℕ, primeWeight p ≤ ArithmeticFunction.vonMangoldt p := by
    intro p
    by_cases hp : Nat.Prime p
    · simp [primeWeight, hp, ArithmeticFunction.vonMangoldt_apply_prime hp]
    · simpa [primeWeight, hp] using (ArithmeticFunction.vonMangoldt_nonneg (n := p))
  unfold G R reflected
  apply Finset.sum_le_sum
  intro i _
  exact mul_le_mul (h i.val) (h (reflection N i).val) (primeWeight_nonneg _)
    ArithmeticFunction.vonMangoldt_nonneg

/-- Direct specialization of the square identity from Mathlib. -/
theorem mangoldt_square (m : ℕ) :
    ArithmeticFunction.vonMangoldt (m ^ 2) = ArithmeticFunction.vonMangoldt m := by
  exact ArithmeticFunction.vonMangoldt_apply_pow (by decide : (2 : ℕ) ≠ 0)

theorem squares_removed (W : Weight) (N m : ℕ) : oddPrimePowerPart W N (m ^ 2) = 0 := by
  classical
  have hs : ∃ r : ℕ, m ^ 2 = r ^ 2 := ⟨m, rfl⟩
  simp [oddPrimePowerPart, squarePart, hs]

theorem weighted_reflection_projection_gap (W : Weight) (N : ℕ)
    (h : diagonal (oddProjection (reflection N) (fun i => weightedPrime W N i.val)) <
      diagonal (evenProjection (reflection N) (fun i => weightedPrime W N i.val))) :
    Represents N := by
  apply represents_of_GW_pos (W := W)
  exact positive_of_projection_gap _ _ h

end
end Goldbach
