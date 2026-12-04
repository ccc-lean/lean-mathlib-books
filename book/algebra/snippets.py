# -*- coding: utf-8 -*-
"""《algebra》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['category'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '^class Category ',
                   '@decl')
S['category_struct'] = ('Mathlib/CategoryTheory/Category/Basic.lean',
                   '^class CategoryStruct',
                   '@decl')
S['commgroup'] = ('Mathlib/Algebra/Group/Defs.lean',
                   '^class CommGroup',
                   '@decl')
S['commmonoid'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   '^class CommMonoid',
                   '@decl')
S['commring'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   '^class CommRing',
                   '@decl')
S['field'] = ('Mathlib/Algebra/Field/Defs.lean',
                   '^class Field ',
                   '@decl')
S['group'] = ('Mathlib/Algebra/Group/Defs.lean',
                   '^class Group ',
                   '@decl')
S['ideal'] = ('Mathlib/RingTheory/Ideal/Defs.lean',
                   '^abbrev Ideal',
                   '@decl')
S['is_domain'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   '^class IsDomain',
                   '@decl')
S['is_galois'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   'class IsGalois',
                   '@decl')
S['monoid'] = ('Mathlib/Algebra/Group/Monoid.lean',
                   '^class Monoid ',
                   '@decl')
S['monoid_hom'] = ('Mathlib/Algebra/Group/Hom/Defs.lean',
                   '^structure MonoidHom',
                   '@decl')
S['mul_action'] = ('Mathlib/Algebra/Group/Action/Defs.lean',
                   '^class MulAction',
                   '@decl')
S['perm'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^abbrev Equiv\\.Perm',
                   '@decl')
S['polynomial'] = ('Mathlib/Algebra/Polynomial/Basic.lean',
                   '^abbrev Polynomial',
                   '@decl')
S['quotient_group'] = ('Mathlib/GroupTheory/QuotientGroup/Defs.lean',
                   '^instance Quotient\\.group',
                   '@decl')
S['ring'] = ('Mathlib/Algebra/Ring/Defs.lean',
                   '^class Ring ',
                   '@decl')
S['ring_hom'] = ('Mathlib/Algebra/Ring/Hom/Defs.lean',
                   '^structure RingHom',
                   '@decl')
S['semigroup'] = ('Mathlib/Algebra/Group/Semigroup.lean',
                   '^class Semigroup',
                   '@decl')
S['smul'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*SMul(?![\\w.\\'])",
                   '@decl')
S['subgroup'] = ('Mathlib/Algebra/Group/Subgroup/Defs.lean',
                   '^structure Subgroup ',
                   '@decl')
S['subgroup_class'] = ('Mathlib/Algebra/Group/Subgroup/Defs.lean',
                   '^class SubgroupClass',
                   '@decl')
S['sylow'] = ('Mathlib/GroupTheory/Sylow.lean',
                   '^structure Sylow',
                   '@decl')
S['ufd'] = ('Mathlib/RingTheory/UniqueFactorizationDomain/Defs.lean',
                   '^class UniqueFactorizationMonoid',
                   '@decl')
