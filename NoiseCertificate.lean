import Mathlib

namespace StructuredSensing

theorem coefficientPolynomial_decreasing
    (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y) (hy : y ≤ 1/30) :
    1 - 30*y - 73*y^2 + 30*y^3 < 1 - 30*x - 73*x^2 + 30*x^3 := by
  have hsum : 0 ≤ x+y := by linarith
  have hprod : 0 ≤ x*y := mul_nonneg hx (by linarith)
  have hxx : x*x ≤ x/30 := by nlinarith [mul_nonneg hx (show 0 ≤ 1/30-x by linarith)]
  have hyy : y*y ≤ y/30 := by nlinarith [mul_nonneg (show 0 ≤ y by linarith) (show 0 ≤ 1/30-y by linarith)]
  have hxy' : x*y ≤ x/30 := by nlinarith [mul_nonneg hx (show 0 ≤ 1/30-y by linarith)]
  have hfactor : 0 < 30 + 73*(x+y) - 30*(x*x+x*y+y*y) := by linarith
  have hpos := mul_pos (show 0 < y-x by linarith) hfactor
  nlinarith only [hpos]

theorem lower_bracket_sign :
    0 < (1 : ℚ) - 30*(31/1000) - 73*(31/1000)^2 + 30*(31/1000)^3 := by
  norm_num

theorem upper_bracket_sign :
    (1 : ℚ) - 30*(4/125) - 73*(4/125)^2 + 30*(4/125)^3 < 0 := by
  norm_num

end StructuredSensing

#print axioms StructuredSensing.coefficientPolynomial_decreasing
