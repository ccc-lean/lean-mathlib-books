# -*- coding: utf-8 -*-
"""《logic》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['and_assoc'] = ('core:Init/SimpLemmas',
                   '^theorem and_assoc',
                   '@decl')
S['and_comm'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*and_comm(?![\\w.\\'])",
                   '@decl')
S['and_def'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*And(?![\\w.\\'])",
                   '@decl')
S['bounded_formula'] = ('Mathlib/ModelTheory/Syntax.lean',
                   '^inductive BoundedFormula',
                   '@decl')
S['by_contradiction'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*byContradiction(?![\\w.\\'])",
                   '@decl')
S['decode_eq_some'] = ('Mathlib/Logic/Encodable/Basic.lean',
                   '^theorem decode₂_eq_some',
                   '@decl')
S['em'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*em(?![\\w.\\'])",
                   '@decl')
S['encodable'] = ('Mathlib/Logic/Encodable/Basic.lean',
                   '^class Encodable',
                   '@decl')
S['encode_inj'] = ('Mathlib/Logic/Encodable/Basic.lean',
                   '^theorem encode_inj \\[',
                   '@decl')
S['equiv_defs'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^structure Equiv',
                   '@decl')
S['equiv_symm'] = ('Mathlib/Logic/Equiv/Defs.lean',
                   '^def symmEquiv',
                   '@decl')
S['exists_or_forall_not'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*exists_or_forall_not(?![\\w.\\'])",
                   '@decl')
S['false_iff'] = ('core:Init/SimpLemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*false_iff(?![\\w.\\'])",
                   '@decl')
S['forall_or_exists_not'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*forall_or_exists_not(?![\\w.\\'])",
                   '@decl')
S['formula'] = ('Mathlib/ModelTheory/Syntax.lean',
                   '^abbrev Formula',
                   '@decl')
S['function_id'] = ('core:Init/Prelude',
                   'def id \\{α',
                   '@decl')
S['iff_comm'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*iff_comm(?![\\w.\\'])",
                   '@decl')
S['iff_def'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*iff_def(?![\\w.\\'])",
                   '@decl')
S['iff_not_self'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*iff_not_self(?![\\w.\\'])",
                   '@decl')
S['imp_iff_left_iff'] = ('core:Init/Classical',
                   'theorem imp_iff_left_iff',
                   '@decl')
S['is_finitely_satisfiable'] = ('Mathlib/ModelTheory/Satisfiability.lean',
                   '^theorem IsSatisfiable\\.isFinitelySatisfiable',
                   '@decl')
S['is_satisfiable'] = ('Mathlib/ModelTheory/Satisfiability.lean',
                   '^def IsSatisfiable',
                   '@decl')
S['is_satisfiable_mono'] = ('Mathlib/ModelTheory/Satisfiability.lean',
                   '^theorem IsSatisfiable\\.mono',
                   '@decl')
S['language'] = ('Mathlib/ModelTheory/Basic.lean',
                   '^structure Language',
                   '@decl')
S['nat_induction'] = ('core:Init/Data/Nat/Basic',
                   '^protected abbrev recAux',
                   '@decl')
S['nat_strong_rec'] = ('core:Init/WF',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*strongRecOn(?![\\w.\\'])",
                   '@decl')
S['not_and_iff_not_or_not'] = ('core:Init/Classical',
                   '^theorem not_and_iff_not_or_not',
                   '@decl')
S['not_exists_not'] = ('core:Init/Classical',
                   '^theorem not_exists_not',
                   '@decl')
S['not_forall_not'] = ('core:Init/Classical',
                   '^theorem not_forall_not',
                   '@decl')
S['not_imp_comm'] = ('core:Init/PropLemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*not_imp_comm(?![\\w.\\'])",
                   '@decl')
S['not_imp_iff_and_not'] = ('core:Init/Classical',
                   '^theorem not_imp_iff_and_not',
                   '@decl')
S['not_not_intro'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*not_not_intro(?![\\w.\\'])",
                   '@decl')
S['not_or'] = ('core:Init/PropLemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*not_or(?![\\w.\\'])",
                   '@decl')
S['or_def'] = ('core:Init/Prelude',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Or(?![\\w.\\'])",
                   '@decl')
S['or_iff_not_imp_left'] = ('core:Init/Classical',
                   '^theorem or_iff_not_imp_left',
                   '@decl')
S['partrec'] = ('Mathlib/Computability/Partrec.lean',
                   '^def Partrec \\{',
                   '@decl')
S['proof_irrel'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*proof_irrel(?![\\w.\\'])",
                   '@decl')
S['prop_complete'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*propComplete(?![\\w.\\'])",
                   '@decl')
S['propext'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*propext(?![\\w.\\'])",
                   '@decl')
S['realize'] = ('Mathlib/ModelTheory/Semantics.lean',
                   '^nonrec def Realize \\(φ : L\\.Formula',
                   '@decl')
S['refl_trans_gen'] = ('Mathlib/Logic/Relation.lean',
                   '^inductive ReflTransGen',
                   '@decl')
S['sentence_realize'] = ('Mathlib/ModelTheory/Semantics.lean',
                   '^nonrec def Sentence\\.Realize',
                   '@decl')
S['skolem'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*skolem(?![\\w.\\'])",
                   '@decl')
S['subsingleton'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Subsingleton(?![\\w.\\'])",
                   '@decl')
S['theory_model_iff'] = ('Mathlib/ModelTheory/Semantics.lean',
                   '^theorem Theory\\.model_iff',
                   '@decl')
S['true_iff'] = ('core:Init/SimpLemmas',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*true_iff(?![\\w.\\'])",
                   '@decl')
S['ultraproduct'] = ('Mathlib/ModelTheory/Ultraproducts.lean',
                   '^instance «structure» : L\\.Structure',
                   '@decl')
S['well_founded'] = ('core:Init/WF',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*WellFounded(?![\\w.\\'])",
                   '@decl')
S['wf_induction'] = ('core:Init/WF',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*induction(?![\\w.\\'])",
                   '@decl')
