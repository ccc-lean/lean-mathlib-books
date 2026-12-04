# -*- coding: utf-8 -*-
"""《linalg》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['adjugate'] = ('Mathlib/LinearAlgebra/Matrix/Adjugate.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+adjugate(?![\\w.\\'])",
                   '@decl')
S['basis'] = ('Mathlib/LinearAlgebra/Basis/Defs.lean',
                   '@ns=Module>Basis',
                   '@decl')
S['charpoly'] = ('Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean',
                   '@ns=Matrix>charpoly',
                   '@decl')
S['det'] = ('Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean',
                   '@ns=Matrix>det',
                   '@decl')
S['det_mul'] = ('Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean',
                   '@ns=Matrix>det_mul',
                   '@decl')
S['dual'] = ('Mathlib/LinearAlgebra/Dual/Defs.lean',
                   '@ns=Module>Dual',
                   '@decl')
S['eigenspace'] = ('Mathlib/LinearAlgebra/Eigenspace/Basic.lean',
                   '@ns=Module.End>eigenspace',
                   '@decl')
S['exterior'] = ('Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+ExteriorAlgebra(?![\\w.\\'])",
                   '@decl')
S['finrank'] = ('Mathlib/LinearAlgebra/Dimension/Finrank.lean',
                   '@ns=Module>finrank',
                   '@decl')
S['gram_schmidt'] = ('Mathlib/Analysis/InnerProductSpace/GramSchmidtOrtho.lean',
                   '@ns=InnerProductSpace>gramSchmidt',
                   '@decl')
S['inner_self'] = ('Mathlib/Analysis/InnerProductSpace/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+inner_self_eq_norm_sq(?![\\w.\\'])",
                   '@decl')
S['inner_space'] = ('Mathlib/Analysis/InnerProductSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+InnerProductSpace(?![\\w.\\'])",
                   '@decl')
S['jordan'] = ('Mathlib/Algebra/Jordan/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+IsJordan(?![\\w.\\'])",
                   '@decl')
S['ker'] = ('Mathlib/Algebra/Module/Submodule/Ker.lean',
                   '@ns=LinearMap>ker',
                   '@decl')
S['lin_indep'] = ('Mathlib/LinearAlgebra/LinearIndependent/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LinearIndependent(?![\\w.\\'])",
                   '@decl')
S['linear_det'] = ('Mathlib/LinearAlgebra/Determinant.lean',
                   '@ns=LinearMap>det',
                   '@decl')
S['linear_equiv'] = ('Mathlib/Algebra/Module/Equiv/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LinearEquiv(?![\\w.\\'])",
                   '@decl')
S['linear_map'] = ('Mathlib/Algebra/Module/LinearMap/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+LinearMap(?![\\w.\\'])",
                   '@decl')
S['matrix'] = ('Mathlib/LinearAlgebra/Matrix/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Matrix(?![\\w.\\'])",
                   '@decl')
S['matrix_mul'] = ('Mathlib/Data/Matrix/Mul.lean',
                   '^instance \\[Fintype m\\] \\[Mul α\\] \\[AddCommMonoid α\\] :',
                   '@decl')
S['matrix_mul_apply'] = ('Mathlib/Data/Matrix/Mul.lean',
                   '@ns=Matrix>mul_apply',
                   '@decl')
S['module'] = ('Mathlib/Algebra/Module/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Module(?![\\w.\\'])",
                   '@decl')
S['norm'] = ('Mathlib/Analysis/Normed/Group/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Norm(?![\\w.\\'])",
                   '@decl')
S['range'] = ('Mathlib/Algebra/Module/Submodule/Range.lean',
                   '@ns=LinearMap>range',
                   '@decl')
S['std_basis'] = ('Mathlib/LinearAlgebra/Matrix/StdBasis.lean',
                   '@ns=Matrix>stdBasis',
                   '@decl')
S['submodule'] = ('Mathlib/Algebra/Module/Submodule/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Submodule(?![\\w.\\'])",
                   '@decl')
S['tensor'] = ('Mathlib/LinearAlgebra/TensorProduct/Projective.lean',
                   '@ns=Module>tensorProduct',
                   '@decl')
