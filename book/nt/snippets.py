# -*- coding: utf-8 -*-
"""《nt》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['arithmetic_function'] = ('Mathlib/NumberTheory/ArithmeticFunction/Defs.lean',
                   '^def ArithmeticFunction ',
                   '@decl')
S['coprime'] = ('Mathlib/Data/Nat/GCD/Basic.lean',
                   '^theorem coprime_add_self_right ',
                   '@decl')
S['crt_lt'] = ('Mathlib/Data/Nat/ChineseRemainder.lean',
                   '^theorem chineseRemainderOfList_lt_prod ',
                   '@decl')
S['crt_unique'] = ('Mathlib/Data/Nat/ChineseRemainder.lean',
                   '^theorem chineseRemainderOfList_modEq_unique ',
                   '@decl')
S['dirichlet_char'] = ('Mathlib/NumberTheory/DirichletCharacter/Basic.lean',
                   '^abbrev DirichletCharacter ',
                   '@decl')
S['euler_criterion'] = ('Mathlib/NumberTheory/LegendreSymbol/Basic.lean',
                   '^theorem euler_criterion \\{a : ZMod p\\}',
                   '@decl')
S['exists_primes'] = ('Mathlib/Data/Nat/Prime/Infinite.lean',
                   '^theorem exists_infinite_primes ',
                   '@decl')
S['factorial'] = ('Mathlib/Data/Nat/Factorial/Basic.lean',
                   '^def factorial ',
                   '@decl')
S['factorization'] = ('Mathlib/Data/Nat/Factorization/Defs.lean',
                   '^def factorization ',
                   '@decl')
S['flt'] = ('Mathlib/NumberTheory/FLT/Basic.lean',
                   '^def FermatLastTheoremWith ',
                   '@decl')
S['gcd'] = ('Mathlib/Data/Nat/GCD/Basic.lean',
                   '^theorem gcd_greatest ',
                   '@decl')
S['hensel'] = ('Mathlib/NumberTheory/Padics/Hensel.lean',
                   '^theorem hensels_lemma ',
                   '@decl')
S['legendre'] = ('Mathlib/NumberTheory/LegendreSymbol/Basic.lean',
                   '^def legendreSym ',
                   '@decl')
S['mod_eq'] = ('Mathlib/Data/Int/ModEq.lean',
                   '^def Int\\.ModEq ',
                   '@decl')
S['modular_form'] = ('Mathlib/NumberTheory/ModularForms/Basic.lean',
                   '^structure ModularForm extends',
                   '@decl')
S['padic_int'] = ('Mathlib/NumberTheory/Padics/PadicIntegers.lean',
                   '^def PadicInt : Type :=',
                   '@decl')
S['pow_card'] = ('Mathlib/FieldTheory/Finite/Basic.lean',
                   '^theorem pow_card \\(a : K\\) : a \\^ q = a',
                   '@decl')
S['prime'] = ('Mathlib/Data/Nat/Prime/Defs.lean',
                   '^def Prime ',
                   '@decl')
S['reciprocity'] = ('Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean',
                   '^theorem quadratic_reciprocity ',
                   '@decl')
S['riemann_zeta'] = ('Mathlib/NumberTheory/LSeries/RiemannZeta.lean',
                   '^def riemannZeta ',
                   '@decl')
S['zmod'] = ('Mathlib/Data/ZMod/Defs.lean',
                   '^def ZMod ',
                   '@decl')
