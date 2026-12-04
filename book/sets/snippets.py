# -*- coding: utf-8 -*-
"""《sets》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['aleph'] = ('Mathlib/SetTheory/Cardinal/Aleph.lean',
                   '^def aleph',
                   '@decl')
S['aleph0_lt_continuum'] = ('Mathlib/SetTheory/Cardinal/Continuum.lean',
                   '^theorem aleph0_lt_continuum',
                   '@decl')
S['axiom_of_choice'] = ('core:Init/Classical',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*axiomOfChoice(?![\\w.\\'])",
                   '@decl')
S['cardinal'] = ('Mathlib/SetTheory/Cardinal/Defs.lean',
                   '^def Cardinal',
                   '@decl')
S['cardinal_cantor'] = ('Mathlib/SetTheory/Cardinal/Order.lean',
                   '^theorem cantor',
                   '@decl')
S['cardinal_lift'] = ('Mathlib/SetTheory/Cardinal/Defs.lean',
                   '^def lift',
                   '@decl')
S['cardinal_mk'] = ('Mathlib/SetTheory/Cardinal/Defs.lean',
                   '^def mk',
                   '@decl')
S['class_def'] = ('Mathlib/SetTheory/ZFC/Class.lean',
                   '^def Class',
                   '@decl')
S['class_iota'] = ('Mathlib/SetTheory/ZFC/Class.lean',
                   '^def iota \\(A : ZFClass\\)',
                   '@decl')
S['class_powerset'] = ('Mathlib/SetTheory/ZFC/Class.lean',
                   '^def powerset \\(x : ZFClass\\)',
                   '@decl')
S['continuum'] = ('Mathlib/SetTheory/Cardinal/Continuum.lean',
                   '^def continuum',
                   '@decl')
S['definable'] = ('Mathlib/SetTheory/ZFC/Basic.lean',
                   '^class Definable',
                   '@decl')
S['encard'] = ('Mathlib/Data/Set/Card.lean',
                   '^noncomputable def encard',
                   '@decl')
S['inter_comm'] = ('Mathlib/Data/Set/Basic.lean',
                   '^theorem inter_comm',
                   '@decl')
S['is_least'] = ('Mathlib/Order/Bounds/Defs.lean',
                   '^def IsLeast',
                   '@decl')
S['is_well_order'] = ('Mathlib/Order/RelClasses.lean',
                   '^class IsWellOrder',
                   '@decl')
S['lattice'] = ('Mathlib/Order/Defs/Lattice.lean',
                   '^class Lattice',
                   '@decl')
S['mem_range'] = ('Mathlib/Data/Set/Operations.lean',
                   'theorem mem_range ',
                   '@decl')
S['mk_prod'] = ('Mathlib/SetTheory/Cardinal/Defs.lean',
                   '^theorem mk_prod',
                   '@decl')
S['mk_real'] = ('Mathlib/Analysis/Real/Cardinality.lean',
                   '^theorem mk_real',
                   '@decl')
S['ordinal'] = ('Mathlib/SetTheory/Ordinal/Basic.lean',
                   '^def Ordinal',
                   '@decl')
S['ordinal_wf'] = ('Mathlib/SetTheory/Ordinal/Basic.lean',
                   '^instance lt_wf',
                   '@decl')
S['partial_order'] = ('Mathlib/Order/Defs/PartialOrder.lean',
                   '^class PartialOrder',
                   '@decl')
S['quotient_ind'] = ('core:Init/Core',
                   '^protected theorem ind ',
                   '@decl')
S['quotient_sound'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*sound(?![\\w.\\'])",
                   '@decl')
S['schroeder_bernstein'] = ('Mathlib/SetTheory/Cardinal/SchroederBernstein.lean',
                   '^theorem schroeder_bernstein \\{',
                   '@decl')
S['set_compl'] = ('Mathlib/Data/Set/Defs.lean',
                   '^protected def compl',
                   '@decl')
S['set_ext'] = ('Mathlib/Data/Set/Defs.lean',
                   '^theorem ext',
                   '@decl')
S['set_image'] = ('Mathlib/Data/Set/Defs.lean',
                   '^def image',
                   '@decl')
S['set_inter'] = ('Mathlib/Data/Set/Defs.lean',
                   '^protected def inter',
                   '@decl')
S['set_prod'] = ('Mathlib/Data/Set/Operations.lean',
                   '^def prod',
                   '@decl')
S['set_range'] = ('Mathlib/Data/Set/Operations.lean',
                   '^def range \\(',
                   '@decl')
S['set_struct'] = ('Mathlib/Data/Set/Defs.lean',
                   '^structure Set ',
                   '@decl')
S['set_subset'] = ('Mathlib/Data/Set/Defs.lean',
                   '^protected def Subset',
                   '@decl')
S['set_union'] = ('Mathlib/Data/Set/Defs.lean',
                   '^protected def union',
                   '@decl')
S['setoid'] = ('core:Init/Core',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*Setoid(?![\\w.\\'])",
                   '@decl')
S['two_power_aleph0'] = ('Mathlib/SetTheory/Cardinal/Continuum.lean',
                   '^theorem two_power_aleph0',
                   '@decl')
S['union_assoc'] = ('Mathlib/Data/Set/Basic.lean',
                   '^theorem union_assoc',
                   '@decl')
S['zf_rank'] = ('Mathlib/SetTheory/ZFC/Rank.lean',
                   '^noncomputable def rank : ZFSet',
                   '@decl')
S['zfclass'] = ('Mathlib/SetTheory/ZFC/Class.lean',
                   'abbrev ZFClass',
                   '@decl')
S['zfset'] = ('Mathlib/SetTheory/ZFC/Basic.lean',
                   '^def ZFSet',
                   '@decl')
S['zorn_le'] = ('Mathlib/Order/Zorn.lean',
                   '^theorem zorn_le \\(',
                   '@decl')
S['zorn_subset'] = ('Mathlib/Order/Zorn.lean',
                   '^theorem zorn_subset \\(',
                   '@decl')
