# -*- coding: utf-8 -*-
"""《geometry》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['abs_complex'] = ('Mathlib/Analysis/Complex/Norm.lean',
                   '^theorem abs_re_le_norm',
                   '@decl')
S['affine'] = ('Mathlib/Topology/Homotopy/Affine.lean',
                   '^def affine \\(f g : C\\(X, E\\)\\)',
                   '@decl')
S['affine_equiv'] = ('Mathlib/LinearAlgebra/AffineSpace/AffineEquiv.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+AffineEquiv(?![\\w.\\'])",
                   '@decl')
S['affine_map'] = ('Mathlib/LinearAlgebra/AffineSpace/AffineMap.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+AffineMap(?![\\w.\\'])",
                   '@decl')
S['angle'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/Affine.lean',
                   '@ns=EuclideanGeometry>angle',
                   '@decl')
S['complex'] = ('Mathlib/Basic/Complex/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Complex(?![\\w.\\'])",
                   '@decl')
S['complex_norm'] = ('Mathlib/Analysis/Complex/Norm.lean',
                   '^lemma normSq_eq_norm_sq',
                   '@decl')
S['cross'] = ('Mathlib/LinearAlgebra/CrossProduct.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+crossProduct(?![\\w.\\'])",
                   '@decl')
S['det'] = ('Mathlib/LinearAlgebra/Matrix/Determinant/Basic.lean',
                   '@ns=Matrix>det',
                   '@decl')
S['dot'] = ('Mathlib/Data/Matrix/Mul.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+dotProduct(?![\\w.\\'])",
                   '@decl')
S['euclidean'] = ('Mathlib/Analysis/InnerProductSpace/PiL2.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+EuclideanSpace(?![\\w.\\'])",
                   '@decl')
S['inner'] = ('Mathlib/Analysis/InnerProductSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Inner(?![\\w.\\'])",
                   '@decl')
S['inv'] = ('core:Init/Data/Rat/Basic',
                   "^\\s*(?:@\\[[^\\]]*\\]\\s*)?(?:protected\\s+|private\\s+|noncomputable\\s+|partial\\s+|unsafe\\s+|scoped\\s+|nonrec\\s+)*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+(?:[A-Za-z_][A-Za-z0-9_\\']*\\.)*inv(?![\\w.\\'])",
                   '@decl')
S['isometry'] = ('Mathlib/Analysis/Normed/Ring/Lemmas.lean',
                   '^lemma RingHom\\.isometry',
                   '@decl')
S['matrix'] = ('Mathlib/LinearAlgebra/Matrix/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Matrix(?![\\w.\\'])",
                   '@decl')
S['metric'] = ('Mathlib/Topology/MetricSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MetricSpace(?![\\w.\\'])",
                   '@decl')
S['norm'] = ('Mathlib/Algebra/QuadraticAlgebra/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+norm(?![\\w.\\'])",
                   '@decl')
S['pi'] = ('Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean',
                   '@ns=Real>pi',
                   '@decl')
S['projective'] = ('Mathlib/Algebra/Module/Projective.lean',
                   '^class Module\\.Projective',
                   '@decl')
S['real'] = ('Mathlib/Basic/Real/Basic.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Real(?![\\w.\\'])",
                   '@decl')
S['sphere'] = ('Mathlib/Geometry/Euclidean/Sphere/Basic.lean',
                   '@ns=EuclideanGeometry>Sphere',
                   '@decl')
S['sq_sqrt'] = ('Mathlib/Analysis/Real/Sqrt.lean',
                   '@ns=Real>sq_sqrt',
                   '@decl')
S['sqrt'] = ('Mathlib/Analysis/Real/Sqrt.lean',
                   '@ns=Real>sqrt',
                   '@decl')
S['vector3'] = ('Mathlib/Data/Vector3.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+Vector3(?![\\w.\\'])",
                   '@decl')
