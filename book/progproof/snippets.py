# -*- coding: utf-8 -*-
"""《progproof》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['bijective'] = ('Mathlib/Logic/Function/Defs.lean',
                   '^def Bijective ',
                   '@decl')
S['count_lt_length'] = ('Mathlib/Data/List/Count.lean',
                   '^theorem count_lt_length_iff ',
                   '@decl')
S['count_map'] = ('Mathlib/Data/List/Count.lean',
                   '^theorem count_map_of_injective ',
                   '@decl')
S['decidable'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Decidable(?![\\w.\\'])",
                   '@decl')
S['decidable_cases'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*byCases(?![\\w.\\'])",
                   '@decl')
S['dfunlike'] = ('Mathlib/Basic/FunLike/Basic.lean',
                   '^class DFunLike ',
                   '@decl')
S['equiv'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^structure Equiv ',
                   '@decl')
S['equiv_inj'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^theorem coe_fn_injective ',
                   '@decl')
S['except'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Except(?![\\w.\\'])",
                   '@decl')
S['fin'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Fin(?![\\w.\\'])",
                   '@decl')
S['fin_equiv'] = ('Mathlib/Data/Fin/Basic.lean',
                   '^def equivSubtype ',
                   '@decl')
S['fin_zero'] = ('Mathlib/Data/Fin/Basic.lean',
                   '^def finZeroElim ',
                   '@decl')
S['finset_card'] = ('Mathlib/Data/Finset/Card.lean',
                   '^def card ',
                   '@decl')
S['finset_card_empty'] = ('Mathlib/Data/Finset/Card.lean',
                   '^theorem card_empty ',
                   '@decl')
S['finset_filter'] = ('Mathlib/Data/Finset/Filter.lean',
                   '^def filter ',
                   '@decl')
S['finset_fold'] = ('Mathlib/Data/Finset/Fold.lean',
                   '^def fold ',
                   '@decl')
S['finset_image'] = ('Mathlib/Data/Finset/Image.lean',
                   '^def image ',
                   '@decl')
S['fintype_card'] = ('Mathlib/Data/Fintype/Card.lean',
                   '^def card ',
                   '@decl')
S['function_update'] = ('Mathlib/Logic/Function/Basic.lean',
                   '^def update ',
                   '@decl')
S['functor'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Functor(?![\\w.\\'])",
                   '@decl')
S['group_class'] = ('Mathlib/Algebra/Group/Defs.lean',
                   '^class Group ',
                   '@decl')
S['id_monad'] = ('core:Init/Control/Id',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Id(?![\\w.\\'])",
                   '@decl')
S['insertion_sort'] = ('Mathlib/Data/List/Sort.lean',
                   '^def insertionSort ',
                   '@decl')
S['list'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*List(?![\\w.\\'])",
                   '@decl')
S['list_getI'] = ('Mathlib/Data/List/Defs.lean',
                   '^def getI ',
                   '@decl')
S['monad'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Monad(?![\\w.\\'])",
                   '@decl')
S['multiset_fold'] = ('Mathlib/Data/Multiset/Fold.lean',
                   '^def fold ',
                   '@decl')
S['option'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Option(?![\\w.\\'])",
                   '@decl')
S['ordered_insert'] = ('Mathlib/Data/List/Sort.lean',
                   '^theorem orderedInsert_of_not_le ',
                   '@decl')
S['partial_order'] = ('Mathlib/Order/Defs/PartialOrder.lean',
                   '^class PartialOrder ',
                   '@decl')
S['prod'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Prod(?![\\w.\\'])",
                   '@decl')
S['reverse_cons'] = ('Mathlib/Data/List/Basic.lean',
                   "^theorem reverse_cons' ",
                   '@decl')
S['reverse_rec'] = ('Mathlib/Data/List/Induction.lean',
                   '^def reverseRec ',
                   '@decl')
S['sort_nil'] = ('Mathlib/Data/List/Sort.lean',
                   '^theorem insertionSort_nil ',
                   '@decl')
S['statet'] = ('core:Init/Control/State',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*StateT(?![\\w.\\'])",
                   '@decl')
S['subtype'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Subtype(?![\\w.\\'])",
                   '@decl')
S['sum'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Sum(?![\\w.\\'])",
                   '@decl')
S['tactic_example'] = ('Mathlib/Tactic/Basic.lean',
                   '^example : ∀ a b : Nat, a = b → b = a',
                   '@decl')
S['tactic_example2'] = ('Mathlib/Tactic/Basic.lean',
                   '^example : ∀ a b : Nat, a = b → ∀ c, b = c → a = c',
                   '@decl')
S['update_apply'] = ('Mathlib/Logic/Function/Basic.lean',
                   '^theorem update_apply \\{β : Sort\\*\\}',
                   '@decl')
S['vector_last'] = ('Mathlib/Data/Vector/Basic.lean',
                   '^def last ',
                   '@decl')
S['vector_reverse'] = ('Mathlib/Data/Vector/Basic.lean',
                   '^def reverse ',
                   '@decl')
S['wf_fix'] = ('core:Init/WF.lean',
                   '^noncomputable def fix ',
                   '@decl')
