import Mathlib

/-! Ch. 01: the strong Goldbach proposition, ordered pairs and a finite checker.
The target is about ordinary natural-number primes, not prime powers. -/

namespace Goldbach

open scoped BigOperators

def Target (N : ℕ) : Prop := 4 ≤ N ∧ N % 2 = 0

def Represents (N : ℕ) : Prop :=
  ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = N

def Strong : Prop := ∀ N : ℕ, Target N → Represents N

def EventuallyEven (P : ℕ → Prop) : Prop :=
  ∃ B : ℕ, ∀ N : ℕ, B ≤ N → Target N → P N

def Eventual : Prop := EventuallyEven Represents

def pairIndices (N : ℕ) : Finset ℕ :=
  (Finset.range (N + 1)).filter (fun p => Nat.Prime p ∧ Nat.Prime (N - p))

def pairCount (N : ℕ) : ℕ := (pairIndices N).card

theorem pairCount_pos_iff (N : ℕ) : 0 < pairCount N ↔ Represents N := by
  constructor
  · intro h
    have h' : 0 < (pairIndices N).card := h
    obtain ⟨p, hp⟩ := Finset.card_pos.mp h'
    have hp' : p < N + 1 ∧ Nat.Prime p ∧ Nat.Prime (N - p) := by
      simpa [pairIndices] using hp
    exact ⟨p, N - p, hp'.2.1, hp'.2.2, by omega⟩
  · rintro ⟨p, q, hp, hq, heq⟩
    have hsub : N - p = q := by omega
    have hp' : p ∈ pairIndices N := by
      simp only [pairIndices, Finset.mem_filter, Finset.mem_range]
      exact ⟨by omega, hp, by rw [hsub]; exact hq⟩
    exact Finset.card_pos.mpr ⟨p, hp'⟩

/-- Finite list of counterexamples below B. This is executable. -/
def missing (B : ℕ) : Finset ℕ :=
  (Finset.range B).filter (fun n => 4 ≤ n ∧ n % 2 = 0 ∧ pairCount n = 0)

theorem represents_of_missing_empty {B N : ℕ} (h : missing B = ∅)
    (hN : N < B) (ht : Target N) : Represents N := by
  apply (pairCount_pos_iff N).mp
  by_contra hpos
  have hz : pairCount N = 0 := by omega
  have hm : N ∈ missing B := by
    simp only [missing, Finset.mem_filter, Finset.mem_range]
    exact ⟨hN, ht.1, ht.2, hz⟩
  rw [h] at hm
  simpa using hm

/-- An eventual proof requires a finite certificate for the very same threshold. -/
theorem strong_of_threshold {B : ℕ} (finite : missing B = ∅)
    (large : ∀ N, B ≤ N → Target N → Represents N) : Strong := by
  intro N ht
  rcases lt_or_ge N B with h | h
  · exact represents_of_missing_empty finite h ht
  · exact large N h ht

theorem eventuallyEven_mono {P Q : ℕ → Prop} (h : EventuallyEven P)
    (imp : ∀ n, Target n → P n → Q n) : EventuallyEven Q := by
  obtain ⟨B, hB⟩ := h
  exact ⟨B, fun n hn ht => imp n ht (hB n hn ht)⟩

theorem eventuallyEven_and {P Q : ℕ → Prop} (hP : EventuallyEven P)
    (hQ : EventuallyEven Q) : EventuallyEven (fun n => P n ∧ Q n) := by
  obtain ⟨B, hB⟩ := hP
  obtain ⟨C, hC⟩ := hQ
  refine ⟨max B C, ?_⟩
  intro n hn ht
  exact ⟨hB n (le_trans (le_max_left B C) hn) ht,
    hC n (le_trans (le_max_right B C) hn) ht⟩

end Goldbach
