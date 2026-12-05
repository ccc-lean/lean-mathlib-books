# -*- coding: utf-8 -*-
"""《leanbook》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['and'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*And(?![\\w.\\'])",
                   '@decl')
S['array_get'] = ('core:Init/GetElem.lean',
                   '^  getElem \\(xs : coll\\)',
                   '@decl')
S['array_pop'] = ('core:Init/Data/Array/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*pop(?![\\w.\\'])",
                   '@decl')
S['array_push'] = ('core:Init/Data/Array/Perm',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*push(?![\\w.\\'])",
                   '@decl')
S['bijective'] = ('Mathlib/Logic/Function/Defs.lean',
                   '^def Bijective ',
                   '@decl')
S['bool'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Bool(?![\\w.\\'])",
                   '@decl')
S['char'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Char(?![\\w.\\'])",
                   '@decl')
S['classical_em'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*em(?![\\w.\\'])",
                   '@decl')
S['compile_def'] = ('Mathlib/Util/CompileInductive.lean',
                   '^elab tk:"compile_def% "',
                   '@decl')
S['compile_inductive'] = ('Mathlib/Util/CompileInductive.lean',
                   '^elab tk:"compile_inductive% "',
                   '@decl')
S['congrarg'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*congrArg(?![\\w.\\'])",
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
S['decidable_bycases'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*byCases(?![\\w.\\'])",
                   '@decl')
S['dfunlike'] = ('Mathlib/Basic/FunLike/Basic.lean',
                   '^class DFunLike ',
                   '@decl')
S['elab_basify'] = ('Mathlib/Tactic/Basify.lean',
                   '^elab "basify"',
                   '@decl')
S['elab_check'] = ('Mathlib/Tactic/Check.lean',
                   '^elab tk:"#check "',
                   '@decl')
S['elab_generalize'] = ('Mathlib/Tactic/Generalize.lean',
                   '^elab "generalize',
                   '@decl')
S['eq'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Eq(?![\\w.\\'])",
                   '@decl')
S['equiv'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^structure Equiv ',
                   '@decl')
S['equiv_inj'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^theorem coe_fn_injective ',
                   '@decl')
S['exceptt'] = ('core:Init/Control/Except',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*ExceptT(?![\\w.\\'])",
                   '@decl')
S['exists'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Exists(?![\\w.\\'])",
                   '@decl')
S['fin'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Fin(?![\\w.\\'])",
                   '@decl')
S['fin_equiv'] = ('Mathlib/Data/Fin/Basic.lean',
                   '^def equivSubtype ',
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
S['function_comp'] = ('core:Init/Prelude.lean',
                   '^@\\[inline, implicit_reducible\\] def Function\\.comp ',
                   '@decl')
S['function_injective'] = ('core:Init/Data/Function',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Injective(?![\\w.\\'])",
                   '@decl')
S['function_surjective'] = ('core:Init/Data/Function',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Surjective(?![\\w.\\'])",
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
S['id'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*id(?![\\w.\\'])",
                   '@decl')
S['id_run'] = ('core:Init/Control/Id',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*run(?![\\w.\\'])",
                   '@decl')
S['iff'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Iff(?![\\w.\\'])",
                   '@decl')
S['inhabited'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Inhabited(?![\\w.\\'])",
                   '@decl')
S['insertion_sort'] = ('Mathlib/Data/List/Sort.lean',
                   '^def insertionSort ',
                   '@decl')
S['list'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*List(?![\\w.\\'])",
                   '@decl')
S['list_append_assoc'] = ('core:Init/Data/List/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*append_assoc(?![\\w.\\'])",
                   '@decl')
S['list_count'] = ('core:Init/Data/List/Pairwise',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*count(?![\\w.\\'])",
                   '@decl')
S['list_filter'] = ('core:Init/Data/List/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*filter(?![\\w.\\'])",
                   '@decl')
S['list_filtermap'] = ('core:Init/Data/List/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*filterMap(?![\\w.\\'])",
                   '@decl')
S['list_foldr'] = ('core:Init/Data/List/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*foldr(?![\\w.\\'])",
                   '@decl')
S['list_get'] = ('core:Init/GetElem.lean',
                   '^  getElem \\(xs : coll\\)',
                   '@decl')
S['list_getI'] = ('Mathlib/Data/List/Defs.lean',
                   '^def getI ',
                   '@decl')
S['list_length_map'] = ('core:Init/Data/List/Lemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*length_map(?![\\w.\\'])",
                   '@decl')
S['list_map'] = ('core:Init/Data/List/Pairwise',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*map(?![\\w.\\'])",
                   '@decl')
S['list_map_id'] = ('core:Init/Data/List/Lemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*map_id(?![\\w.\\'])",
                   '@decl')
S['list_map_map'] = ('core:Init/Data/List/Lemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*map_map(?![\\w.\\'])",
                   '@decl')
S['list_mapm'] = ('core:Init/Data/List/Control.lean',
                   '^def mapM {m : Type u → Type v} \\[Monad m\\]',
                   '@decl')
S['list_reverse_rec'] = ('Mathlib/Data/List/Induction.lean',
                   '^def reverseRec ',
                   '@decl')
S['list_reverse_reverse'] = ('core:Init/Data/List/Lemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*reverse_reverse(?![\\w.\\'])",
                   '@decl')
S['macro_rules'] = ('Mathlib/Tactic/WithoutCDot.lean',
                   '^macro_rules',
                   '@decl')
S['monad'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Monad(?![\\w.\\'])",
                   '@decl')
S['multiset_fold'] = ('Mathlib/Data/Multiset/Fold.lean',
                   '^def fold ',
                   '@decl')
S['nat'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Nat(?![\\w.\\'])",
                   '@decl')
S['nat_pow'] = ('core:Init/Data/Nat/Coprime',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*pow(?![\\w.\\'])",
                   '@decl')
S['normnum_derive'] = ('Mathlib/Tactic/NormNum/Core.lean',
                   '^def derive {α : Q\\(Type u\\)}',
                   '@decl')
S['of_decide_eq_true'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*of_decide_eq_true(?![\\w.\\'])",
                   '@decl')
S['option'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Option(?![\\w.\\'])",
                   '@decl')
S['option_bind'] = ('core:Init/Data/Option/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*bind(?![\\w.\\'])",
                   '@decl')
S['option_issome'] = ('core:Init/Data/Option/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*isSome(?![\\w.\\'])",
                   '@decl')
S['option_orelse'] = ('core:Init/Data/Option/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*orElse(?![\\w.\\'])",
                   '@decl')
S['or'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Or(?![\\w.\\'])",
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
S['propext'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*propext(?![\\w.\\'])",
                   '@decl')
S['reverse_cons'] = ('Mathlib/Data/List/Basic.lean',
                   "^theorem reverse_cons' ",
                   '@decl')
S['sigma'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Sigma(?![\\w.\\'])",
                   '@decl')
S['sort_nil'] = ('Mathlib/Data/List/Sort.lean',
                   '^theorem insertionSort_nil ',
                   '@decl')
S['statet'] = ('core:Init/Control/State',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*StateT(?![\\w.\\'])",
                   '@decl')
S['string'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*String(?![\\w.\\'])",
                   '@decl')
S['string_length'] = ('core:Init/Data/String/Length',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*length(?![\\w.\\'])",
                   '@decl')
S['subtype'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Subtype(?![\\w.\\'])",
                   '@decl')
S['sum'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Sum(?![\\w.\\'])",
                   '@decl')
S['syntax_config'] = ('Mathlib/Tactic/ExtractGoal.lean',
                   '^syntax config ',
                   '@decl')
S['syntax_observe'] = ('Mathlib/Tactic/Observe.lean',
                   '^syntax \\(name := observe\\)',
                   '@decl')
S['tactic_ex1'] = ('Mathlib/Tactic/Basic.lean',
                   '^example : ∀ a b : Nat, a = b → b = a',
                   '@decl')
S['tactic_ex2'] = ('Mathlib/Tactic/Basic.lean',
                   '^example : ∀ a b : Nat, a = b → ∀ c, b = c → a = c',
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
S['wf_induction'] = ('core:Init/WF',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*induction(?![\\w.\\'])",
                   '@decl')
