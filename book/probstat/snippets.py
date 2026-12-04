# -*- coding: utf-8 -*-
"""《probstat》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['bernoulli'] = ('Mathlib/Probability/Distributions/Bernoulli.lean',
                   '^noncomputable def bernoulliMeasure',
                   '@decl')
S['borel_cantelli'] = ('Mathlib/Probability/BorelCantelli.lean',
                   '^theorem measure_limsup_eq_one',
                   '@decl')
S['cdf'] = ('Mathlib/Probability/CDF.lean',
                   '^def cdf ',
                   '@decl')
S['clt'] = ('Mathlib/Probability/CentralLimitTheorem.lean',
                   '^theorem tendstoInDistribution_inv_sqrt_mul_sum ',
                   '@decl')
S['cond'] = ('Mathlib/Probability/ConditionalProbability.lean',
                   '^theorem cond_apply ',
                   '@decl')
S['cond_apply'] = ('Mathlib/Probability/ConditionalProbability.lean',
                   "^theorem cond_apply'",
                   '@decl')
S['cond_exp'] = ('Mathlib/MeasureTheory/Function/ConditionalExpectation/Basic.lean',
                   '^noncomputable def condExp',
                   '@decl')
S['cond_inter'] = ('Mathlib/Probability/ConditionalProbability.lean',
                   '^theorem cond_mul_eq_inter ',
                   '@decl')
S['conv_dist'] = ('Mathlib/MeasureTheory/Function/ConvergenceInDistribution.lean',
                   '^theorem tendstoInDistribution_iff_forall_integral_rclike_tendsto',
                   '@decl')
S['conv_measure'] = ('Mathlib/MeasureTheory/Function/ConvergenceInMeasure.lean',
                   '^def TendstoInMeasure',
                   '@decl')
S['covariance'] = ('Mathlib/Probability/Moments/Covariance.lean',
                   '^noncomputable def covariance',
                   '@decl')
S['finite_measure'] = ('Mathlib/MeasureTheory/Measure/Typeclasses/Finite.lean',
                   '@ns=MeasureTheory>IsFiniteMeasure',
                   '@decl')
S['gaussian'] = ('Mathlib/Probability/Distributions/Gaussian/Real.lean',
                   '^def gaussianReal',
                   '@decl')
S['has_law'] = ('Mathlib/Probability/HasLaw.lean',
                   '^structure HasLaw',
                   '@decl')
S['indep'] = ('Mathlib/Probability/Independence/Basic.lean',
                   '^def Indep ',
                   '@decl')
S['indep_fun'] = ('Mathlib/Probability/Independence/Basic.lean',
                   '^def IndepFun',
                   '@decl')
S['indep_sets'] = ('Mathlib/Probability/Independence/Basic.lean',
                   '^def IndepSets',
                   '@decl')
S['integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral',
                   '@decl')
S['integral_const'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral_const_mul',
                   '@decl')
S['martingale'] = ('Mathlib/Probability/Martingale/Basic.lean',
                   '^def Martingale',
                   '@decl')
S['measure'] = ('Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean',
                   '@ns=MeasureTheory>Measure',
                   '@decl')
S['pmf'] = ('Mathlib/Probability/ProbabilityMassFunction/Basic.lean',
                   '^def PMF',
                   '@decl')
S['pmf_tsum'] = ('Mathlib/Probability/ProbabilityMassFunction/Basic.lean',
                   '^theorem tsum_coe ',
                   '@decl')
S['strong_law'] = ('Mathlib/Probability/StrongLaw.lean',
                   '^theorem strong_law_ae_real',
                   '@decl')
S['variance'] = ('Mathlib/Probability/Moments/Variance.lean',
                   '^def variance',
                   '@decl')
S['variance_nonneg'] = ('Mathlib/Probability/Moments/Variance.lean',
                   '^theorem variance_nonneg',
                   '@decl')
