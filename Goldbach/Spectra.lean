import Goldbach.Fibres
import Goldbach.Vaughan

/-! Chs. 02, 09, 11–15, 29–35, 41–52: real/complex spectra and Mellin weights.
Zeros are tied to Mathlib zeta and L-functions, not free real numbers.
Enumerations require an explicit multiplicity audit and summability proofs;
this module does not prove that such catalogues exist or count multiplicity. -/

namespace Goldbach
open scoped BigOperators
open MeasureTheory
noncomputable section

abbrev RH : Prop := RiemannHypothesis

def GRH : Prop := ∀ (N : ℕ) [NeZero N] (χ : Character N) (s : ℂ),
  0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

/-- An enumeration of nontrivial zeros; completeness as a set is enforced.
Multiplicity and counting estimates remain separate analytic obligations. -/
structure ZeroCatalogue (L : ℂ → ℂ) where
  zero : ℕ → ℂ
  isZero : ∀ j, L (zero j) = 0
  inStrip : ∀ j, 0 < (zero j).re ∧ (zero j).re < 1
  complete : ∀ z : ℂ, L z = 0 → 0 < z.re → z.re < 1 → ∃ j, zero j = z

abbrev ZetaCatalogue := ZeroCatalogue riemannZeta

abbrev PositiveModulus := { n : ℕ // 0 < n }

instance (n : PositiveModulus) : NeZero n.val := ⟨Nat.ne_of_gt n.property⟩

structure DirichletSpectrum (N : ℕ) [NeZero N] where
  catalogue : (χ : Character N) → ZeroCatalogue (DirichletCharacter.LFunction χ)

abbrev SpectrumFamily := (n : PositiveModulus) → DirichletSpectrum n.val

theorem catalogue_on_line_of_GRH (h : GRH) (N : ℕ) [NeZero N]
    (χ : Character N) (c : ZeroCatalogue (DirichletCharacter.LFunction χ)) (j : ℕ) :
    (c.zero j).re = 1 / 2 :=
  h N χ (c.zero j) (c.inStrip j).1 (c.inStrip j).2 (c.isZero j)

/-- The half-frequency is obtained by scaling the complex variable. -/
theorem half_frequency (z : ℂ) (h : z.re = 1 / 2) : (z / 2).re = 1 / 4 := by
  norm_num [Complex.div_re, Complex.normSq, h]

theorem pair_frequency (z w : ℂ) (hz : z.re = 1 / 2) (hw : w.re = 1 / 2) :
    (z + w).re = 1 := by
  simp only [Complex.add_re, hz, hw]
  norm_num

def mellinW (W : Weight) (s : ℂ) : ℂ :=
  ∫ x in Set.Ioi (0 : ℝ), (W x : ℂ) * Complex.exp ((s - 1) * (Real.log x : ℂ))

def phase (γ u : ℝ) : ℂ := Complex.exp (Complex.I * ((γ * u : ℝ) : ℂ))

def zTerm {L : ℂ → ℂ} (W : Weight) (c : ZeroCatalogue L) (u : ℝ) (j : ℕ) : ℂ :=
  mellinW W (c.zero j) * phase (c.zero j).im u

def yTerm {L : ℂ → ℂ} (V : Weight) (c : ZeroCatalogue L) (u : ℝ) (j : ℕ) : ℂ :=
  (1 / 2 : ℂ) * mellinW V (c.zero j / 2) * phase ((c.zero j).im / 2) u

def Z {L : ℂ → ℂ} (W : Weight) (c : ZeroCatalogue L) (u : ℝ) : ℂ :=
  ∑' j : ℕ, zTerm W c u j

def Y {L : ℂ → ℂ} (V : Weight) (c : ZeroCatalogue L) (u : ℝ) : ℂ :=
  ∑' j : ℕ, yTerm V c u j

def ZFinite {L : ℂ → ℂ} (W : Weight) (c : ZeroCatalogue L) (u : ℝ) (s : Finset ℕ) : ℂ :=
  ∑ j ∈ s, zTerm W c u j

def YFinite {L : ℂ → ℂ} (V : Weight) (c : ZeroCatalogue L) (u : ℝ) (s : Finset ℕ) : ℂ :=
  ∑ j ∈ s, yTerm V c u j

/-- Summability is required explicitly: Lean's tsum is totalized. -/
def MellinSummability (W V : Weight) (A : SpectrumFamily) : Prop :=
  ∀ (n : PositiveModulus) (χ : Character n.val) (u : ℝ),
    Summable (zTerm W ((A n).catalogue χ) u) ∧
    Summable (yTerm V ((A n).catalogue (charSquare χ)) u)

def matchedWeight (W : Weight) (x : ℝ) : ℝ := 2 * x ^ (1 / 4 : ℝ) * W x

def I0 (W : Weight) : ℝ := ∫ x in (0 : ℝ)..1, W x ^ 2

def I1 (W : Weight) : ℝ := ∫ x in (0 : ℝ)..1, W x ^ 2 * Real.log x

def JV (V : Weight) : ℝ := ∫ x in Set.Ioi (0 : ℝ), V (x ^ 2) ^ 2

def KV (V : Weight) : ℝ := ∫ x in Set.Ioi (0 : ℝ), V (x ^ 2) ^ 2 * Real.log x

/-- The integral change-of-variables identities (51.2) to formalize. -/
def MatchedMoments (W : Weight) : Prop :=
  (1 / 2 : ℝ) * JV (matchedWeight W) = I0 W ∧ KV (matchedWeight W) = I1 W

/-- The exact difference of the two actual L-function energies (51.3). -/
def deltaAt (W : Weight) (n : PositiveModulus) (A : SpectrumFamily) : ℝ :=
  oddEnergy n.val (fun χ => Y (matchedWeight W) ((A n).catalogue (charSquare χ))
    (Real.log (n.val : ℝ))) -
  oddEnergy n.val (fun χ => Z W ((A n).catalogue χ) (Real.log (n.val : ℝ)))

def delta (W : Weight) (A : SpectrumFamily) (N : ℕ) : ℝ :=
  if h : 0 < N then deltaAt W ⟨N, h⟩ A else 0

/-- Ch. 44, smoothed single spectrum with Gamma damping. -/
def gammaWave (c : ZetaCatalogue) (u : ℝ) : ℂ :=
  ∑' j : ℕ, Complex.Gamma (c.zero j) * phase (c.zero j).im u

def realLaplaceSquare (x : ℝ) : ℝ := 1 / 2 + (Real.sqrt Real.pi / 2 + x) ^ 2

theorem realLaplaceSquare_ge_half (x : ℝ) : (1 / 2 : ℝ) ≤ realLaplaceSquare x := by
  unfold realLaplaceSquare
  linarith [sq_nonneg (Real.sqrt Real.pi / 2 + x)]

/-- Positivity is for the smoothed expression only. -/
theorem realLaplaceSquare_pos (x : ℝ) : 0 < realLaplaceSquare x := by
  linarith [realLaplaceSquare_ge_half x]

/-- Ch. 47: denominator producing possible (not necessarily actual) poles. -/
def twistedDenominator {N : ℕ} [NeZero N] (χ : Character N) (s : ℂ) : ℂ :=
  DirichletCharacter.LFunction (charSquare χ) (2 * s)

def twistedQuotient {N : ℕ} [NeZero N] (χ : Character N) (s : ℂ) : ℂ :=
  DirichletCharacter.LFunction χ (s - 1) * DirichletCharacter.LFunction χ s /
    twistedDenominator χ s

end
end Goldbach
