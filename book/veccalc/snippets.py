# -*- coding: utf-8 -*-
"""《veccalc》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['curve_integrable'] = ('Mathlib/MeasureTheory/Integral/CurveIntegral/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CurveIntegrable(?![\\w.\\'])",
                   '@decl')
S['curve_integral_def'] = ('Mathlib/MeasureTheory/Integral/CurveIntegral/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+curveIntegral_def(?![\\w.\\'])",
                   '@decl')
S['divergence_1d'] = ('Mathlib/MeasureTheory/Integral/DivergenceTheorem.lean',
                   '@ns=MeasureTheory>integral_divergence_of_hasFDerivAt_off_countable',
                   '@decl')
S['divergence_2d'] = ('Mathlib/MeasureTheory/Integral/DivergenceTheorem.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+integral2_divergence_prod_of_hasFDerivAt(?![\\w.\\'])",
                   '@decl')
S['euclidean_space'] = ('Mathlib/Analysis/InnerProductSpace/PiL2.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+EuclideanSpace(?![\\w.\\'])",
                   '@decl')
S['euclidean_volume_ball'] = ('Mathlib/MeasureTheory/Measure/Lebesgue/VolumeOfBalls.lean',
                   '@ns=InnerProductSpace>volume_ball',
                   '@decl')
S['fderiv'] = ('Mathlib/Analysis/Calculus/FDeriv/Defs.lean',
                   '^@\\[no_expose\\] def fderiv ',
                   '@decl')
S['fubini_integral_prod'] = ('Mathlib/MeasureTheory/Integral/Prod.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+integral_prod(?![\\w.\\'])",
                   '@decl')
S['has_deriv_at'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasDerivAt(?![\\w.\\'])",
                   '@decl')
S['has_fderiv_at'] = ('Mathlib/Analysis/Calculus/FDeriv/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasFDerivAt(?![\\w.\\'])",
                   '@decl')
S['homotopy_curve_integral'] = ('Mathlib/MeasureTheory/Integral/CurveIntegral/Poincare.lean',
                   '^theorem curveIntegral_add_curveIntegral_eq_of_diffContOnCl',
                   '@decl')
S['integration_by_parts'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/IntegrationByParts.lean',
                   '@ns=intervalIntegral>integral_mul_deriv_eq_deriv_mul_of_hasDeriv_right',
                   '@decl')
S['interval_integral_symm'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/Basic.lean',
                   '@ns=intervalIntegral>integral_symm',
                   '@decl')
S['leibniz_rule'] = ('Mathlib/MeasureTheory/Integral/DivergenceTheorem.lean',
                   '^theorem integral_eq_of_hasDerivAt_off_countable_of_le',
                   '@decl')
S['matrix_det'] = ('Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean',
                   '@ns=Matrix>det',
                   '@decl')
S['matrix_mulvec'] = ('Mathlib/Data/Matrix/Mul.lean',
                   '@ns=Matrix>mulVec',
                   '@decl')
S['volume_ball'] = ('Mathlib/MeasureTheory/Measure/Lebesgue/VolumeOfBalls.lean',
                   '@ns=EuclideanSpace>volume_ball',
                   '@decl')
