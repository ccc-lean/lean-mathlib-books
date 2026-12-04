# -*- coding: utf-8 -*-
"""《analysis》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['abs'] = ('Mathlib/Algebra/Order/AbsoluteValue/Basic.lean',
                   '^protected def abs',
                   '@decl')
S['archimedean'] = ('Mathlib/Algebra/Order/Archimedean/Real/Basic.lean',
                   '@ns=Real>instArchimedean',
                   '@decl')
S['cauchy_seq'] = ('Mathlib/Topology/UniformSpace/Cauchy.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CauchySeq(?![\\w.\\'])",
                   '@decl')
S['clm'] = ('Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContinuousLinearMap(?![\\w.\\'])",
                   '@decl')
S['compact'] = ('Mathlib/Topology/Defs/Filter.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsCompact(?![\\w.\\'])",
                   '@decl')
S['complete'] = ('Mathlib/Topology/UniformSpace/Cauchy.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CompleteSpace(?![\\w.\\'])",
                   '@decl')
S['continuous'] = ('Mathlib/Tactic/FunProp.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Continuous(?![\\w.\\'])",
                   '@decl')
S['continuous_on'] = ('Mathlib/Topology/Defs/Filter.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContinuousOn(?![\\w.\\'])",
                   '@decl')
S['convex'] = ('Mathlib/Analysis/Convex/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Convex(?![\\w.\\'])",
                   '@decl')
S['cos'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>cos',
                   '@decl')
S['deriv'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+deriv(?![\\w.\\'])",
                   '@decl')
S['eventually'] = ('Mathlib/Order/Filter/Defs.lean',
                   '@ns=Filter>Eventually',
                   '@decl')
S['exp'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '@ns=Real>exp',
                   '@decl')
S['exp_zero'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '@ns=Real>exp_zero',
                   '@decl')
S['filter'] = ('Mathlib/Order/Filter/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Filter(?![\\w.\\'])",
                   '@decl')
S['gamma'] = ('Mathlib/Analysis/SpecialFunctions/Gamma/Basic.lean',
                   '^@\\[irreducible, pp_nodot\\] def Gamma',
                   '@decl')
S['has_deriv'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasDerivAt(?![\\w.\\'])",
                   '@decl')
S['has_sum'] = ('Mathlib/Topology/Algebra/InfiniteSum/Module.lean',
                   '^protected theorem ContinuousLinearMap\\.hasSum',
                   '@decl')
S['icc'] = ('Mathlib/Order/Interval/Set/Defs.lean',
                   '@ns=Set>Icc',
                   '@decl')
S['ivt'] = ('Mathlib/Topology/Order/IntermediateValue.lean',
                   '^theorem intermediate_value_univ \\[',
                   '@decl')
S['ivt_i'] = ('Mathlib/Topology/Order/IntermediateValue.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+intermediate_value_Icc(?![\\w.\\'])",
                   '@decl')
S['ivt_univ'] = ('Mathlib/Topology/Order/IntermediateValue.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+intermediate_value_univ(?![\\w.\\'])",
                   '@decl')
S['log'] = ('Mathlib/Analysis/SpecialFunctions/Log/Basic.lean',
                   '@ns=Real>log',
                   '@decl')
S['log_inv'] = ('Mathlib/Analysis/SpecialFunctions/Log/Basic.lean',
                   '@ns=Real>log_inv',
                   '@decl')
S['metric'] = ('Mathlib/Topology/MetricSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MetricSpace(?![\\w.\\'])",
                   '@decl')
S['monotone'] = ('Mathlib/Order/Monotone/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Monotone(?![\\w.\\'])",
                   '@decl')
S['monotone_on'] = ('Mathlib/Order/Monotone/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MonotoneOn(?![\\w.\\'])",
                   '@decl')
S['poly_deriv'] = ('Mathlib/Analysis/Calculus/Deriv/Polynomial.lean',
                   '@ns=Polynomial>deriv',
                   '@decl')
S['real'] = ('Mathlib/Basic/Real/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Real(?![\\w.\\'])",
                   '@decl')
S['sin'] = ('Mathlib/Analysis/Complex/Trigonometric.lean',
                   '@ns=Real>sin',
                   '@decl')
S['sqrt'] = ('Mathlib/Analysis/Real/Sqrt.lean',
                   '@ns=Real>sqrt',
                   '@decl')
S['sqrt_sq'] = ('Mathlib/Analysis/Real/Sqrt.lean',
                   '@ns=Real>sqrt_sq',
                   '@decl')
S['summable'] = ('Mathlib/Topology/Algebra/InfiniteSum/Module.lean',
                   '^protected theorem ContinuousLinearMap\\.summable',
                   '@decl')
S['tendsto'] = ('Mathlib/Order/Filter/Defs.lean',
                   '@ns=Filter>Tendsto',
                   '@decl')
S['uniform_cont'] = ('Mathlib/Topology/UniformSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+UniformContinuous(?![\\w.\\'])",
                   '@decl')
S['uniform_conv'] = ('Mathlib/Topology/Algebra/Module/Spaces/UniformConvergenceCLM.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+UniformConvergenceCLM(?![\\w.\\'])",
                   '@decl')
