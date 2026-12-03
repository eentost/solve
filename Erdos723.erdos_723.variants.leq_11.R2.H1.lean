import OMAReductions.R_Erdos723_erdos_723_variants_leq_11_R2
import Mathlib

theorem OMA.solution : OMA.R_Erdos723_erdos_723_variants_leq_11_R2.H1 := by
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
