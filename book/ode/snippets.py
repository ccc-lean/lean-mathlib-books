# -*- coding: utf-8 -*-
"""《ode》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['comp_add'] = ('Mathlib/Analysis/ODE/Transform.lean',
                   '^lemma IsIntegralCurveOn\\.comp_add ',
                   '@decl')
S['continuous'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^structure Continuous ',
                   '@decl')
S['deriv'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   '^def deriv ',
                   '@decl')
S['deriv_sin'] = ('Mathlib/Analysis/SpecialFunctions/Trigonometric/Deriv.lean',
                   '^theorem deriv_sin \\(hc : DifferentiableAt ℝ f x\\)',
                   '@decl')
S['discrete_gronwall'] = ('Mathlib/Analysis/ODE/DiscreteGronwall.lean',
                   '^theorem discrete_gronwall_prod_general ',
                   '@decl')
S['euclidean_space'] = ('Mathlib/Analysis/InnerProductSpace/PiL2.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+EuclideanSpace(?![\\w.\\'])",
                   '@decl')
S['exist_unique'] = ('Mathlib/Analysis/ODE/ExistUnique.lean',
                   '^theorem exists_forall_mem_closedBall_eq_hasDerivWithinAt_continuousOn',
                   '@decl')
S['gronwall_bound'] = ('Mathlib/Analysis/ODE/Gronwall.lean',
                   '^noncomputable def gronwallBound ',
                   '@decl')
S['gronwall_exp'] = ('Mathlib/Analysis/ODE/Gronwall.lean',
                   '^theorem gronwallBound_ε0 ',
                   '@decl')
S['gronwall_norm'] = ('Mathlib/Analysis/ODE/Gronwall.lean',
                   '^theorem norm_le_gronwallBound_of_norm_deriv_right_le ',
                   '@decl')
S['has_deriv_at'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   '^def HasDerivAt ',
                   '@decl')
S['has_deriv_at_exp'] = ('Mathlib/Analysis/SpecialFunctions/Exponential.lean',
                   '^theorem hasDerivAt_exp ',
                   '@decl')
S['integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral',
                   '@decl')
S['integral_curve'] = ('Mathlib/Analysis/ODE/Basic.lean',
                   '^def IsIntegralCurve ',
                   '@decl')
S['integral_curve_at'] = ('Mathlib/Analysis/ODE/Basic.lean',
                   '^def IsIntegralCurveAt ',
                   '@decl')
S['integral_curve_on'] = ('Mathlib/Analysis/ODE/Basic.lean',
                   '^def IsIntegralCurveOn ',
                   '@decl')
S['matrix_det'] = ('Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean',
                   '^def det ',
                   '@decl')
S['matrix_exp'] = ('Mathlib/Analysis/Normed/Algebra/MatrixExponential.lean',
                   '^theorem exp_diagonal ',
                   '@decl')
S['matrix_mulvec'] = ('Mathlib/Data/Matrix/Mul.lean',
                   '^def mulVec ',
                   '@decl')
S['norm'] = ('Mathlib/Analysis/Normed/Group/Defs.lean',
                   '^class Norm ',
                   '@decl')
S['picard_lindelof'] = ('Mathlib/Analysis/ODE/PicardLindelof.lean',
                   '^structure IsPicardLindelof ',
                   '@decl')
S['solution_unique'] = ('Mathlib/Analysis/ODE/ExistUnique.lean',
                   '^theorem ODE_solution_unique_of_mem_Icc$',
                   '@decl')
