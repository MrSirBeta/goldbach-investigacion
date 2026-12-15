import Goldbach.Criteria

/-! The analytic interfaces from the research notebook. These definitions
are precise propositions to prove. Defining one does not prove it.
The chapter inventory records which other claims are not yet translated. -/

namespace Goldbach
open scoped BigOperators
open MeasureTheory
noncomputable section

def UniformBound (f scale : ℕ → ℝ) : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∃ B : ℕ, ∀ n, B ≤ n → |f n| ≤ C * scale n

def sumUpTo (f : ℕ → ℝ) (X : ℕ) : ℝ := ∑ n ∈ Finset.range (X+1), f n

def psi (X : ℕ) : ℝ := sumUpTo (fun n => lambda n) X

def theta (X : ℕ) : ℝ := sumUpTo primeWeight X

def RHChebyshevBound : Prop := UniformBound (fun n => psi n - (n : ℝ)) (errorScale (1/2) 2)

def PrimePowerRemoval : Prop := UniformEvenBound (fun n => R n - G n) (errorScale (1/2) 2)

def GoldbachEnvelope : Prop := ∃ b : ℕ,
  UniformEvenBound (fun n => G n / singular n - (n : ℝ)) (errorScale (1/2) b)

def SummatoryRHEquivalenceSide : Prop := ∀ ε : ℝ, 0 < ε →
  UniformBound (fun X => sumUpTo (fun n => R n - (n : ℝ) * singular n) X)
    (fun X => (X : ℝ) ^ (3/2 + ε : ℝ))

def cpower (x : ℝ) (s : ℂ) : ℂ := Complex.exp (s * (Real.log x : ℂ))

def LZTerm (c : ZetaCatalogue) (X : ℕ) (j : ℕ) : ℂ :=
  cpower (X : ℝ) (c.zero j + 1) / (c.zero j * (c.zero j + 1))

