# -*- coding: utf-8 -*-
"""《calculus》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['arcsin'] = ('Mathlib/Analysis/SpecialFunctions/Trigonometric/Inverse.lean',
                   '@ns=Real>arcsin',
                   '@decl')
S['arctan'] = ('Mathlib/Analysis/SpecialFunctions/Trigonometric/Arctan.lean',
                   '@ns=Real>arctan',
                   '@decl')
S['cont_diff'] = ('Mathlib/Analysis/Calculus/ContDiff/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContDiff(?![\\w.\\'])",
                   '@decl')
S['continuous'] = ('Mathlib/Tactic/FunProp.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Continuous(?![\\w.\\'])",
                   '@decl')
S['continuous_on'] = ('Mathlib/Topology/Defs/Filter.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContinuousOn(?![\\w.\\'])",
                   '@decl')
S['convex_on'] = ('Mathlib/Analysis/Convex/Function.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ConvexOn(?![\\w.\\'])",
                   '@decl')
S['cos'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>cos',
                   '@decl')
S['cosh'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>cosh',
                   '@decl')
S['cross'] = ('Mathlib/LinearAlgebra/CrossProduct.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+crossProduct(?![\\w.\\'])",
                   '@decl')
S['deriv'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+deriv(?![\\w.\\'])",
                   '@decl')
S['dist'] = ('Mathlib/Analysis/Normed/Group/AddTorsor.lean',
                   "^  dist_eq_norm' : ∀ x y : P, dist x y = ‖\\(x -ᵥ y : V\\)‖",
                   '@decl')
S['eventually'] = ('Mathlib/Order/Filter/Defs.lean',
                   '@ns=Filter>Eventually',
                   '@decl')
S['exp'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '@ns=Real>exp',
                   '@decl')
S['filter'] = ('Mathlib/Order/Filter/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Filter(?![\\w.\\'])",
                   '@decl')
S['ftc'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean',
                   '^theorem integral_deriv_eq_sub ',
                   '@decl')
S['ftc2'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean',
                   "^theorem integral_deriv_eq_sub' ",
                   '@decl')
S['has_deriv'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasDerivAt(?![\\w.\\'])",
                   '@decl')
S['has_fderiv'] = ('Mathlib/Analysis/Calculus/FDeriv/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasFDerivAt(?![\\w.\\'])",
                   '@decl')
S['has_sum'] = ('Mathlib/Topology/Algebra/InfiniteSum/Module.lean',
                   '^protected theorem ContinuousLinearMap\\.hasSum',
                   '@decl')
S['integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/L1.lean',
                   '^def integral \\(f : α →₁ₛ\\[μ\\] E\\)',
                   '@decl')
S['integral_const'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/Basic.lean',
                   '@ns=intervalIntegral>integral_const',
                   '@decl')
S['interval_integral'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+intervalIntegral(?![\\w.\\'])",
                   '@decl')
S['log'] = ('Mathlib/Analysis/SpecialFunctions/Log/Basic.lean',
                   '@ns=Real>log',
                   '@decl')
S['measure'] = ('Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean',
                   '@ns=MeasureTheory>Measure',
                   '@decl')
S['measure_integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral',
                   '@decl')
S['metric'] = ('Mathlib/Topology/MetricSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MetricSpace(?![\\w.\\'])",
                   '@decl')
S['monotone_on'] = ('Mathlib/Order/Monotone/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MonotoneOn(?![\\w.\\'])",
                   '@decl')
S['mul_vec'] = ('Mathlib/Data/Matrix/Mul.lean',
                   '@ns=Matrix>mulVec',
                   '@decl')
S['pi'] = ('Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean',
                   '@ns=Real>pi',
                   '@decl')
S['sin'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>sin',
                   '@decl')
S['sinh'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>sinh',
                   '@decl')
S['sqrt'] = ('Mathlib/Analysis/Real/Sqrt.lean',
                   '@ns=Real>sqrt',
                   '@decl')
S['strict_mono'] = ('Mathlib/Analysis/Convex/Slope.lean',
                   '^theorem ConvexOn\\.strictMonoOn',
                   '@decl')
S['summable'] = ('Mathlib/Topology/Algebra/InfiniteSum/Module.lean',
                   '^protected theorem ContinuousLinearMap\\.summable',
                   '@decl')
S['tan'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>tan',
                   '@decl')
S['tendsto'] = ('Mathlib/Order/Filter/AtTopBot/Basic.lean',
                   "^theorem tendsto_atTop'",
                   '@decl')
S['volume_icc'] = ('Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean',
                   '@ns=Real>volume_Icc',
                   '@decl')
