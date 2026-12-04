# -*- coding: utf-8 -*-
"""《mathlib》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['algebra_class'] = ('Mathlib/Algebra/Algebra/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Algebra(?![\\w.\\'])",
                   '@decl')
S['cardinal'] = ('Mathlib/SetTheory/Cardinal/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Cardinal(?![\\w.\\'])",
                   '@decl')
S['category'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '@ns=CategoryTheory>Category',
                   '@decl')
S['choice_axiom'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*choice(?![\\w.\\'])",
                   '@decl')
S['comm_group'] = ('Mathlib/Algebra/Group/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CommGroup(?![\\w.\\'])",
                   '@decl')
S['compact_space'] = ('Mathlib/Topology/Defs/Filter.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CompactSpace(?![\\w.\\'])",
                   '@decl')
S['complete_lattice'] = ('Mathlib/Order/CompleteLattice/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CompleteLattice(?![\\w.\\'])",
                   '@decl')
S['continuous_linear_map'] = ('Mathlib/Topology/Algebra/Module/ContinuousLinearMap/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ContinuousLinearMap(?![\\w.\\'])",
                   '@decl')
S['euclidean_space'] = ('Mathlib/Analysis/InnerProductSpace/PiL2.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+EuclideanSpace(?![\\w.\\'])",
                   '@decl')
S['field_class'] = ('Mathlib/Algebra/Field/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Field(?![\\w.\\'])",
                   '@decl')
S['filter_def'] = ('Mathlib/Order/Filter/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Filter(?![\\w.\\'])",
                   '@decl')
S['finset'] = ('Mathlib/Data/Finset/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Finset(?![\\w.\\'])",
                   '@decl')
S['fintype'] = ('Mathlib/Data/Fintype/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Fintype(?![\\w.\\'])",
                   '@decl')
S['functor'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '@ns=CategoryTheory>Functor',
                   '@decl')
S['group_class'] = ('Mathlib/Algebra/Group/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Group(?![\\w.\\'])",
                   '@decl')
S['has_deriv_at'] = ('Mathlib/Analysis/Calculus/Deriv/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HasDerivAt(?![\\w.\\'])",
                   '@decl')
S['ideal'] = ('Mathlib/RingTheory/Ideal/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Ideal(?![\\w.\\'])",
                   '@decl')
S['inner_product_space'] = ('Mathlib/Analysis/InnerProductSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+InnerProductSpace(?![\\w.\\'])",
                   '@decl')
S['integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral',
                   '@decl')
S['is_galois'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsGalois(?![\\w.\\'])",
                   '@decl')
S['lattice'] = ('Mathlib/Order/Defs/Lattice.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Lattice(?![\\w.\\'])",
                   '@decl')
S['manifold_class'] = ('Mathlib/Geometry/Manifold/IsManifold/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsManifold(?![\\w.\\'])",
                   '@decl')
S['matrix'] = ('Mathlib/LinearAlgebra/Matrix/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Matrix(?![\\w.\\'])",
                   '@decl')
S['measurable'] = ('Mathlib/MeasureTheory/MeasurableSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Measurable(?![\\w.\\'])",
                   '@decl')
S['measurable_set'] = ('Mathlib/MeasureTheory/MeasurableSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MeasurableSet(?![\\w.\\'])",
                   '@decl')
S['measure_def'] = ('Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean',
                   '@ns=MeasureTheory>Measure',
                   '@decl')
S['module_class'] = ('Mathlib/Algebra/Module/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Module(?![\\w.\\'])",
                   '@decl')
S['monoid_class'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Monoid(?![\\w.\\'])",
                   '@decl')
S['monoid_hom'] = ('Mathlib/Algebra/Group/Hom/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MonoidHom(?![\\w.\\'])",
                   '@decl')
S['monoidal'] = ('Mathlib/CategoryTheory/Monoidal/Category.lean',
                   '@ns=CategoryTheory>MonoidalCategory',
                   '@decl')
S['normed_space'] = ('Mathlib/Analysis/Normed/Module/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+NormedSpace(?![\\w.\\'])",
                   '@decl')
S['order_hom'] = ('Mathlib/Order/Hom/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+OrderHom(?![\\w.\\'])",
                   '@decl')
S['propext'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*propext(?![\\w.\\'])",
                   '@decl')
S['ring_class'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Ring(?![\\w.\\'])",
                   '@decl')
S['ringhom_def'] = ('Mathlib/Algebra/Ring/Hom/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+RingHom(?![\\w.\\'])",
                   '@decl')
S['set_def'] = ('Mathlib/Data/Set/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Set(?![\\w.\\'])",
                   '@decl')
S['sphere'] = ('Mathlib/Geometry/Euclidean/Sphere/Basic.lean',
                   '@ns=EuclideanGeometry>Sphere',
                   '@decl')
S['subgroup'] = ('Mathlib/Algebra/Group/Subgroup/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Subgroup(?![\\w.\\'])",
                   '@decl')
S['uniform_space'] = ('Mathlib/Topology/UniformSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+UniformSpace(?![\\w.\\'])",
                   '@decl')
