# -*- coding: utf-8 -*-
"""《complex》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['abs_exp'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '^theorem abs_exp ',
                   '@decl')
S['abs_log'] = ('Mathlib/Analysis/Complex/Arg.lean',
                   '^theorem norm_add_eq ',
                   '@decl')
S['analytic_at_iff'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '^theorem analyticAt_iff_eventually_differentiableAt ',
                   '@decl')
S['analytic_clog'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Analytic.lean',
                   '^theorem AnalyticOnNhd\\.clog ',
                   '@decl')
S['analytic_cpow'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Analytic.lean',
                   '^theorem AnalyticOnNhd\\.cpow ',
                   '@decl')
S['analytic_iff_diff'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '^theorem analyticOnNhd_iff_differentiableOn ',
                   '@decl')
S['arg_def'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Arg.lean',
                   '^noncomputable def arg ',
                   '@decl')
S['arg_equiv'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Circle.lean',
                   '^noncomputable def argEquiv ',
                   '@decl')
S['arg_exp'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Arg.lean',
                   '^theorem arg_exp ',
                   '@decl')
S['arg_of_exp'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Circle.lean',
                   '^theorem exp_arg ',
                   '@decl')
S['arg_range'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Arg.lean',
                   '^theorem range_arg ',
                   '@decl')
S['arg_same_ray'] = ('Mathlib/Analysis/Complex/Arg.lean',
                   '^theorem sameRay_iff ',
                   '@decl')
S['cartan'] = ('Mathlib/Analysis/Complex/ValueDistribution/Cartan.lean',
                   '^theorem characteristic_top_eq_circleAverage_add_circleAverage ',
                   '@decl')
S['cauchy_deriv'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '^theorem hasDerivAt_circleIntegral_sub_inv_smul ',
                   '@decl')
S['cauchy_diff'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '^theorem circleIntegral_sub_inv_smul_of_differentiable_on_off_countable ',
                   '@decl')
S['cauchy_zero'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '^theorem circleIntegral_eq_zero_of_differentiable_on_off_countable ',
                   '@decl')
S['circle_avg'] = ('Mathlib/Analysis/Complex/MeanValue.lean',
                   '^theorem circleAverage_of_differentiable_on_off_countable ',
                   '@decl')
S['circle_avg_smul'] = ('Mathlib/Analysis/Complex/MeanValue.lean',
                   '^theorem DiffContOnCl\\.circleAverage_smul_div ',
                   '@decl')
S['circle_def'] = ('Mathlib/Analysis/Complex/Circle.lean',
                   '^def Circle ',
                   '@decl')
S['circle_exp'] = ('Mathlib/Analysis/Complex/Circle.lean',
                   '^def exp : C\\(ℝ, Circle\\)',
                   '@decl')
S['circle_exp_add'] = ('Mathlib/Analysis/Complex/Circle.lean',
                   '^theorem exp_add ',
                   '@decl')
S['circle_map'] = ('Mathlib/Analysis/SpecialFunctions/Complex/CircleMap.lean',
                   '^def circleMap ',
                   '@decl')
S['circle_map_mem'] = ('Mathlib/Analysis/SpecialFunctions/Complex/CircleMap.lean',
                   '^theorem circleMap_mem_sphere ',
                   '@decl')
S['clog_deriv'] = ('Mathlib/Analysis/SpecialFunctions/Complex/LogDeriv.lean',
                   '^theorem HasDerivAt\\.clog ',
                   '@decl')
S['conformal_at'] = ('Mathlib/Analysis/Complex/Conformal.lean',
                   '^theorem DifferentiableAt\\.conformalAt ',
                   '@decl')
S['conformal_iff'] = ('Mathlib/Analysis/Complex/Conformal.lean',
                   '^theorem isConformalMap_iff_is_complex_or_conj_linear ',
                   '@decl')
S['conj_ae'] = ('Mathlib/Analysis/Complex/Basic.lean',
                   '^def conjCAE ',
                   '@decl')
S['deriv_log'] = ('Mathlib/Analysis/SpecialFunctions/Complex/LogDeriv.lean',
                   '^theorem deriv_log ',
                   '@decl')
S['exp_add'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '^theorem exp_add ',
                   '@decl')
S['exp_bound'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '^theorem exp_bound ',
                   '@decl')
S['exp_def'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '^def exp ',
                   '@decl')
S['exp_eq_one_iff'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Log.lean',
                   '^theorem exp_eq_one_iff ',
                   '@decl')
S['exp_injective'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '^theorem exp_injective ',
                   '@decl')
S['exp_log'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Log.lean',
                   '^theorem exp_log ',
                   '@decl')
S['exp_pos'] = ('Mathlib/Analysis/Complex/Exponential.lean',
                   '^theorem exp_pos ',
                   '@decl')
S['fexists_root'] = ('Mathlib/Analysis/Complex/Polynomial/Basic.lean',
                   '^theorem exists_root ',
                   '@decl')
S['gauss_lucas'] = ('Mathlib/Analysis/Complex/Polynomial/GaussLucas.lean',
                   '^theorem rootSet_derivative_subset_convexHull_rootSet ',
                   '@decl')
S['harmonic_analytic'] = ('Mathlib/Analysis/Complex/Harmonic/Analytic.lean',
                   '^theorem HarmonicAt\\.analyticAt ',
                   '@decl')
S['harmonic_liouville'] = ('Mathlib/Analysis/Complex/Harmonic/Liouville.lean',
                   '^theorem InnerProductSpace\\.bounded_harmonic_on_complex_plane_is_constant ',
                   '@decl')
S['harmonic_mean_value'] = ('Mathlib/Analysis/Complex/Harmonic/MeanValue.lean',
                   '^theorem HarmonicContOnCl\\.circleAverage_eq ',
                   '@decl')
S['herglotz_kernel'] = ('Mathlib/Analysis/Complex/Poisson.lean',
                   '^theorem DiffContOnCl\\.circleAverage_re_herglotzRieszKernel_smul ',
                   '@decl')
S['im_clm'] = ('Mathlib/Analysis/Complex/Basic.lean',
                   '^def imCLM ',
                   '@decl')
S['is_alg_closed'] = ('Mathlib/Analysis/Complex/Polynomial/Basic.lean',
                   '^instance isAlgClosed ',
                   '@decl')
S['is_conservative'] = ('Mathlib/Analysis/Complex/HasPrimitives.lean',
                   '^def IsConservativeOn ',
                   '@decl')
S['is_exact'] = ('Mathlib/Analysis/Complex/HasPrimitives.lean',
                   '^def IsExactOn ',
                   '@decl')
S['isometry_conj'] = ('Mathlib/Analysis/Complex/Basic.lean',
                   '^theorem isometry_conj ',
                   '@decl')
S['jensen'] = ('Mathlib/Analysis/Complex/JensenFormula.lean',
                   '^theorem AnalyticOnNhd\\.circleAverage_log_norm ',
                   '@decl')
S['liouville'] = ('Mathlib/Analysis/Complex/Liouville.lean',
                   '^theorem norm_deriv_le_of_forall_mem_sphere_norm_le ',
                   '@decl')
S['local_uniform'] = ('Mathlib/Analysis/Complex/LocallyUniformLimit.lean',
                   '^theorem logDeriv_tendsto ',
                   '@decl')
S['log_def'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Log.lean',
                   '^noncomputable def log ',
                   '@decl')
S['log_exp'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Log.lean',
                   '^theorem log_exp ',
                   '@decl')
S['log_re'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Log.lean',
                   '^theorem log_re ',
                   '@decl')
S['log_zero'] = ('Mathlib/Analysis/SpecialFunctions/Complex/Log.lean',
                   '^theorem log_zero ',
                   '@decl')
S['norm_mul_self'] = ('Mathlib/Analysis/Complex/Norm.lean',
                   '^theorem norm_mul_self_eq_normSq ',
                   '@decl')
S['of_real_clm'] = ('Mathlib/Analysis/Complex/Basic.lean',
                   '^def ofRealCLM ',
                   '@decl')
S['open_mapping'] = ('Mathlib/Analysis/Complex/OpenMapping.lean',
                   '^theorem AnalyticOnNhd\\.is_constant_or_isOpenMap ',
                   '@decl')
S['poisson_kernel'] = ('Mathlib/Analysis/Complex/Poisson.lean',
                   '^theorem DiffContOnCl\\.circleAverage_poissonKernel_smul ',
                   '@decl')
S['range_norm_sq'] = ('Mathlib/Analysis/Complex/Norm.lean',
                   '^theorem range_normSq ',
                   '@decl')
S['re_clm'] = ('Mathlib/Analysis/Complex/Basic.lean',
                   '^def reCLM ',
                   '@decl')
S['removable'] = ('Mathlib/Analysis/Complex/RemovableSingularity.lean',
                   '^theorem analyticAt_of_differentiable_on_punctured_nhds_of_continuousAt ',
                   '@decl')
S['schwarz_deriv'] = ('Mathlib/Analysis/Complex/Schwarz.lean',
                   '^theorem norm_deriv_le_one_of_mapsTo_ball ',
                   '@decl')
S['schwarz_fderiv'] = ('Mathlib/Analysis/Complex/Schwarz.lean',
                   '^theorem norm_fderiv_le_one_of_mapsTo_ball ',
                   '@decl')
