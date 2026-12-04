# -*- coding: utf-8 -*-
"""《diffgeo》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['alternating_map'] = ('Mathlib/Topology/Algebra/Module/Alternating/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContinuousAlternatingMap(?![\\w.\\'])",
                   '@decl')
S['chart_source'] = ('Mathlib/Geometry/Manifold/ChartedSpace.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+mem_chart_source(?![\\w.\\'])",
                   '@decl')
S['charted_space'] = ('Mathlib/Geometry/Manifold/ChartedSpace.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ChartedSpace(?![\\w.\\'])",
                   '@decl')
S['cont_mdiff'] = ('Mathlib/Geometry/Manifold/ContMDiff/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContMDiff(?![\\w.\\'])",
                   '@decl')
S['cont_mdiff_at'] = ('Mathlib/Geometry/Manifold/ContMDiff/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContMDiffAt(?![\\w.\\'])",
                   '@decl')
S['cont_mdiff_within_at'] = ('Mathlib/Geometry/Manifold/ContMDiff/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContMDiffWithinAt(?![\\w.\\'])",
                   '@decl')
S['covariant_derivative'] = ('Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CovariantDerivative(?![\\w.\\'])",
                   '@decl')
S['has_fderiv_at'] = ('Mathlib/Analysis/Calculus/FDeriv/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasFDerivAt(?![\\w.\\'])",
                   '@decl')
S['has_mfderiv_at'] = ('Mathlib/Geometry/Manifold/MFDeriv/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasMFDerivAt(?![\\w.\\'])",
                   '@decl')
S['integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral',
                   '@decl')
S['integral_curve'] = ('Mathlib/Geometry/Manifold/IntegralCurve/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsMIntegralCurve(?![\\w.\\'])",
                   '@decl')
S['is_covariant_derivative_on'] = ('Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsCovariantDerivativeOn(?![\\w.\\'])",
                   '@decl')
S['is_manifold'] = ('Mathlib/Geometry/Manifold/IsManifold/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsManifold(?![\\w.\\'])",
                   '@decl')
S['left_invariant_derivation'] = ('Mathlib/Geometry/Manifold/Algebra/LeftInvariantDerivation.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LeftInvariantDerivation(?![\\w.\\'])",
                   '@decl')
S['lie_add_group'] = ('Mathlib/Geometry/Manifold/Algebra/LieGroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LieAddGroup(?![\\w.\\'])",
                   '@decl')
S['lie_bracket'] = ('Mathlib/Geometry/Manifold/VectorField/LieBracket.lean',
                   '@ns=VectorField>mlieBracket',
                   '@decl')
S['lie_group'] = ('Mathlib/Geometry/Manifold/Algebra/LieGroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LieGroup(?![\\w.\\'])",
                   '@decl')
S['mdifferentiable_at'] = ('Mathlib/Geometry/Manifold/MFDeriv/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MDifferentiableAt(?![\\w.\\'])",
                   '@decl')
S['mfderiv'] = ('Mathlib/Geometry/Manifold/MFDeriv/Defs.lean',
                   '^def mfderiv ',
                   '@decl')
S['riemannian_edist'] = ('Mathlib/Geometry/Manifold/Riemannian/PathELength.lean',
                   '@ns=Manifold>riemannianEDist',
                   '@decl')
S['riemannian_manifold'] = ('Mathlib/Geometry/Manifold/Riemannian/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsRiemannianManifold(?![\\w.\\'])",
                   '@decl')
S['sphere_chart'] = ('Mathlib/Geometry/Manifold/Instances/Sphere.lean',
                   '^instance EuclideanSpace\\.instIsManifoldSphere',
                   '@decl')
S['tangent_bundle'] = ('Mathlib/Geometry/Manifold/IsManifold/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+TangentBundle(?![\\w.\\'])",
                   '@decl')
S['tangent_space'] = ('Mathlib/Geometry/Manifold/IsManifold/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+TangentSpace(?![\\w.\\'])",
                   '@decl')
S['tensorial_at'] = ('Mathlib/Geometry/Manifold/VectorBundle/Tensoriality.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+TensorialAt(?![\\w.\\'])",
                   '@decl')
S['torsion'] = ('Mathlib/Geometry/Manifold/VectorBundle/CovariantDerivative/Torsion.lean',
                   '@ns=CovariantDerivative>torsion',
                   '@decl')
