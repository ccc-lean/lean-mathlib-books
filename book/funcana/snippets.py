# -*- coding: utf-8 -*-
"""《funcana》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['banach_alaoglu'] = ('Mathlib/Analysis/Normed/Module/WeakDual.lean',
                   '^theorem isCompact_closedBall \\[',
                   '@decl')
S['clm'] = ('Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Basic.lean',
                   '^structure ContinuousLinearMap ',
                   '@decl')
S['closed_graph'] = ('Mathlib/Analysis/Normed/Operator/Banach.lean',
                   '^def ofIsClosedGraph ',
                   '@decl')
S['compact_op'] = ('Mathlib/Analysis/Normed/Operator/Compact/Basic.lean',
                   '^def IsCompactOperator ',
                   '@decl')
S['distribution'] = ('Mathlib/Analysis/Distribution/Distribution.lean',
                   '^abbrev Distribution :=',
                   '@decl')
S['dual'] = ('Mathlib/LinearAlgebra/Dual/Defs.lean',
                   '^abbrev Dual ',
                   '@decl')
S['fourier'] = ('Mathlib/Analysis/Fourier/Notation.lean',
                   '^class FourierTransform ',
                   '@decl')
S['fourier_coeff'] = ('Mathlib/Analysis/Fourier/AddCircle.lean',
                   '^def fourierCoeff ',
                   '@decl')
S['hahn_banach'] = ('Mathlib/Analysis/LocallyConvex/HahnBanach.lean',
                   '^theorem Module\\.Dual\\.exists_extension_of_le_seminorm \\[',
                   '@decl')
S['inner_product'] = ('Mathlib/Analysis/InnerProductSpace/Defs.lean',
                   '^class InnerProductSpace ',
                   '@decl')
S['is_closed_op'] = ('Mathlib/Analysis/Normed/Operator/Banach.lean',
                   '^protected theorem LinearMap\\.continuous_of_isClosed_graph ',
                   '@decl')
S['lp'] = ('Mathlib/MeasureTheory/Function/LpSpace/Basic.lean',
                   '^def Lp \\{α\\}',
                   '@decl')
S['mem_lp'] = ('Mathlib/MeasureTheory/Function/LpSeminorm/Defs.lean',
                   '^def MemLp ',
                   '@decl')
S['norm'] = ('Mathlib/Analysis/Normed/Group/Defs.lean',
                   '^class Norm ',
                   '@decl')
S['normed_space'] = ('Mathlib/Analysis/Normed/Module/Basic.lean',
                   '^class NormedSpace ',
                   '@decl')
S['orthonormal'] = ('Mathlib/Analysis/InnerProductSpace/PiL2.lean',
                   '^structure OrthonormalBasis ',
                   '@decl')
S['parseval'] = ('Mathlib/Analysis/InnerProductSpace/l2Space.lean',
                   '^protected theorem hasSum_norm_inner_sq ',
                   '@decl')
S['plancherel'] = ('Mathlib/Analysis/Fourier/AddCircle.lean',
                   '^theorem hasSum_sq_fourierCoeff \\(f',
                   '@decl')
S['riesz'] = ('Mathlib/Geometry/Euclidean/Projection.lean',
                   '^def orthogonalProjection ',
                   '@decl')
S['self_adjoint'] = ('Mathlib/Algebra/Star/SelfAdjoint.lean',
                   '^def IsSelfAdjoint ',
                   '@decl')
S['separation'] = ('Mathlib/Analysis/LocallyConvex/HahnBanach.lean',
                   '^theorem Module\\.Dual\\.exists_continuous_extension_of_le_seminorm ',
                   '@decl')
S['spectrum'] = ('Mathlib/Algebra/Algebra/Spectrum/Basic.lean',
                   '^def spectrum ',
                   '@decl')
S['test_function'] = ('Mathlib/Analysis/Distribution/TestFunction.lean',
                   '^structure TestFunction ',
                   '@decl')
S['weak_topology'] = ('Mathlib/Analysis/Normed/Module/WeakDual.lean',
                   '^def seminormFamily ',
                   '@decl')
