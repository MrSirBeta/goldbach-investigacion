import Goldbach.AnalyticStatements

/-! Chs. 50–52. Precisely named obligations for the latest route.
These are not theorems. The logical transfer is in Criteria.lean. -/

namespace Goldbach
open scoped BigOperators
noncomputable section

def MixedCorrelation (W V : Weight) (A : SpectrumFamily) : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∃ B : ℕ, ∀ n : PositiveModulus, B ≤ n.val → Target n.val →
    ‖oddInner n.val
      (fun χ => Z W ((A n).catalogue χ) (Real.log (n.val : ℝ)))
      (fun χ => Y V ((A n).catalogue (charSquare χ)) (Real.log (n.val : ℝ)))‖ ≤
       C * errorScale (-(1/4 : ℝ)) 2 n.val

def RescaledSecondMoment (V : Weight) (A : SpectrumFamily) : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∃ B : ℕ, ∀ n : PositiveModulus, B ≤ n.val → Target n.val →
    |oddEnergy n.val (fun χ => Y V ((A n).catalogue (charSquare χ)) (Real.log (n.val : ℝ))) -
      (JV V / 2 * Real.log (n.val : ℝ) + KV V)| ≤ C * errorScale (-(1/4 : ℝ)) 3 n.val

def OriginalSecondMomentTransfer (W : Weight) (A : SpectrumFamily) : Prop :=
  ∃ C : ℝ, 0 < C ∧ ∃ B : ℕ, ∀ n : PositiveModulus, B ≤ n.val → Target n.val →
    |normalizedGW W n.val - (I0 W*Real.log (n.val : ℝ) + I1 W -
      oddEnergy n.val (fun χ => Z W ((A n).catalogue χ) (Real.log (n.val : ℝ))))| ≤
      C * errorScale (-(1/2 : ℝ)) 3 n.val

/-- Algebraic matching at a fixed modulus. No probability or spectral interlacing. -/
theorem compare_two_energies (g z y main errZ errY : ℝ)
    (hz : |g - (main-z)| ≤ errZ) (hy : |y-main| ≤ errY) :
    |g-(y-z)| ≤ errZ+errY := by
  have hz' := abs_le.mp hz
  have hy' := abs_le.mp hy
  apply abs_le.mpr
  constructor <;> linarith [hz'.1,hz'.2,hy'.1,hy'.2]

/-- Under the two moment estimates and the exact matching of the weights,
(51.3) follows by combining the errors. The analytic premises are explicit. -/
theorem comparisonTransfer_of_moments (W : Weight) (A : SpectrumFamily)
    (matching : MatchedMoments W)
    (original : OriginalSecondMomentTransfer W A)
    (rescaled : RescaledSecondMoment (matchedWeight W) A) : ComparisonTransfer W A := by
  obtain ⟨Cz, hCz, Bz, hz⟩ := original
  obtain ⟨Cy, hCy, By, hy⟩ := rescaled
  have hJ : JV (matchedWeight W) / 2 = I0 W := by linarith [matching.1]
  have hK : KV (matchedWeight W) = I1 W := matching.2
  refine ⟨Cz+Cy, by linarith, ⟨max Bz By, ?_⟩⟩
  intro n hn ht
  have hpos : 0 < n := by have := ht.1; omega
  let m : PositiveModulus := ⟨n, hpos⟩
  have hz' := hz m (le_trans (le_max_left Bz By) hn) ht
  have hy' := hy m (le_trans (le_max_right Bz By) hn) ht
  rw [hJ, hK] at hy'
  have hc := compare_two_energies _ _ _ _ _ _ hz' hy'
  have hlog : 0 ≤ logScale n := by
    unfold logScale
    apply Real.log_nonneg
    have hn' : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast (show 1 ≤ n by omega)
    linarith
  have hs : errorScale (-(1/2 : ℝ)) 3 n ≤ errorScale (-(1/4 : ℝ)) 3 n := by
    unfold errorScale
    apply mul_le_mul_of_nonneg_right
    · exact Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast (show 1 ≤ n by omega)) (by norm_num)
    · exact pow_nonneg hlog _
  calc
    |normalizedGW W n - delta W A n| ≤
        Cz*errorScale (-(1/2 : ℝ)) 3 n + Cy*errorScale (-(1/4 : ℝ)) 3 n := by
      simpa [delta, hpos, deltaAt, m] using hc
    _ ≤ (Cz+Cy)*errorScale (-(1/4 : ℝ)) 3 n := by
      linarith [mul_le_mul_of_nonneg_left hs (le_of_lt hCz)]

/-- The exact diagonal in (51.4). The spectral expression S must include
 the principal-character contribution and the trivial-zero/Euler corrections. -/
def exactDiagonal (W : Weight) (N : ℕ) : ℝ :=
  diagonal (fun i : Fin (N+1) => oddPrimePowerPart W N i.val)

def O21Transfer (W : Weight) (energy : ℕ → ℝ) : Prop :=
  UniformEvenBound (fun n => GW W n - (exactDiagonal W n - energy n)) (errorScale (1/3) 2)

def O21Gap (W : Weight) (energy : ℕ → ℝ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ δ < 2/3 ∧ EventuallyEven (fun n =>
    (n : ℝ)^(1/3 + δ) ≤ exactDiagonal W n - energy n)

/-- Generic exact-diagonal certificate, including the projected version O22.
Use a prime-supported count after proving its own transfer identity. -/
theorem pair_from_exact_diagonal (W : Weight) (N : ℕ) (d E err : ℝ)
    (htransfer : |GW W N - (d-E)| ≤ err) (hgap : E+err < d) : Represents N := by
  have hl := (abs_le.mp htransfer).1
  apply represents_of_GW_pos (W := W)
  linarith

/-- Identity (51.3) can only become a theorem after its hypotheses are supplied.
Keeping the comparison and all analytic bridges as explicit dependencies. -/
structure ComparisonInputs (W : Weight) (A : SpectrumFamily) : Prop where
  grh : GRH
  mellinConverges : MellinSummability W (matchedWeight W) A
  matching : MatchedMoments W
  originalMoment : OriginalSecondMomentTransfer W A
  rescaledMoment : RescaledSecondMoment (matchedWeight W) A
  strictGap : O20 W A
  domination : PowerLogDominance

theorem conditional_comparison (W : Weight) (A : SpectrumFamily)
    (h : ComparisonInputs W A) : Eventual :=
  eventual_from_O20 W A
    (comparisonTransfer_of_moments W A h.matching h.originalMoment h.rescaledMoment)
    h.strictGap h.domination

end
end Goldbach
