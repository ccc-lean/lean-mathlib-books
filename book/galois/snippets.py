# -*- coding: utf-8 -*-
"""《galois》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['abs_galois_group'] = ('Mathlib/FieldTheory/AbsoluteGaloisGroup.lean',
                   '@ns=Field>absoluteGaloisGroup',
                   '@decl')
S['absolute_galois_group'] = ('Mathlib/FieldTheory/AbsoluteGaloisGroup.lean',
                   '@ns=Field>absoluteGaloisGroup',
                   '@decl')
S['alt_is_simple'] = ('Mathlib/GroupTheory/SpecificGroups/Alternating/Simple.lean',
                   '@ns=alternatingGroup>isSimpleGroup',
                   '@decl')
S['card_of_separable'] = ('Mathlib/FieldTheory/PolynomialGaloisGroup.lean',
                   '@ns=Polynomial>card_of_separable',
                   '@decl')
S['derived_series'] = ('Mathlib/GroupTheory/Solvable.lean',
                   '@ns=Subgroup>derivedSeries',
                   '@decl')
S['finite_field_splitting'] = ('Mathlib/FieldTheory/Finite/GaloisField.lean',
                   '@ns=GaloisField>isSplittingField_of_card_eq',
                   '@decl')
S['fixed_field'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IntermediateField>fixedField',
                   '@decl')
S['fixingSubgroup_fixedField'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IntermediateField>fixingSubgroup_fixedField',
                   '@decl')
S['fixing_subgroup'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IntermediateField>fixingSubgroup',
                   '@decl')
S['gal_X_pow_sub_C_isSolvable'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+gal_X_pow_sub_C_isSolvable(?![\\w.\\'])",
                   '@decl')
S['gal_action_hom'] = ('Mathlib/FieldTheory/PolynomialGaloisGroup.lean',
                   '@ns=Polynomial.Gal>galActionHom',
                   '@decl')
S['gal_action_hom_injective'] = ('Mathlib/FieldTheory/PolynomialGaloisGroup.lean',
                   '@ns=Polynomial.Gal>galActionHom_injective',
                   '@decl')
S['gal_isSolvable_of_splits'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+gal_isSolvable_of_splits(?![\\w.\\'])",
                   '@decl')
S['gal_isSolvable_tower'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+gal_isSolvable_tower(?![\\w.\\'])",
                   '@decl')
S['galois_card'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '^theorem card_aut_eq_finrank',
                   '@decl')
S['group_is_solvable'] = ('Mathlib/GroupTheory/Solvable.lean',
                   '@ns=Group>IsSolvable',
                   '@decl')
S['infinite_fixedField_fixingSubgroup'] = ('Mathlib/FieldTheory/Galois/Infinite.lean',
                   '@ns=InfiniteGalois>fixedField_fixingSubgroup',
                   '@decl')
S['intermediate_field_equiv_closed_subgroup'] = ('Mathlib/FieldTheory/Galois/Infinite.lean',
                   '@ns=InfiniteGalois>IntermediateFieldEquivClosedSubgroup',
                   '@decl')
S['intermediate_field_equiv_subgroup'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IsGalois>intermediateFieldEquivSubgroup',
                   '@decl')
S['isGalois_iff'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isGalois_iff(?![\\w.\\'])",
                   '@decl')
S['isSolvable_gal_minpoly'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isSolvable_gal_minpoly(?![\\w.\\'])",
                   '@decl')
S['isSolvable_gal_of_irreducible'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isSolvable_gal_of_irreducible(?![\\w.\\'])",
                   '@decl')
S['isSolvable_tfae'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IsGalois>tfae',
                   '@decl')
S['is_galois_class'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsGalois(?![\\w.\\'])",
                   '@decl')
S['is_galois_group_class'] = ('Mathlib/RingTheory/IsGaloisGroup/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsGaloisGroup(?![\\w.\\'])",
                   '@decl')
S['is_separable_splitting_field'] = ('Mathlib/FieldTheory/Galois/Basic.lean',
                   '@ns=IsGalois>is_separable_splitting_field',
                   '@decl')
S['is_splitting_field'] = ('Mathlib/FieldTheory/SplittingField/IsSplittingField.lean',
                   '@ns=Polynomial>IsSplittingField',
                   '@decl')
S['kummer_cyclic'] = ('Mathlib/FieldTheory/KummerExtension.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isCyclic_of_isSplittingField_X_pow_sub_C(?![\\w.\\'])",
                   '@decl')
S['kummer_finrank'] = ('Mathlib/FieldTheory/KummerExtension.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+finrank_of_isSplittingField_X_pow_sub_C(?![\\w.\\'])",
                   '@decl')
S['kummer_galois'] = ('Mathlib/FieldTheory/KummerExtension.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+isGalois_of_isSplittingField_X_pow_sub_C(?![\\w.\\'])",
                   '@decl')
S['minpoly_aeval'] = ('Mathlib/FieldTheory/Minpoly/Basic.lean',
                   '@ns=minpoly>aeval',
                   '@decl')
S['minpoly_def'] = ('Mathlib/FieldTheory/Minpoly/Basic.lean',
                   '^noncomputable def minpoly',
                   '@decl')
S['minpoly_irreducible'] = ('Mathlib/FieldTheory/Minpoly/Basic.lean',
                   '@ns=minpoly>irreducible',
                   '@decl')
S['perm_is_solvable'] = ('Mathlib/GroupTheory/SpecificGroups/Alternating/Simple.lean',
                   '^theorem isSolvable \\{',
                   '@decl')
S['perm_not_solvable'] = ('Mathlib/GroupTheory/Solvable.lean',
                   '^theorem Equiv\\.Perm\\.not_isSolvable_fin_5',
                   '@decl')
S['perm_not_solvable_general'] = ('Mathlib/GroupTheory/Solvable.lean',
                   '^theorem Equiv\\.Perm\\.not_isSolvable \\(',
                   '@decl')
S['polynomial_gal'] = ('Mathlib/FieldTheory/PolynomialGaloisGroup.lean',
                   '@ns=Polynomial>Gal',
                   '@decl')
S['separable_def'] = ('Mathlib/FieldTheory/Separable.lean',
                   '@ns=Polynomial>separable_def',
                   '@decl')
S['solvableByRad'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+solvableByRad(?![\\w.\\'])",
                   '@decl')
S['solvableByRad_def'] = ('Mathlib/FieldTheory/AbelRuffini.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+solvableByRad(?![\\w.\\'])",
                   '@decl')
S['solvable_subgroup_quotient'] = ('Mathlib/GroupTheory/Solvable.lean',
                   '@ns=Group>isSolvable_iff_subgroup_quotient',
                   '@decl')
S['splitting_field'] = ('Mathlib/FieldTheory/SplittingField/Construction.lean',
                   '@ns=Polynomial>SplittingField',
                   '@decl')
