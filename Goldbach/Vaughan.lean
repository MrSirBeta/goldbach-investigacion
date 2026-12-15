import Goldbach.LocalFactors

/-! Chs. 22–25, 37, 39: Vaughan identity in the actual Dirichlet-convolution
ring of arithmetic functions. Analytic type-I/type-II estimates are separate. -/

namespace Goldbach
open scoped BigOperators
noncomputable section

abbrev AF := ArithmeticFunction ℝ

def small (f : AF) (U : ℕ) : AF where
  toFun n := if n ≤ U then f n else 0
  map_zero' := by simp

def large (f : AF) (U : ℕ) : AF := f - small f U

abbrev mu : AF := (ArithmeticFunction.moebius : AF)
abbrev oneArithmetic : AF := (ArithmeticFunction.zeta : AF)
abbrev lambda : AF := ArithmeticFunction.vonMangoldt

theorem small_large (f : AF) (U : ℕ) : small f U + large f U = f := by
  unfold large
  abel

/-- Algebraic form valid in any commutative ring. -/
theorem vaughan_ring {A : Type*} [CommRing A] (s l m M u : A)
    (h : (m + M) * u = 1) :
    s + l = s + m * ((s + l) * u) - m * s * u + M * l * u := by
  calc
    s + l = s + l * ((m + M) * u) := by rw [h, mul_one]
    _ = _ := by ring

/-- Exact identity (24.1), with independent cutoffs U and V. -/
theorem vaughan_identity (U V : ℕ) :
    lambda = small lambda V + small mu U * ArithmeticFunction.log -
      small mu U * small lambda V * oneArithmetic +
      large mu U * large lambda V * oneArithmetic := by
  have hμ : (small mu U + large mu U) * oneArithmetic = 1 := by
    rw [small_large]
    exact ArithmeticFunction.coe_moebius_mul_coe_zeta
  have h := vaughan_ring (small lambda V) (large lambda V) (small mu U) (large mu U)
    oneArithmetic hμ
  simp only [small_large, ArithmeticFunction.vonMangoldt_mul_zeta] at h
  exact h

def beta (V k : ℕ) : ℝ := ∑ b ∈ k.divisors, if V < b then lambda b else 0

def typeII (f : ℕ → ℝ) (N U V : ℕ) : ℝ :=
  ∑ d ∈ Finset.range N, ∑ k ∈ Finset.range N,
    if U < d ∧ V < k ∧ d * k < N then mu d * beta V k * f (d * k) else 0

def smallDivisorTerm (f : ℕ → ℝ) (N U : ℕ) : ℝ :=
  ∑ d ∈ Finset.range (U+1), ∑ k ∈ Finset.range N,
    if 0 < d ∧ 0 < k ∧ d*k < N then mu d * Real.log (k : ℝ) * f (d*k) else 0

end
end Goldbach
