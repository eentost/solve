import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.GroupTheory.Perm.Cycle.Type
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

set_option warningAsError true

namespace OrderSix

abbrev I := Fin 21
abbrev F := ZMod 3

def flip : Equiv.Perm (I ⊕ I) := Equiv.sumComm I I

theorem flip_sign : Equiv.Perm.sign flip = -1 := by
  have hpow : flip ^ 2 = 1 := by
    ext x
    cases x <;> rfl
  have hEmpty : IsEmpty (Function.fixedPoints flip) := by
    refine ⟨?_⟩
    rintro ⟨x, hx⟩
    change flip x = x at hx
    cases x <;> cases hx
  let _ : IsEmpty (Function.fixedPoints flip) := hEmpty
  have hc : Fintype.card (Function.fixedPoints flip) = 0 := Fintype.card_of_isEmpty
  rw [Equiv.Perm.sign_of_pow_two_eq_one hpow, hc]
  norm_num
  decide


theorem neg_square_ne_one (x : F) : -(x * x) ≠ 1 := by
  fin_cases x <;> decide

theorem determinant_obstruction (B C : Matrix I I F) :
    (Matrix.fromBlocks 0 B B.transpose C).det ≠ 1 := by
  let A : Matrix (I ⊕ I) (I ⊕ I) F := Matrix.fromBlocks 0 B B.transpose C
  change A.det ≠ 1
  have hperm : A.submatrix id flip = Matrix.fromBlocks B 0 C B.transpose := by
    ext i j
    cases i <;> cases j <;> rfl
  have h := Matrix.det_permute' flip A
  rw [hperm, Matrix.det_fromBlocks_zero₁₂, Matrix.det_transpose, flip_sign] at h
  intro ha
  rw [ha] at h
  have h' : B.det * B.det = -1 := by simpa using h
  have impossible : -(B.det * B.det) = 1 := by rw [h', neg_neg]
  exact neg_square_ne_one B.det impossible

end OrderSix

#print axioms OrderSix.determinant_obstruction
#eval Lean.versionString
