# -*- coding: utf-8 -*-
"""《toc》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['ack'] = ('Mathlib/Computability/Ackermann.lean',
                   '^def ack : ℕ → ℕ → ℕ',
                   '@decl')
S['ack_three'] = ('Mathlib/Computability/Ackermann.lean',
                   '^theorem ack_three ',
                   '@decl')
S['cfg'] = ('Mathlib/Computability/ContextFreeGrammar.lean',
                   '^structure ContextFreeGrammar ',
                   '@decl')
S['cfg_generates'] = ('Mathlib/Computability/ContextFreeGrammar.lean',
                   '^def Generates ',
                   '@decl')
S['cfg_language'] = ('Mathlib/Computability/ContextFreeGrammar.lean',
                   '^def language ',
                   '@decl')
S['computable_iff'] = ('Mathlib/Computability/RE.lean',
                   '^theorem computable_iff \\{p : α → Prop\\}',
                   '@decl')
S['computable_pred'] = ('Mathlib/Computability/RE.lean',
                   '^def ComputablePred ',
                   '@decl')
S['dfa'] = ('Mathlib/Computability/DFA.lean',
                   '^structure DFA ',
                   '@decl')
S['dfa_accepts'] = ('Mathlib/Computability/DFA.lean',
                   '^theorem mem_accepts ',
                   '@decl')
S['dfa_compl'] = ('Mathlib/Computability/DFA.lean',
                   '^theorem accepts_compl ',
                   '@decl')
S['dfa_eval'] = ('Mathlib/Computability/DFA.lean',
                   '^def eval : List α → σ',
                   '@decl')
S['dfa_pumping'] = ('Mathlib/Computability/DFA.lean',
                   '^theorem pumping_lemma ',
                   '@decl')
S['dfa_union'] = ('Mathlib/Computability/DFA.lean',
                   '^theorem accepts_union ',
                   '@decl')
S['encoding'] = ('Mathlib/Computability/Encoding.lean',
                   '^structure Encoding ',
                   '@decl')
S['epsnfa'] = ('Mathlib/Computability/EpsilonNFA.lean',
                   '^structure εNFA ',
                   '@decl')
S['halting'] = ('Mathlib/Computability/Halting.lean',
                   '^theorem halting_problem ',
                   '@decl')
S['is_context_free'] = ('Mathlib/Computability/ContextFreeGrammar.lean',
                   '^def Language\\.IsContextFree ',
                   '@decl')
S['is_regular'] = ('Mathlib/Computability/DFA.lean',
                   '^def IsRegular ',
                   '@decl')
S['language'] = ('Mathlib/Computability/Language.lean',
                   '^def Language ',
                   '@decl')
S['language_kstar'] = ('Mathlib/Computability/Language.lean',
                   '^theorem mem_kstar ',
                   '@decl')
S['language_mul'] = ('Mathlib/Computability/Language.lean',
                   '^theorem mem_mul ',
                   '@decl')
S['left_quotient'] = ('Mathlib/Computability/MyhillNerode.lean',
                   '^def leftQuotient ',
                   '@decl')
S['manyone'] = ('Mathlib/Computability/Reduce.lean',
                   '^def ManyOneReducible ',
                   '@decl')
S['mn_toDFA'] = ('Mathlib/Computability/MyhillNerode.lean',
                   '^def toDFA : DFA α \\(Set.range L.leftQuotient\\)',
                   '@decl')
S['nfa'] = ('Mathlib/Computability/NFA.lean',
                   '^structure NFA ',
                   '@decl')
S['nfa_toDFA'] = ('Mathlib/Computability/NFA.lean',
                   '^def toDFA : DFA α \\(Set σ\\)',
                   '@decl')
S['nfa_toDFA_correct'] = ('Mathlib/Computability/NFA.lean',
                   '^theorem toDFA_correct ',
                   '@decl')
S['not_primrec_ack'] = ('Mathlib/Computability/Ackermann.lean',
                   '^theorem not_nat_primrec_ack_self ',
                   '@decl')
S['partrec'] = ('Mathlib/Computability/Partrec.lean',
                   '^def Partrec ',
                   '@decl')
S['re_pred'] = ('Mathlib/Computability/RE.lean',
                   '^def REPred ',
                   '@decl')
S['regex'] = ('Mathlib/Computability/RegularExpressions.lean',
                   '^inductive RegularExpression ',
                   '@decl')
S['regex_matches'] = ('Mathlib/Computability/RegularExpressions.lean',
                   "^def matches' ",
                   '@decl')
S['regex_rmatch'] = ('Mathlib/Computability/RegularExpressions.lean',
                   "^theorem rmatch_iff_matches' ",
                   '@decl')
S['rice'] = ('Mathlib/Computability/Halting.lean',
                   '^theorem rice ',
                   '@decl')
S['tm_eval'] = ('Mathlib/Computability/TuringMachine/PostTuringMachine.lean',
                   '^def eval \\(M : Machine Γ Λ\\)',
                   '@decl')
S['tm_machine'] = ('Mathlib/Computability/TuringMachine/PostTuringMachine.lean',
                   '^def Machine ',
                   '@decl')
S['tm_stmt'] = ('Mathlib/Computability/TuringMachine/StackTuringMachine.lean',
                   '^inductive Stmt$',
                   '@decl')
S['turing_degree'] = ('Mathlib/Computability/TuringDegree.lean',
                   '^abbrev TuringDegree',
                   '@decl')
