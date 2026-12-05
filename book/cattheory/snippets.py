# -*- coding: utf-8 -*-
"""《cattheory》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['abelian'] = ('Mathlib/CategoryTheory/Abelian/Basic.lean',
                   '^class Abelian ',
                   '@decl')
S['add_equiv'] = ('Mathlib/CategoryTheory/Preadditive/Basic.lean',
                   '^def addEquiv ',
                   '@decl')
S['adjunction'] = ('Mathlib/CategoryTheory/Adjunction/Basic.lean',
                   '^structure Adjunction ',
                   '@decl')
S['adjunction_hom_equiv'] = ('Mathlib/CategoryTheory/Adjunction/Basic.lean',
                   '^def homEquiv ',
                   '@decl')
S['braided'] = ('Mathlib/CategoryTheory/Monoidal/Braided/Basic.lean',
                   '^class BraidedCategory ',
                   '@decl')
S['cat'] = ('Mathlib/CategoryTheory/Category/Cat.lean',
                   '^def Cat ',
                   '@decl')
S['cat_hom'] = ('Mathlib/CategoryTheory/Category/Cat.lean',
                   '^structure Hom ',
                   '@decl')
S['category'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '^class Category ',
                   '@decl')
S['category_struct'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '^class CategoryStruct ',
                   '@decl')
S['closed_curry'] = ('Mathlib/CategoryTheory/Monoidal/Closed/Basic.lean',
                   '^def curry ',
                   '@decl')
S['closed_uncurry'] = ('Mathlib/CategoryTheory/Monoidal/Closed/Basic.lean',
                   '^def uncurry ',
                   '@decl')
S['comma'] = ('Mathlib/CategoryTheory/Comma/Basic.lean',
                   '^structure Comma ',
                   '@decl')
S['comma_category'] = ('Mathlib/CategoryTheory/Comma/Basic.lean',
                   '^instance commaCategory ',
                   '@decl')
S['comma_morphism'] = ('Mathlib/CategoryTheory/Comma/Basic.lean',
                   '^structure CommaMorphism ',
                   '@decl')
S['comp_map'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '^theorem comp_map ',
                   '@decl')
S['concrete_category'] = ('Mathlib/CategoryTheory/ConcreteCategory/Basic.lean',
                   '^class ConcreteCategory ',
                   '@decl')
S['concrete_hom_equiv'] = ('Mathlib/CategoryTheory/ConcreteCategory/Basic.lean',
                   '^def homEquiv ',
                   '@decl')
S['concrete_to_type'] = ('Mathlib/CategoryTheory/ConcreteCategory/Basic.lean',
                   '^abbrev ToType ',
                   '@decl')
S['const'] = ('Mathlib/CategoryTheory/Functor/Const.lean',
                   '^def const ',
                   '@decl')
S['coyoneda'] = ('Mathlib/CategoryTheory/Yoneda.lean',
                   '^abbrev coyoneda ',
                   '@decl')
S['curry'] = ('Mathlib/CategoryTheory/Functor/Currying.lean',
                   '^def curry ',
                   '@decl')
S['discrete'] = ('Mathlib/CategoryTheory/Discrete/Basic.lean',
                   '^structure Discrete \\(α',
                   '@decl')
S['discrete_category'] = ('Mathlib/CategoryTheory/Discrete/Basic.lean',
                   '^instance discreteCategory ',
                   '@decl')
S['discrete_functor'] = ('Mathlib/CategoryTheory/Discrete/Basic.lean',
                   '^def functor ',
                   '@decl')
S['elements'] = ('Mathlib/CategoryTheory/Elements.lean',
                   '^structure Functor\\.Elements ',
                   '@decl')
S['epi'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '^class Epi ',
                   '@decl')
S['equivalence'] = ('Mathlib/CategoryTheory/Equivalence.lean',
                   '^structure Equivalence ',
                   '@decl')
S['equivalence_mk'] = ('Mathlib/CategoryTheory/Equivalence.lean',
                   '^protected def mk ',
                   '@decl')
S['ess_image'] = ('Mathlib/CategoryTheory/EssentialImage.lean',
                   '^def essImage ',
                   '@decl')
S['fully_faithful'] = ('Mathlib/CategoryTheory/Functor/FullyFaithful.lean',
                   '^structure FullyFaithful ',
                   '@decl')
S['functor'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '^structure Functor ',
                   '@decl')
S['functor_category'] = ('Mathlib/CategoryTheory/Functor/Category.lean',
                   '^instance Functor\\.category ',
                   '@decl')
S['functor_comp'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '^def comp ',
                   '@decl')
S['functor_id'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '^protected def id : C ⥤ C',
                   '@decl')
S['galois_adjunction'] = ('Mathlib/CategoryTheory/Category/GaloisConnection.lean',
                   '^def GaloisConnection\\.adjunction ',
                   '@decl')
S['grothendieck'] = ('Mathlib/CategoryTheory/Grothendieck.lean',
                   '^structure Grothendieck ',
                   '@decl')
S['groupoid'] = ('Mathlib/CategoryTheory/Groupoid.lean',
                   '^class Groupoid ',
                   '@decl')
S['has_colimit'] = ('Mathlib/CategoryTheory/Limits/HasLimits.lean',
                   '^class HasColimit ',
                   '@decl')
S['has_limit'] = ('Mathlib/CategoryTheory/Limits/HasLimits.lean',
                   '^class HasLimit ',
                   '@decl')
S['id_map'] = ('Mathlib/CategoryTheory/Functor/Basic.lean',
                   '^theorem id_map ',
                   '@decl')
S['internal_hom'] = ('Mathlib/CategoryTheory/Monoidal/Closed/Basic.lean',
                   '^def internalHom ',
                   '@decl')
S['is_colimit'] = ('Mathlib/CategoryTheory/Limits/IsLimit.lean',
                   '^structure IsColimit ',
                   '@decl')
S['is_limit'] = ('Mathlib/CategoryTheory/Limits/IsLimit.lean',
                   '^structure IsLimit ',
                   '@decl')
S['iso'] = ('Mathlib/CategoryTheory/Iso.lean',
                   '^structure Iso ',
                   '@decl')
S['iso_symm'] = ('Mathlib/CategoryTheory/Iso.lean',
                   '^def symm ',
                   '@decl')
S['iso_trans'] = ('Mathlib/CategoryTheory/Iso.lean',
                   '^def trans ',
                   '@decl')
S['left_triangle'] = ('Mathlib/CategoryTheory/Adjunction/Basic.lean',
                   '^theorem left_triangle ',
                   '@decl')
S['mono'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '^class Mono ',
                   '@decl')
S['monoidal'] = ('Mathlib/CategoryTheory/Monoidal/Category.lean',
                   '^class MonoidalCategory ',
                   '@decl')
S['monoidal_closed'] = ('Mathlib/CategoryTheory/Monoidal/Closed/Basic.lean',
                   '^class MonoidalClosed ',
                   '@decl')
S['monoidal_struct'] = ('Mathlib/CategoryTheory/Monoidal/Category.lean',
                   '^class MonoidalCategoryStruct ',
                   '@decl')
S['nattrans'] = ('Mathlib/CategoryTheory/NatTrans.lean',
                   '^structure NatTrans ',
                   '@decl')
S['nattrans_congr'] = ('Mathlib/CategoryTheory/NatTrans.lean',
                   '^theorem congr_app ',
                   '@decl')
S['nattrans_id'] = ('Mathlib/CategoryTheory/NatTrans.lean',
                   '^protected def id \\(F : C ⥤ D\\) : NatTrans F F',
                   '@decl')
S['nattrans_vcomp'] = ('Mathlib/CategoryTheory/NatTrans.lean',
                   '^def vcomp ',
                   '@decl')
S['op_comp'] = ('Mathlib/CategoryTheory/Opposites.lean',
                   '^theorem op_comp \\{X Y Z : C\\}',
                   '@decl')
S['op_id'] = ('Mathlib/CategoryTheory/Opposites.lean',
                   '^theorem op_id \\{X : C\\} : ',
                   '@decl')
S['opposite'] = ('Mathlib/CategoryTheory/Opposites.lean',
                   '^instance Category\\.opposite ',
                   '@decl')
S['pentagon'] = ('Mathlib/CategoryTheory/Monoidal/Category.lean',
                   '^def Pentagon',
                   '@decl')
S['preadditive'] = ('Mathlib/CategoryTheory/Preadditive/Basic.lean',
                   '^class Preadditive ',
                   '@decl')
S['preorder_hom'] = ('Mathlib/CategoryTheory/Category/Preorder.lean',
                   '^def homOfLE ',
                   '@decl')
S['quiver'] = ('Mathlib/Combinatorics/Quiver/Basic.lean',
                   '^class Quiver ',
                   '@decl')
S['relcat'] = ('Mathlib/CategoryTheory/Category/RelCat.lean',
                   '^def RelCat ',
                   '@decl')
S['representable_by'] = ('Mathlib/CategoryTheory/Yoneda.lean',
                   '^structure RepresentableBy ',
                   '@decl')
S['right_triangle'] = ('Mathlib/CategoryTheory/Adjunction/Basic.lean',
                   '^theorem right_triangle ',
                   '@decl')
S['split_epi'] = ('Mathlib/CategoryTheory/EpiMono.lean',
                   '^structure SplitEpi ',
                   '@decl')
S['split_mono'] = ('Mathlib/CategoryTheory/EpiMono.lean',
                   '^structure SplitMono ',
                   '@decl')
S['types_category'] = ('Mathlib/CategoryTheory/Types/Basic.lean',
                   '^instance CategoryTheory\\.types ',
                   '@decl')
S['ulift_functor'] = ('Mathlib/CategoryTheory/Category/ULift.lean',
                   '^def ULift\\.upFunctor',
                   '@decl')
S['uncurry'] = ('Mathlib/CategoryTheory/Functor/Currying.lean',
                   '^def uncurry ',
                   '@decl')
S['yang_baxter'] = ('Mathlib/CategoryTheory/Monoidal/Braided/Basic.lean',
                   '^theorem yang_baxter ',
                   '@decl')
S['yoneda'] = ('Mathlib/CategoryTheory/Yoneda.lean',
                   '^def yoneda ',
                   '@decl')
S['yoneda_lemma'] = ('Mathlib/CategoryTheory/Yoneda.lean',
                   '^def yonedaLemma ',
                   '@decl')