def LZMain (c : ZetaCatalogue) (X : ℕ) : ℝ :=
  (X : ℝ)^2 / 2 - 2 * (∑' j : ℕ, LZTerm c X j).re

/-- The Languasco–Zaccagnini summatory theorem, specified rather than re-proved. -/
def LZSummatory (c : ZetaCatalogue) : Prop :=
  (∀ X : ℕ, 1 ≤ X → Summable (LZTerm c X)) ∧
  UniformBound (fun X => sumUpTo R X - LZMain c X) (errorScale 1 3)

def LZPrimeOnly (c : ZetaCatalogue) : Prop :=
  (∀ X : ℕ, 1 ≤ X → Summable (LZTerm c X)) ∧
  UniformBound (fun X => sumUpTo G X - (LZMain c X - (4/3 : ℝ)*(X : ℝ)^(3/2 : ℝ)))
    (errorScale (4/3) 2)

def cesaroWeight (k : ℝ) (X n : ℕ) : ℝ := (1 - (n : ℝ)/(X : ℝ)) ^ k / Real.Gamma (k+1)

def cesaroGoldbach (k : ℝ) (X : ℕ) : ℝ := sumUpTo (fun n => R n * cesaroWeight k X n) X

def cesaroOne (c : ZetaCatalogue) (k : ℝ) (X : ℕ) (j : ℕ) : ℂ :=
  Complex.Gamma (c.zero j) * cpower (X : ℝ) (c.zero j + 1) /
    Complex.Gamma (c.zero j + (k : ℂ) + 2)

def cesaroTwo (c : ZetaCatalogue) (k : ℝ) (X : ℕ) (ij : ℕ × ℕ) : ℂ :=
  Complex.Gamma (c.zero ij.1) * Complex.Gamma (c.zero ij.2) *
    cpower (X : ℝ) (c.zero ij.1 + c.zero ij.2) /
      Complex.Gamma (c.zero ij.1 + c.zero ij.2 + (k : ℂ) + 1)

def LZCesaro (c : ZetaCatalogue) : Prop := ∀ k : ℝ, 1 < k →
  (∀ X : ℕ, 1 ≤ X → Summable (cesaroOne c k X) ∧ Summable (cesaroTwo c k X)) ∧
  UniformBound (fun X => cesaroGoldbach k X -
    ((X : ℝ)^2 / Real.Gamma (k+3) - 2*(∑' j : ℕ, cesaroOne c k X j).re +
      (∑' ij : ℕ × ℕ, cesaroTwo c k X ij).re)) (fun X => Real.sqrt X)

/-- Ch. 02: difference kernel with an explicitly supplied finite zero cutoff. -/
def zeroIntervalKernel (m h γ : ℝ) : ℂ :=
  (cpower (m+h) (1/2 + Complex.I * (γ : ℂ)) -
   cpower (m-h) (1/2 + Complex.I * (γ : ℂ))) / (1/2 + Complex.I * (γ : ℂ))

def pairKernel (N : ℕ) (h γ η : ℝ) : ℂ :=
  ∑ m ∈ Finset.range (N+1), if 2 ≤ m ∧ m+2 ≤ N then
    zeroIntervalKernel (m : ℝ) h γ * zeroIntervalKernel ((N-m : ℕ) : ℝ) h η else 0

/-- The diagonal finite spectral action; no infinite self-adjointness asserted. -/
def diagonalAction {ι : Type*} (γ : ι → ℝ) (v : ι → ℂ) (i : ι) : ℂ := (γ i : ℂ) * v i

def gammaPlus (γ η : ℝ) := γ + η

def gammaMinus (γ η : ℝ) := γ - η

theorem phase_coordinates (γ η x y : ℝ) :
    (gammaPlus γ η * (x+y) + gammaMinus γ η * (x-y))/2 = γ*x + η*y := by
  unfold gammaPlus gammaMinus
  ring

/-- Montgomery form factor with the actual selected zero indices. -/
def montgomeryF (c : ZetaCatalogue) (s : Finset ℕ) (x : ℝ) : ℂ :=
  ∑ j ∈ s, ∑ k ∈ s,
    phase ((c.zero j).im - (c.zero k).im) (Real.log x) *
      (4 : ℂ) / ((4 : ℂ) + (((c.zero j).im - (c.zero k).im : ℝ) : ℂ)^2)

def IsPositiveCut (c : ZetaCatalogue) (cut : ℕ → Finset ℕ) : Prop :=
  ∀ T j, j ∈ cut T ↔ 0 < (c.zero j).im ∧ (c.zero j).im ≤ (T : ℝ)

/-- Strong pair-correlation formulation in polynomial ranges. Open assumption. -/
def StrongMontgomery (c : ZetaCatalogue) (cut : ℕ → Finset ℕ) : Prop :=
  IsPositiveCut c cut ∧ ∀ δ A ε : ℝ, 0 < δ → 1 + δ < A → 0 < ε →
    ∃ B : ℕ, ∀ T : ℕ, max B 2 ≤ T → ∀ x : ℝ,
      (T : ℝ) ^ (1+δ) ≤ x → x ≤ (T : ℝ)^A →
      ‖montgomeryF c (cut T) x / (((T : ℝ)*Real.log T/(2*Real.pi) : ℝ) : ℂ) - 1‖ ≤ ε

def primeExponential (X : ℕ) (α : ℝ) : ℂ :=
  ∑ n ∈ Finset.range (X+1), (primeWeight n : ℂ) * e ((n : ℝ)*α)

def charExponential (N q : ℕ) (χ : Character q) (α : ℝ) : ℂ :=
  ∑ n ∈ Finset.range (N+1), (lambda n : ℂ) * χ (n : ZMod q) * e ((n : ℝ)*α)

def minorError (X N : ℕ) (minor : Set ℝ) : ℂ :=
  ∫ α in minor, primeExponential X α ^ 2 * e (-(N : ℝ)*α)

def negativePart (x : ℝ) : ℝ := max (-x) 0

def fourthMomentBound (residual : ℕ → ℕ → ℝ) : Prop := ∃ η C : ℝ,
  0 < η ∧ 0 < C ∧ ∃ B : ℕ, ∀ X : ℕ, B ≤ X →
    (∑ n ∈ (Finset.Icc (X/2) X).filter (fun n => n%2=0), negativePart (residual X n)^4) ≤
      C*(X : ℝ)^(4-η)

/-- Ch. 44: parity-centred residual. Endpoints in G/R vanish, and we omit 0. -/
def oddPrime (n : ℕ) : ℝ := if n % 2 = 1 then primeWeight n else 0

def oddBase (n : ℕ) : ℝ := if n % 2 = 1 then 2 else 0

def oddResidual (n : ℕ) : ℝ := oddPrime n - oddBase n

def Ko (N : ℕ) : ℝ := reflected (reflection N) (fun i => oddResidual i.val)
    (fun i => oddResidual i.val) - (N : ℝ)*(singular N-2)

def KoSummatory : Prop := UniformBound (fun X =>
  sumUpTo (fun n => if n%2=0 then Ko n else 0) X) (errorScale 1 3)

def KoLaplace (t : ℝ) : ℝ := ∑' n : ℕ, if n%2=0 then Ko n * Real.exp (-(n : ℝ)*t) else 0

def singularTwist (q a : ℕ) (t : ℝ) : ℂ :=
  ∑' n : ℕ, (((n : ℝ)*singular n*Real.exp (-(n : ℝ)*t) : ℝ) : ℂ) *
    e ((a : ℝ)*(n : ℝ)/(q : ℝ))

def RationalLaplace (q a : ℕ) : Prop := 1 ≤ q ∧ Nat.Coprime a q ∧ ∀ ε : ℝ, 0 < ε → ∃ C t0 : ℝ,
  0 < C ∧ 0 < t0 ∧ ∀ t : ℝ, 0 < t → t ≤ t0 →
    ‖singularTwist q a t - (((mu q / (Nat.totient q : ℝ))^2 / t^2 - 1/(2*t) : ℝ) : ℂ)‖ ≤
      C * t ^ (-(1/4 : ℝ)-ε)

/-- Radial Laplace result from ch. 44 (requires summability and a proved bound). -/
def LaplaceSquareExpansion (c : ZetaCatalogue) : Prop := ∃ C t0 : ℝ,
  0 < C ∧ 0 < t0 ∧ t0 ≤ 1 ∧ ∀ t : ℝ, 0 < t → t ≤ t0 →
    Summable (fun j : ℕ => Complex.Gamma (c.zero j) * phase (c.zero j).im (Real.log (1/t))) ∧
    Summable (fun n : ℕ => if n%2=0 then Ko n * Real.exp (-(n : ℝ)*t) else 0) ∧
    |t*KoLaplace t - realLaplaceSquare ((gammaWave c (Real.log (1/t))).re)| ≤
      C*t^(1/6 : ℝ)*(Real.log (2/t))^2

def radialError (X : ℕ) (α : ℝ) : ℂ :=
  (∑' n : ℕ, ((primeWeight n * Real.exp (-(n : ℝ)/(X : ℝ)) : ℝ) : ℂ) * e ((n : ℝ)*α))^2 -
  (∑' n : ℕ, (((n : ℝ)*singular n*Real.exp (-(n : ℝ)/(X : ℝ)) : ℝ) : ℂ) * e ((n : ℝ)*α))

/-- Union of rational arcs on the circle, expressed inside [0,1]. -/
def rationalArcs (Q : ℕ) (h : ℝ) : Set ℝ :=
  {α | 0 ≤ α ∧ α ≤ 1 ∧ ∃ a q : ℕ, 1 ≤ q ∧ q ≤ Q ∧ a < q ∧ Nat.Coprime a q ∧
    ∃ k : ℤ, |α - (a : ℝ)/(q : ℝ) - (k : ℝ)| ≤ h}

def RationalArcBound : Prop := ∃ C : ℝ, 0 < C ∧ ∀ X Q : ℕ, 2 ≤ X → 1 ≤ Q →
  ∀ H : ℝ, 1 ≤ H → 32*H*(Q : ℝ)^2 ≤ (X : ℝ) →
    (∫ α in rationalArcs Q (H/(X : ℝ)), ‖radialError X α‖) ≤
      C * ((Q : ℝ)*Real.sqrt ((X : ℝ)*H)*logScale X + H*(Q : ℝ)^2*logScale X^3)

/-- Ch. 37: the auxiliary exponent as a function of two cutoffs. -/
def vaughanExponent (a b : ℝ) : ℝ := max (1-a/2) (1/2+a+b)

theorem asymmetric_exponent_exact (b : ℝ) :
    vaughanExponent ((1-2*b)/3) b = 5/6+b/3 := by
  unfold vaughanExponent
  have h1 : 1 - ((1-2*b)/3)/2 = 5/6+b/3 := by ring
  have h2 : 1/2 + (1-2*b)/3 + b = 5/6+b/3 := by ring
  rw [h1, h2, max_self]

theorem asymmetric_exponent_optimal (a b : ℝ) : 5/6+b/3 ≤ vaughanExponent a b := by
  unfold vaughanExponent
  by_cases h : a ≤ (1-2*b)/3
  · exact le_trans (by linarith) (le_max_left _ _)
  · exact le_trans (by linarith [lt_of_not_ge h]) (le_max_right _ _)

end
end Goldbach
