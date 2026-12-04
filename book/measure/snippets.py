# -*- coding: utf-8 -*-
"""《measure》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['ae'] = ('Mathlib/MeasureTheory/OuterMeasure/AE.lean',
                   '@ns=MeasureTheory>ae',
                   '@decl')
S['caratheodory'] = ('Mathlib/MeasureTheory/OuterMeasure/Caratheodory.lean',
                   "^theorem isCaratheodory_iff_le'",
                   '@decl')
S['dominated'] = ('Mathlib/MeasureTheory/Integral/Lebesgue/DominatedConvergence.lean',
                   '^theorem tendsto_lintegral_of_dominated_convergence ',
                   '@decl')
S['eventually'] = ('Mathlib/Order/Filter/Defs.lean',
                   '@ns=Filter>Eventually',
                   '@decl')
S['integral'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral',
                   '@decl')
S['integral_const'] = ('Mathlib/MeasureTheory/Integral/Bochner/Basic.lean',
                   '@ns=MeasureTheory>integral_const_mul',
                   '@decl')
S['integral_swap'] = ('Mathlib/MeasureTheory/Integral/Prod.lean',
                   '^theorem integral_integral_swap ',
                   '@decl')
S['lp'] = ('Mathlib/Analysis/Normed/Lp/lpSpace.lean',
                   '^def Memℓp',
                   '@decl')
S['map_apply'] = ('Mathlib/MeasureTheory/Measure/Map.lean',
                   '@ns=MeasureTheory.Measure>map_apply',
                   '@decl')
S['measurable_set'] = ('Mathlib/MeasureTheory/MeasurableSpace/Defs.lean',
                   "^\\s*(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\\s+MeasurableSet(?![\\w.\\'])",
                   '@decl')
S['measurable_space'] = ('Mathlib/MeasureTheory/MeasurableSpace/Defs.lean',
                   '^@\\[class, wikidata Q3058218\\] structure MeasurableSpace',
                   '@decl')
S['measure'] = ('Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean',
                   '@ns=MeasureTheory>Measure',
                   '@decl')
S['monotone_conv'] = ('Mathlib/MeasureTheory/Integral/Lebesgue/Add.lean',
                   '^theorem lintegral_iSup ',
                   '@decl')
S['outer_measure'] = ('Mathlib/MeasureTheory/Measure/Content.lean',
                   '@ns=MeasureTheory.Content>outerMeasure',
                   '@decl')
S['restrict'] = ('Mathlib/MeasureTheory/Measure/Restrict.lean',
                   '^noncomputable def restrict \\{',
                   '@decl')
S['simple_func'] = ('Mathlib/MeasureTheory/Function/SimpleFunc.lean',
                   '^structure SimpleFunc',
                   '@decl')
S['to_measure'] = ('Mathlib/MeasureTheory/Measure/OuterMeasure.lean',
                   '^noncomputable def OuterMeasure\\.toMeasure',
                   '@decl')
S['volume_icc'] = ('Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean',
                   '@ns=Real>volume_Icc',
                   '@decl')
S['with_density'] = ('Mathlib/MeasureTheory/Measure/WithDensity.lean',
                   '^def Measure\\.withDensity',
                   '@decl')
