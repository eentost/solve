import Mathlib.Algebra.IsPrimePow
import Mathlib.Combinatorics.Configuration
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum.Prime

set_option warningAsError true
open Configuration

namespace OrderAtMostEleven

def H1 : Prop :=
  ∀ n : ℕ, 1 < n → n ≤ 11 → IsPrimePow n ∨ n = 6 ∨ n = 10

def NoPlaneOfOrder (n : ℕ) : Prop :=
  ∀ {P L : Type} [Membership P L] [Fintype P] [Fintype L],
    ∀ pp : ProjectivePlane P L, pp.order = n → False

theorem checkedH1 : H1 := by
  change ∀ n : ℕ, 1 < n → n ≤ 11 → IsPrimePow n ∨ n = 6 ∨ n = 10
  intro n hlo hhi
  interval_cases n
  · left
    exact (isPrimePow_nat_iff 2).mpr ⟨2, 1, by norm_num, by norm_num, rfl⟩
  · left
    exact (isPrimePow_nat_iff 3).mpr ⟨3, 1, by norm_num, by norm_num, rfl⟩
  · left
    exact (isPrimePow_nat_iff 4).mpr ⟨2, 2, by norm_num, by norm_num, rfl⟩
  · left
    exact (isPrimePow_nat_iff 5).mpr ⟨5, 1, by norm_num, by norm_num, rfl⟩
  · exact Or.inr (Or.inl rfl)
  · left
    exact (isPrimePow_nat_iff 7).mpr ⟨7, 1, by norm_num, by norm_num, rfl⟩
  · left
    exact (isPrimePow_nat_iff 8).mpr ⟨2, 3, by norm_num, by norm_num, rfl⟩
  · left
    exact (isPrimePow_nat_iff 9).mpr ⟨3, 2, by norm_num, by norm_num, rfl⟩
  · exact Or.inr (Or.inr rfl)
  · left
    exact (isPrimePow_nat_iff 11).mpr ⟨11, 1, by norm_num, by norm_num, rfl⟩

-- H2 and H3 are explicit assumptions. This theorem does not introduce axioms
-- claiming either of those two results is proven inside this Lean file.
theorem order_prime_power_of_leq11 (h2 : NoPlaneOfOrder 6) (h3 : NoPlaneOfOrder 10) :
    ∀ {P L : Type} [Membership P L] [Fintype P] [Fintype L],
      ∀ pp : ProjectivePlane P L, pp.order ≤ 11 → IsPrimePow pp.order := by
  intro P L _ _ _ pp upper
  let _ : ProjectivePlane P L := pp
  rcases checkedH1 pp.order (ProjectivePlane.one_lt_order P L) upper with h | h | h
  · exact h
  · exact (h2 pp h).elim
  · exact (h3 pp h).elim

end OrderAtMostEleven

#print axioms OrderAtMostEleven.checkedH1
#print axioms OrderAtMostEleven.order_prime_power_of_leq11
#eval Lean.versionString
