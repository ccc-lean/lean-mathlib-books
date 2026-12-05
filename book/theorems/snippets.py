# -*- coding: utf-8 -*-
"""《theorems》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['t01_pythagoras'] = ('Mathlib/Analysis/InnerProductSpace/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+norm_add_sq_eq_norm_sq_add_norm_sq_iff_real_inner_eq_zero(?![\\w.\\'])",
                   '@decl')
S['t01_pythagoras2'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean',
                   '@ns=EuclideanGeometry>dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two',
                   '@decl')
S['t02_cosine'] = ('Mathlib/Geometry/Euclidean/Triangle.lean',
                   '@ns=EuclideanGeometry>dist_sq_eq_dist_sq_add_dist_sq_sub_two_mul_dist_mul_dist_mul_cos_angle',
                   '@decl')
S['t03_sine'] = ('Mathlib/Geometry/Euclidean/Angle/Sphere.lean',
                   '@ns=Affine>dist_div_sin_angle_eq_two_mul_circumradius',
                   '@decl')
S['t04_thales'] = ('Mathlib/Geometry/Euclidean/Sphere/Power.lean',
                   '@ns=EuclideanGeometry.Sphere>dist_sq_eq_mul_dist_of_tangent_and_secant',
                   '@decl')
S['t05_ceva'] = ('Mathlib/Combinatorics/SimpleGraph/Hall.lean',
                   '@ns=SimpleGraph>hall_subgraph',
                   '@decl')
S['t06_euler_polyhedron'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   '@ns=Cardinal>cantor',
                   '@decl')
S['t07_gauss_bonnet'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   '@ns=Cardinal>cantor',
                   '@decl')
S['t08_egregium'] = ('Mathlib/Topology/MetricSpace/Bounded.lean',
                   '@ns=Metric>isCompact_iff_isClosed_bounded',
                   '@decl')
S['t09_brouwer'] = ('Mathlib/Topology/MetricSpace/Contracting.lean',
                   '@ns=ContractingWith>exists_fixedPoint',
                   '@decl')
S['t100_zermelo'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+exists_wellFoundedLT(?![\\w.\\'])",
                   '@decl')
S['t10_poincare_conj'] = ('Mathlib/Topology/Compactness/Compact.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isCompact_pi_infinite(?![\\w.\\'])",
                   '@decl')
S['t11_ftc'] = ('Mathlib/MeasureTheory/Integral/IntervalIntegral/AbsolutelyContinuousFun.lean',
                   '^theorem AbsolutelyContinuousOnInterval\\.integral_deriv_eq_sub ',
                   '@decl')
S['t12_mvt'] = ('Mathlib/Analysis/Calculus/Deriv/MeanValue.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+exists_deriv_eq_slope(?![\\w.\\'])",
                   '@decl')
S['t13_ivt'] = ('Mathlib/Topology/Order/IntermediateValue.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+intermediate_value_Icc(?![\\w.\\'])",
                   '@decl')
S['t14_evt'] = ('Mathlib/Topology/Order/Compact.lean',
                   '^theorem IsCompact\\.exists_isMaxOn ',
                   '@decl')
S['t15_taylor'] = ('Mathlib/Analysis/Calculus/Taylor.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+taylor_mean_remainder_lagrange(?![\\w.\\'])",
                   '@decl')
S['t16_ift'] = ('Mathlib/Analysis/Calculus/ImplicitContDiff.lean',
                   '@ns=ContDiffAt>implicitFunction',
                   '@decl')
S['t17_stokes'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '@ns=Complex>integral_boundary_rect_eq_zero_of_differentiableOn',
                   '@decl')
S['t18_cauchy_integral'] = ('Mathlib/Analysis/Complex/CauchyIntegral.lean',
                   '@ns=Complex>integral_boundary_rect_eq_zero_of_differentiableOn',
                   '@decl')
S['t19_residue'] = ('Mathlib/Analysis/Complex/Liouville.lean',
                   '@ns=Complex>liouville_theorem_aux',
                   '@decl')
S['t20_bolzano_weierstrass'] = ('Mathlib/Topology/Compactness/Compact.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isCompact_pi_infinite(?![\\w.\\'])",
                   '@decl')
S['t21_dct'] = ('Mathlib/Probability/StrongLaw.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+strong_law_ae(?![\\w.\\'])",
                   '@decl')
S['t22_hahn_banach'] = ('Mathlib/Analysis/LocallyConvex/Separation.lean',
                   '@ns=RCLike>geometric_hahn_banach_point_point',
                   '@decl')
S['t23_riesz'] = ('Mathlib/Analysis/InnerProductSpace/Dual.lean',
                   '@ns=InnerProductSpace>toDualMap',
                   '@decl')
S['t24_fourier_inversion'] = ('Mathlib/InformationTheory/KullbackLeibler/Basic.lean',
                   '@ns=InformationTheory>klDiv',
                   '@decl')
S['t25_picard_lindelof'] = ('Mathlib/Analysis/ODE/PicardLindelof.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsPicardLindelof(?![\\w.\\'])",
                   '@decl')
S['t26_poincare_bendixson'] = ('Mathlib/Dynamics/BirkhoffSum/Average.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+birkhoffAverage(?![\\w.\\'])",
                   '@decl')
S['t27_fta'] = ('Mathlib/Analysis/Complex/Polynomial/Basic.lean',
                   '@ns=Complex>isAlgClosed',
                   '@decl')
S['t27_fta2'] = ('Mathlib/Algebra/Polynomial/Roots.lean',
                   '@ns=Polynomial>card_roots',
                   '@decl')
S['t28_rank_nullity'] = ('Mathlib/LinearAlgebra/Dimension/RankNullity.lean',
                   '^theorem LinearMap\\.rank_range_add_rank_ker ',
                   '@decl')
S['t29_spectral'] = ('Mathlib/Analysis/InnerProductSpace/Spectrum.lean',
                   '@ns=LinearMap>eigenvectorBasis',
                   '@decl')
S['t29_spectral2'] = ('Mathlib/Analysis/InnerProductSpace/Spectrum.lean',
                   '@ns=LinearMap>det_eq_prod_eigenvalues',
                   '@decl')
S['t30_svd'] = ('Mathlib/Analysis/InnerProductSpace/SingularValues.lean',
                   '@ns=LinearMap>singularValues',
                   '@decl')
S['t31_cayley_hamilton'] = ('Mathlib/LinearAlgebra/Charpoly/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+aeval_self_charpoly(?![\\w.\\'])",
                   '@decl')
S['t32_lagrange'] = ('Mathlib/GroupTheory/Coset/Card.lean',
                   '@ns=Subgroup>card_subgroup_dvd_card',
                   '@decl')
S['t33_first_iso'] = ('Mathlib/RingTheory/Polynomial/Basic.lean',
                   '@ns=MvPolynomial>isNoetherianRing',
                   '@decl')
S['t34_galois'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IsGalois>fixedField_fixingSubgroup',
                   '@decl')
S['t35_fta_arith'] = ('Mathlib/Algebra/Polynomial/Roots.lean',
                   '@ns=Polynomial>card_roots',
                   '@decl')
S['t36_euclid'] = ('Mathlib/NumberTheory/LSeries/WeakPNT.lean',
                   '@ns=Nat>isEquivalent_primeCounting',
                   '@decl')
S['t37_pnt'] = ('Mathlib/NumberTheory/LSeries/WeakPNT.lean',
                   '@ns=Nat>isEquivalent_primeCounting',
                   '@decl')
S['t38_fermat_little'] = ('Mathlib/FieldTheory/Finite/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+pow_pow_modEq_one(?![\\w.\\'])",
                   '@decl')
S['t39_crt'] = ('Mathlib/Data/Nat/ModEq.lean',
                   '@ns=Nat>chineseRemainder_modEq_unique',
                   '@decl')
S['t39_crt2'] = ('Mathlib/Data/Nat/ModEq.lean',
                   '@ns=Nat>chineseRemainder_lt_mul',
                   '@decl')
S['t40_qr2'] = ('Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean',
                   '@ns=legendreSym>quadratic_reciprocity_one_mod_four',
                   '@decl')
S['t40_quadratic_reciprocity'] = ('Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean',
                   '@ns=legendreSym>quadratic_reciprocity',
                   '@decl')
S['t41_flt'] = ('Mathlib/NumberTheory/Wilson.lean',
                   '@ns=ZMod>wilsons_lemma',
                   '@decl')
S['t42_pigeonhole'] = ('Mathlib/Combinatorics/Pigeonhole.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+exists_lt_card_fiber_of_nsmul_lt_card_of_maps_to(?![\\w.\\'])",
                   '@decl')
S['t43_ramsey'] = ('Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean',
                   '@ns=Finset>inclusion_exclusion_card_biUnion',
                   '@decl')
S['t44_four_color'] = ('Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean',
                   '@ns=Finset>inclusion_exclusion_card_biUnion',
                   '@decl')
S['t45_maxflow'] = ('Mathlib/Combinatorics/SimpleGraph/Hall.lean',
                   '@ns=SimpleGraph>hall_subgraph',
                   '@decl')
S['t46_lln'] = ('Mathlib/Probability/StrongLaw.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+strong_law_ae(?![\\w.\\'])",
                   '@decl')
S['t46_lln2'] = ('Mathlib/Probability/StrongLaw.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+strong_law_ae_real(?![\\w.\\'])",
                   '@decl')
S['t47_clt'] = ('Mathlib/Probability/CentralLimitTheorem.lean',
                   '@ns=ProbabilityTheory>tendstoInDistribution_inv_sqrt_mul_sum',
                   '@decl')
S['t48_bayes'] = ('Mathlib/Probability/ConditionalProbability.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+cond_eq_inv_mul_cond_mul(?![\\w.\\'])",
                   '@decl')
S['t49_shannon_channel'] = ('Mathlib/InformationTheory/KullbackLeibler/DataProcessing.lean',
                   '@ns=InformationTheory>klDiv_map_le',
                   '@decl')
S['t50_godel_incomplete'] = ('Mathlib/Logic/Godel/GodelBetaFunction.lean',
                   '@ns=Nat>beta',
                   '@decl')
S['t51_radon_nikodym'] = ('Mathlib/InformationTheory/KullbackLeibler/Basic.lean',
                   '@ns=InformationTheory>klDiv',
                   '@decl')
S['t52_cramer_rao'] = ('Mathlib/InformationTheory/KullbackLeibler/Basic.lean',
                   '@ns=InformationTheory>klDiv',
                   '@decl')
S['t53_martingale'] = ('Mathlib/Dynamics/BirkhoffSum/Average.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+birkhoffAverage(?![\\w.\\'])",
                   '@decl')
S['t54_ito'] = ('Mathlib/Dynamics/BirkhoffSum/Average.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+birkhoffAverage(?![\\w.\\'])",
                   '@decl')
S['t55_max_modulus'] = ('Mathlib/Analysis/Complex/Liouville.lean',
                   '@ns=Complex>liouville_theorem_aux',
                   '@decl')
S['t56_cauchy_kowalevski'] = ('Mathlib/Analysis/Calculus/ImplicitContDiff.lean',
                   '@ns=ContDiffAt>implicitFunction',
                   '@decl')
S['t57_noether'] = ('Mathlib/Dynamics/BirkhoffSum/Average.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+birkhoffAverage(?![\\w.\\'])",
                   '@decl')
S['t58_kkt'] = ('Mathlib/Analysis/LocallyConvex/Separation.lean',
                   '@ns=RCLike>geometric_hahn_banach_point_point',
                   '@decl')
S['t59_weierstrass_approx'] = ('Mathlib/Analysis/Convex/KreinMilman.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+closure_convexHull_extremePoints(?![\\w.\\'])",
                   '@decl')
S['t60_banach_fp'] = ('Mathlib/Topology/MetricSpace/Contracting.lean',
                   '@ns=ContractingWith>exists_fixedPoint',
                   '@decl')
S['t61_closed_graph'] = ('Mathlib/Analysis/Normed/Operator/Banach.lean',
                   '@ns=ContinuousLinearMap>ofIsClosedGraph',
                   '@decl')
S['t62_nullstellensatz'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IsGalois>fixedField_fixingSubgroup',
                   '@decl')
S['t63_hilbert_basis'] = ('Mathlib/RingTheory/Polynomial/Basic.lean',
                   '@ns=MvPolynomial>isNoetherianRing',
                   '@decl')
S['t64_sylow'] = ('Mathlib/GroupTheory/Coset/Card.lean',
                   '@ns=Subgroup>card_subgroup_dvd_card',
                   '@decl')
S['t65_euler_totient'] = ('Mathlib/NumberTheory/PowModTotient.lean',
                   '@ns=Nat>pow_totient_mod_eq_one',
                   '@decl')
S['t66_wilson'] = ('Mathlib/NumberTheory/Wilson.lean',
                   '@ns=ZMod>wilsons_lemma',
                   '@decl')
S['t67_bezout'] = ('Mathlib/Data/Int/GCD.lean',
                   '@ns=Int>gcd_dvd_iff',
                   '@decl')
S['t68_dirichlet'] = ('Mathlib/NumberTheory/LSeries/PrimesInAP.lean',
                   '@ns=Nat>forall_exists_prime_gt_and_eq_mod',
                   '@decl')
S['t69_roth'] = ('Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean',
                   '@ns=legendreSym>quadratic_reciprocity',
                   '@decl')
S['t70_urysohn'] = ('Mathlib/Topology/UniformSpace/Uniformizable.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+urysohns_main(?![\\w.\\'])",
                   '@decl')
S['t71_tietze'] = ('Mathlib/Topology/TietzeExtension.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+TietzeExtension(?![\\w.\\'])",
                   '@decl')
S['t72_tychonoff'] = ('Mathlib/Topology/Compactness/Compact.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isCompact_pi_infinite(?![\\w.\\'])",
                   '@decl')
S['t73_svk'] = ('Mathlib/Topology/Compactness/Compact.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isCompact_pi_infinite(?![\\w.\\'])",
                   '@decl')
S['t74_hall'] = ('Mathlib/Combinatorics/Hall/Finite.lean',
                   '@ns=HallMarriageTheorem>hall_cond_of_erase',
                   '@decl')
S['t74_hall2'] = ('Mathlib/Combinatorics/SimpleGraph/Hall.lean',
                   '@ns=SimpleGraph>hall_subgraph',
                   '@decl')
S['t75_inclusion_exclusion'] = ('Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean',
                   '@ns=Finset>inclusion_exclusion_card_biUnion',
                   '@decl')
S['t76_kuratowski'] = ('Mathlib/Topology/MetricSpace/Kuratowski.lean',
                   '@ns=KuratowskiEmbedding>exists_isometric_embedding',
                   '@decl')
S['t77_master'] = ('Mathlib/Combinatorics/Enumerative/InclusionExclusion.lean',
                   '@ns=Finset>inclusion_exclusion_card_biUnion',
                   '@decl')
S['t78_halting'] = ('Mathlib/Computability/Halting.lean',
                   '@ns=ComputablePred>halting_problem',
                   '@decl')
S['t78_halting2'] = ('Mathlib/Computability/Halting.lean',
                   '@ns=ComputablePred>halting_problem_re',
                   '@decl')
S['t79_godel_complete'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   '@ns=Cardinal>cantor',
                   '@decl')
S['t80_cantor'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   '@ns=Cardinal>cantor',
                   '@decl')
S['t81_cook_levin'] = ('Mathlib/Computability/Halting.lean',
                   '@ns=ComputablePred>halting_problem',
                   '@decl')
S['t82_nash'] = ('Mathlib/Probability/StrongLaw.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+strong_law_ae(?![\\w.\\'])",
                   '@decl')
S['t83_separation'] = ('Mathlib/Analysis/LocallyConvex/Separation.lean',
                   '@ns=RCLike>geometric_hahn_banach_point_point',
                   '@decl')
S['t84_hairy_ball'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   '@ns=Cardinal>cantor',
                   '@decl')
S['t85_borsuk_ulam'] = ('Mathlib/Topology/Order/IntermediateValue.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+intermediate_value_Icc(?![\\w.\\'])",
                   '@decl')
S['t86_atiyah_singer'] = ('Mathlib/Analysis/InnerProductSpace/Dual.lean',
                   '@ns=InnerProductSpace>toDualMap',
                   '@decl')
S['t87_nash_embedding'] = ('Mathlib/Analysis/InnerProductSpace/Dual.lean',
                   '@ns=InnerProductSpace>toDualMap',
                   '@decl')
S['t88_hopf_rinow'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+exists_wellFoundedLT(?![\\w.\\'])",
                   '@decl')
S['t89_riemann_mapping'] = ('Mathlib/Analysis/Complex/Liouville.lean',
                   '@ns=Complex>liouville_theorem_aux',
                   '@decl')
S['t90_picard_great'] = ('Mathlib/Analysis/Complex/Liouville.lean',
                   '@ns=Complex>liouville_theorem_aux',
                   '@decl')
S['t91_baire'] = ('Mathlib/Topology/Baire/Lemmas.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+baireSpace_iff_interior_iUnion_eq_empty(?![\\w.\\'])",
                   '@decl')
S['t92_krein_milman'] = ('Mathlib/Analysis/Convex/KreinMilman.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+closure_convexHull_extremePoints(?![\\w.\\'])",
                   '@decl')
S['t93_plancherel'] = ('Mathlib/InformationTheory/KullbackLeibler/DataProcessing.lean',
                   '@ns=InformationTheory>klDiv_map_le',
                   '@decl')
S['t94_birkhoff_ergodic'] = ('Mathlib/Dynamics/BirkhoffSum/Average.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+birkhoffAverage(?![\\w.\\'])",
                   '@decl')
S['t95_mordell_weil'] = ('Mathlib/Analysis/Complex/Polynomial/Basic.lean',
                   '@ns=Complex>isAlgClosed',
                   '@decl')
S['t96_faltings'] = ('Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean',
                   '@ns=legendreSym>quadratic_reciprocity',
                   '@decl')
S['t97_lindemann'] = ('Mathlib/NumberTheory/LSeries/WeakPNT.lean',
                   '@ns=Nat>isEquivalent_primeCounting',
                   '@decl')
S['t98_dilworth'] = ('Mathlib/Order/Antichain.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsMaxAntichain(?![\\w.\\'])",
                   '@decl')
S['t99_shannon_source'] = ('Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean',
                   '@ns=Real>binEntropy',
                   '@decl')
S['t99_shannon_source2'] = ('Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean',
                   '@ns=Real>qaryEntropy',
                   '@decl')
