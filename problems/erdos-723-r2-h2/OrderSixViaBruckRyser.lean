import Mathlib.Combinatorics.Configuration
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

set_option warningAsError true

open Configuration

namespace OrderSix

theorem six_not_sum_two_squares (a b : ℕ) : 6 ≠ a ^ 2 + b ^ 2 := by
  intro h
  have ha : a ≤ 2 := by
    by_contra! hn
    have hm : 3 ≤ a := hn
    have hs := Nat.pow_le_pow_left hm 2
    omega
  have hb : b ≤ 2 := by
    by_contra! hn
    have hm : 3 ≤ b := hn
    have hs := Nat.pow_le_pow_left hm 2
    omega
  interval_cases a <;> interval_cases b <;> norm_num at h

def BruckRyserAtSix : Prop :=
  ∀ {P L : Type} [Membership P L] [Fintype P] [Fintype L],
    ∀ pp : ProjectivePlane P L, pp.order = 6 → ∃ a b : ℕ, 6 = a ^ 2 + b ^ 2

-- This assumption is explicit: this theorem is not an unconditional formal H2.
theorem h2_of_bruckRyserAtSix (br : BruckRyserAtSix) :
    ∀ {P L : Type} [Membership P L] [Fintype P] [Fintype L],
      ∀ pp : ProjectivePlane P L, pp.order = 6 → False := by
  intro P L _ _ _ pp hp
  obtain ⟨a, b, hab⟩ := br pp hp
  exact six_not_sum_two_squares a b hab

end OrderSix

#print axioms OrderSix.six_not_sum_two_squares
#print axioms OrderSix.h2_of_bruckRyserAtSix
#eval Lean.versionString
