# -*- coding: utf-8 -*-
"""《axioms》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['ax01_choice'] = ('core:Init/Prelude.lean',
                   '^axiom Classical.choice ',
                   '@decl')
S['ax01_funext'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*funext(?![\\w.\\'])",
                   '@decl')
S['ax01_propext'] = ('core:Init/Core.lean',
                   '^axiom propext ',
                   '@decl')
S['ax01_quot_sound'] = ('core:Init/Prelude.lean',
                   '^axiom Quot.sound ',
                   '^unsafe axiom Quot.lcInv')
S['ax01_sorry'] = ('core:Init/Prelude.lean',
                   '^axiom sorryAx ',
                   '@decl')
S['ax02_addmonoid'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+AddMonoid(?![\\w.\\'])",
                   '@decl')
S['ax02_commgroup'] = ('Mathlib/Algebra/Group/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CommGroup(?![\\w.\\'])",
                   '@decl')
S['ax02_divinvmonoid'] = ('Mathlib/Algebra/Group/DivInvMonoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+DivInvMonoid(?![\\w.\\'])",
                   '@decl')
S['ax02_group'] = ('Mathlib/Algebra/Group/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Group(?![\\w.\\'])",
                   '@decl')
S['ax02_monoid'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Monoid(?![\\w.\\'])",
                   '@decl')
S['ax02_semigroup'] = ('Mathlib/Algebra/Group/Semigroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Semigroup(?![\\w.\\'])",
                   '@decl')
S['ax03_addcommmonoid'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+AddCommMonoid(?![\\w.\\'])",
                   '@decl')
S['ax03_commring'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CommRing(?![\\w.\\'])",
                   '@decl')
S['ax03_divisionring'] = ('Mathlib/Algebra/Field/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+DivisionRing(?![\\w.\\'])",
                   '@decl')
S['ax03_field'] = ('Mathlib/Algebra/Field/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Field(?![\\w.\\'])",
                   '@decl')
S['ax03_nonsemiring'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+NonUnitalNonAssocSemiring(?![\\w.\\'])",
                   '@decl')
S['ax03_ring'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Ring(?![\\w.\\'])",
                   '@decl')
S['ax03_semiring'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Semiring(?![\\w.\\'])",
                   '@decl')
S['ax04_boolean'] = ('Mathlib/Order/BooleanAlgebra/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+BooleanAlgebra(?![\\w.\\'])",
                   '@decl')
S['ax04_bounded'] = ('Mathlib/Order/BoundedOrder/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+BoundedOrder(?![\\w.\\'])",
                   '@decl')
S['ax04_cdl_min'] = ('Mathlib/Order/CompleteBooleanAlgebra.lean',
                   '^structure CompletelyDistribLattice\\.MinimalAxioms ',
                   '@decl')
S['ax04_complete'] = ('Mathlib/Order/CompleteLattice/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CompleteLattice(?![\\w.\\'])",
                   '@decl')
S['ax04_distriblattice'] = ('Mathlib/Order/Defs/Lattice.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+DistribLattice(?![\\w.\\'])",
                   '@decl')
S['ax04_frame_min'] = ('Mathlib/Order/CompleteBooleanAlgebra.lean',
                   '^structure Order\\.Frame\\.MinimalAxioms ',
                   '@decl')
S['ax04_heyting'] = ('Mathlib/Order/Heyting/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+HeytingAlgebra(?![\\w.\\'])",
                   '@decl')
S['ax04_lattice'] = ('Mathlib/Order/Defs/Lattice.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Lattice(?![\\w.\\'])",
                   '@decl')
S['ax04_linearorder'] = ('Mathlib/Order/Defs/LinearOrder.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LinearOrder(?![\\w.\\'])",
                   '@decl')
S['ax04_partialorder'] = ('Mathlib/Order/Defs/PartialOrder.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+PartialOrder(?![\\w.\\'])",
                   '@decl')
S['ax04_preorder'] = ('Mathlib/Order/Defs/PartialOrder.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Preorder(?![\\w.\\'])",
                   '@decl')
S['ax05_compact'] = ('Mathlib/Topology/Defs/Filter.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CompactSpace(?![\\w.\\'])",
                   '@decl')
S['ax05_complete'] = ('Mathlib/Topology/UniformSpace/Cauchy.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CompleteSpace(?![\\w.\\'])",
                   '@decl')
S['ax05_filter'] = ('Mathlib/Order/Filter/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Filter(?![\\w.\\'])",
                   '@decl')
S['ax05_iscompact'] = ('Mathlib/Topology/Defs/Filter.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsCompact(?![\\w.\\'])",
                   '@decl')
S['ax05_metric'] = ('Mathlib/Topology/MetricSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MetricSpace(?![\\w.\\'])",
                   '@decl')
S['ax05_t2'] = ('Mathlib/Topology/Separation/Hausdorff.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+T2Space(?![\\w.\\'])",
                   '@decl')
S['ax05_topspace'] = ('Mathlib/Topology/Defs/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+TopologicalSpace(?![\\w.\\'])",
                   '@decl')
S['ax05_uniform'] = ('Mathlib/Topology/UniformSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+UniformSpace(?![\\w.\\'])",
                   '@decl')
S['ax06_measurable'] = ('Mathlib/MeasureTheory/MeasurableSpace/Defs.lean',
                   '^@\\[class, wikidata Q3058218\\] structure MeasurableSpace ',
                   '@decl')
S['ax06_measure'] = ('Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean',
                   '^structure Measure ',
                   '@decl')
S['ax06_measurespace'] = ('Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MeasureSpace(?![\\w.\\'])",
                   '@decl')
S['ax06_outer'] = ('Mathlib/MeasureTheory/OuterMeasure/Defs.lean',
                   '@ns=MeasureTheory>OuterMeasure',
                   '@decl')
S['ax06_prob'] = ('Mathlib/MeasureTheory/Measure/ProbabilityMeasure.lean',
                   '@ns=MeasureTheory>ProbabilityMeasure',
                   '@decl')
S['ax07_category'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '@ns=CategoryTheory>Category',
                   '@decl')
S['ax07_categorystruct'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '@ns=CategoryTheory>CategoryStruct',
                   '@decl')
S['ax07_functor'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '@ns=CategoryTheory>Functor',
                   '@decl')
S['ax07_groupoid'] = ('Mathlib/CategoryTheory/Groupoid.lean',
                   '@ns=CategoryTheory>Groupoid',
                   '@decl')
S['ax07_monoidal'] = ('Mathlib/CategoryTheory/Monoidal/Category.lean',
                   '@ns=CategoryTheory>MonoidalCategoryStruct',
                   '@decl')
S['ax07_ringcat'] = ('Mathlib/Algebra/Category/Ring/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CommRingCat(?![\\w.\\'])",
                   '@decl')
S['ax08_affine'] = ('Mathlib/AlgebraicGeometry/AffineSpace.lean',
                   '@ns=AlgebraicGeometry>AffineSpace',
                   '@decl')
S['ax08_euclidean'] = ('Mathlib/Analysis/InnerProductSpace/PiL2.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+EuclideanSpace(?![\\w.\\'])",
                   '@decl')
S['ax08_innerproduct'] = ('Mathlib/Analysis/InnerProductSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+InnerProductSpace(?![\\w.\\'])",
                   '@decl')
S['ax08_module'] = ('Mathlib/Algebra/Module/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Module(?![\\w.\\'])",
                   '@decl')
S['ax08_normedspace'] = ('Mathlib/Analysis/Normed/Module/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+NormedSpace(?![\\w.\\'])",
                   '@decl')
S['ax08_seminormed'] = ('Mathlib/Analysis/Normed/Group/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+SeminormedAddCommGroup(?![\\w.\\'])",
                   '@decl')
S['ax08_simplex'] = ('Mathlib/LinearAlgebra/AffineSpace/Simplex/Basic.lean',
                   '@ns=Affine>Simplex',
                   '@decl')
S['ax09_liealgebra'] = ('Mathlib/Algebra/Lie/Basic.lean',
                   '^@\\[ext\\] class LieAlgebra ',
                   '@decl')
S['ax09_liegroup'] = ('Mathlib/Geometry/Manifold/Algebra/LieGroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LieGroup(?![\\w.\\'])",
                   '@decl')
S['ax09_liering'] = ('Mathlib/Algebra/Lie/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LieRing(?![\\w.\\'])",
                   '@decl')
S['ax09_manifold'] = ('Mathlib/Geometry/Manifold/IsManifold/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsManifold(?![\\w.\\'])",
                   '@decl')
S['ax09_symplectic'] = ('Mathlib/LinearAlgebra/SymplecticGroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+symplecticGroup(?![\\w.\\'])",
                   '@decl')
S['ax09_tangent'] = ('Mathlib/Geometry/Manifold/IsManifold/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+TangentSpace(?![\\w.\\'])",
                   '@decl')
S['ax10_acs'] = ('Mathlib/SetTheory/ZFC/Class.lean',
                   '@ns=ZFSet>choice',
                   '@decl')
S['ax10_aleph0_cont'] = ('Mathlib/SetTheory/Cardinal/Continuum.lean',
                   '@ns=Cardinal>aleph0_le_continuum',
                   '@decl')
S['ax10_continuum'] = ('Mathlib/SetTheory/Cardinal/Continuum.lean',
                   '@ns=Cardinal>continuum',
                   '@decl')
S['ax10_mkreal'] = ('Mathlib/Analysis/Real/Cardinality.lean',
                   '@ns=Cardinal>mk_real',
                   '@decl')
S['ax10_ordinal'] = ('Mathlib/SetTheory/Ordinal/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Ordinal(?![\\w.\\'])",
                   '@decl')
S['ax10_pset'] = ('Mathlib/SetTheory/ZFC/PSet.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+PSet(?![\\w.\\'])",
                   '@decl')
S['ax10_zfset'] = ('Mathlib/SetTheory/ZFC/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ZFSet(?![\\w.\\'])",
                   '@decl')
S['ax11_bycontra'] = ('Mathlib/Basic/Logic/Basic.lean',
                   "@ns=Classical>byContradiction'",
                   '@decl')
S['ax11_choice_ax'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*axiomOfChoice(?![\\w.\\'])",
                   '@decl')
S['ax11_choice_contra'] = ('Mathlib/Basic/Logic/Basic.lean',
                   "@ns=Classical>choice_of_byContradiction'",
                   '@decl')
S['ax11_decidable'] = ('core:Init/Prelude.lean',
                   '^class Decidable ',
                   '^attribute \\[implicit_reducible\\] Decidable\\.decide')
S['ax11_em'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*em(?![\\w.\\'])",
                   '@decl')
S['ax11_exists'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Exists(?![\\w.\\'])",
                   '@decl')
S['ax11_iff'] = ('core:Init/Core.lean',
                   '^structure Iff ',
                   '^@\\[inherit_doc\\] infix:20 " <-> "')
S['ax11_notnot'] = ('Mathlib/Data/Set/Basic.lean',
                   '@ns=Set>not_notMem',
                   '@decl')
S['ax11_propext_core'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*propext(?![\\w.\\'])",
                   '@decl')
S['ax12_addsemigroup'] = ('Mathlib/Algebra/Group/Semigroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+AddSemigroup(?![\\w.\\'])",
                   '@decl')
S['ax12_addzero'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+AddZeroClass(?![\\w.\\'])",
                   '@decl')
S['ax12_bracket'] = ('Mathlib/Algebra/Notation/Bracket.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Bracket(?![\\w.\\'])",
                   '@decl')
S['ax12_commsemigroup'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+CommMonoid(?![\\w.\\'])",
                   '@decl')
S['ax12_equiv'] = ('Mathlib/Data/Seq/Computation.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Equiv(?![\\w.\\'])",
                   '@decl')
S['ax12_existsunique'] = ('Mathlib/Basic/ExistsUnique.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ExistsUnique(?![\\w.\\'])",
                   '@decl')
S['ax12_iswellfounded'] = ('Mathlib/Order/RelClasses.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsWellFounded(?![\\w.\\'])",
                   '@decl')
S['ax12_latticehom'] = ('Mathlib/Order/Hom/Lattice.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LatticeHom(?![\\w.\\'])",
                   '@decl')
S['ax12_mulone'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MulOneClass(?![\\w.\\'])",
                   '@decl')
S['ax12_orderhom'] = ('Mathlib/Order/Hom/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+OrderHom(?![\\w.\\'])",
                   '@decl')
S['ax12_semigroup'] = ('Mathlib/Algebra/Group/Semigroup.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Semigroup(?![\\w.\\'])",
                   '@decl')
S['ax12_setlike'] = ('Mathlib/Basic/SetLike/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+SetLike(?![\\w.\\'])",
                   '@decl')
S['ax12_subgroup'] = ('Mathlib/Algebra/Group/Subgroup/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Subgroup(?![\\w.\\'])",
                   '@decl')
S['ax12_submodule'] = ('Mathlib/Algebra/Module/Submodule/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Submodule(?![\\w.\\'])",
                   '@decl')
S['ax12_subring'] = ('Mathlib/Algebra/Ring/Subring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Subring(?![\\w.\\'])",
                   '@decl')
S['ax12_subsemiring'] = ('Mathlib/Algebra/Ring/Subsemiring/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Subsemiring(?![\\w.\\'])",
                   '@decl')
S['ax12_wellfounded'] = ('core:Init/WF.lean',
                   '^inductive WellFounded ',
                   '@decl')
S['ax13_dihedral'] = ('Mathlib/GroupTheory/SpecificGroups/Dihedral.lean',
                   '@ns=DihedralGroup>not_commutative',
                   '@decl')
S['ax13_eilenberg'] = ('Mathlib/AlgebraicTopology/EilenbergSteenrod.lean',
                   '@ns=TopPair.HomologyPretheory>IsExtraordinaryEilenbergSteenrod',
                   '@decl')
S['ax13_es_dim'] = ('Mathlib/AlgebraicTopology/EilenbergSteenrod.lean',
                   '^class HasDimensionAxiom ',
                   '@decl')
S['ax13_es_pretheory'] = ('Mathlib/AlgebraicTopology/EilenbergSteenrod.lean',
                   '^structure HomologyPretheory$',
                   '^namespace HomologyPretheory$')
S['ax13_fieldaxiom'] = ('Mathlib/ModelTheory/Algebra/Field/Basic.lean',
                   '@ns=FirstOrder.Field>FieldAxiom',
                   '@decl')
S['ax13_homogeneous'] = ('Mathlib/RingTheory/GradedAlgebra/Homogeneous/Ideal.lean',
                   '^abbrev Ideal\\.IsHomogeneous ',
                   '@decl')
