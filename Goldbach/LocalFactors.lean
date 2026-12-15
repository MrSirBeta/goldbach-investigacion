import Goldbach.Weights

/-! Chs. 01, 05, 22, 25–28, 42, 47: the singular series and Ramanujan modes.
Finite local algebra is separated from convergence and analytic estimates. -/

namespace Goldbach
open scoped BigOperators
noncomputable section

def localCorrection (N p : ℕ) : ℝ :=
  if Nat.Prime p ∧ 2 < p ∧ p ∣ N then ((p : ℝ) - 1) / ((p : ℝ) - 2) else 1

def twinConstant : ℝ := ∏' p : ℕ,
  if Nat.Prime p ∧ 2 < p then 1 - 1 / ((p : ℝ) - 1) ^ 2 else 1

def singular (N : ℕ) : ℝ :=
  if N % 2 = 0 then 2 * twinConstant *
    (∏ p ∈ Finset.range (N + 1), localCorrection N p) else 0

theorem localCorrection_ge_one (N p : ℕ) : 1 ≤ localCorrection N p := by
  unfold localCorrection
  split_ifs with hp
  · have hp' : (2 : ℝ) < (p : ℝ) := by exact_mod_cast hp.2.1
    have hden : 0 < (p : ℝ) - 2 := by linarith
    apply (le_div_iff₀ hden).2
    linarith
  · exact le_rfl

private theorem prod_ge_one {α : Type*} (s : Finset α) (f : α → ℝ)
    (hf : ∀ a, 1 ≤ f a) : 1 ≤ ∏ a ∈ s, f a := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.prod_insert ha]
    calc
      (1 : ℝ) = 1 * 1 := by ring
      _ ≤ f a * (∏ x ∈ s, f x) := mul_le_mul (hf a) ih (by norm_num) (by linarith [hf a])

/-- The infinite Euler product's strict positivity is a separate obligation. -/
theorem singular_ge_twice_twin {N : ℕ} (he : N % 2 = 0) (hc : 0 ≤ twinConstant) :
    2 * twinConstant ≤ singular N := by
  have hp := prod_ge_one (Finset.range (N + 1)) (localCorrection N) (localCorrection_ge_one N)
  rw [singular, if_pos he]
  calc
    2 * twinConstant = (2 * twinConstant) * 1 := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hp (by linarith)

def admissibleResidues (q N : ℕ) : Finset ℕ :=
  (Finset.range q).filter (fun r => Nat.Coprime r q ∧ Nat.Coprime ((N + q - r) % q) q)

def e (x : ℝ) : ℂ := Complex.exp (2 * (Real.pi : ℂ) * Complex.I * (x : ℂ))

def ramanujan (q : ℕ) (m : ℤ) : ℂ :=
  ∑ a ∈ Finset.range q, if Nat.Coprime a q then e ((a : ℝ) * (m : ℝ) / (q : ℝ)) else 0

def ramanujanTerm (r N k l : ℕ) : ℂ :=
  if Nat.Coprime r (N * k * l) then
    ((ArithmeticFunction.moebius r : ℤ) : ℂ)^2 * ramanujan r ((k : ℤ) - (l : ℤ)) /
      (Nat.totient r : ℂ)^2
  else 0

def ramanujanCross (N k l : ℕ) : ℂ := ∑' r : ℕ, ramanujanTerm (r + 1) N k l

def ramanujanCrossFinite (R N k l : ℕ) : ℂ :=
  ∑ r ∈ Finset.range R, ramanujanTerm (r + 1) N k l

/-- Actual convergence/truncation assertion from ch. 26, not asserted as a theorem. -/
def RamanujanTail : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧
    ∀ N k l R : ℕ, 2 ≤ N → 1 ≤ k → k ≤ N → 1 ≤ l → l ≤ N → k ≠ l → 1 ≤ R →
      Summable (fun r : ℕ => ramanujanTerm (r + 1) N k l) ∧
      ‖ramanujanCross N k l - ramanujanCrossFinite R N k l‖ ≤
        C * (R : ℝ) ^ (-(1 / 2 : ℝ)) * (N : ℝ) ^ ε

end
end Goldbach
