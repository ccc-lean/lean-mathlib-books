# -*- coding: utf-8 -*-
"""《topology》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['baire'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^class BaireSpace',
                   '@decl')
S['closure'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^def closure ',
                   '@decl')
S['compact_space'] = ('Mathlib/Topology/Defs/Filter.lean',
                   '^class CompactSpace',
                   '@decl')
S['complete_space'] = ('Mathlib/Topology/UniformSpace/Cauchy.lean',
                   '^class CompleteSpace',
                   '@decl')
S['components'] = ('Mathlib/Topology/Connected/Clopen.lean',
                   '^def ConnectedComponents',
                   '@decl')
S['connected'] = ('Mathlib/Topology/Connected/Basic.lean',
                   '^def IsConnected',
                   '@decl')
S['continuous'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^structure Continuous ',
                   '@decl')
S['continuous_on'] = ('Mathlib/Topology/Defs/Filter.lean',
                   '^def ContinuousOn',
                   '@decl')
S['covering'] = ('Mathlib/Topology/Covering/Basic.lean',
                   '^def IsCoveringMap ',
                   '@decl')
S['finite_subcover'] = ('Mathlib/Topology/Compactness/Compact.lean',
                   '^theorem isCompact_iff_finite_subcover',
                   '@decl')
S['first_countable'] = ('Mathlib/Topology/Bases.lean',
                   '^class _root_\\.FirstCountableTopology',
                   '@decl')
S['frontier'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^def frontier',
                   '@decl')
S['fundamental_group'] = ('Mathlib/AlgebraicTopology/FundamentalGroupoid/FundamentalGroup.lean',
                   '^abbrev FundamentalGroup ',
                   '@decl')
S['homeomorph'] = ('Mathlib/Topology/Homeomorph/Defs.lean',
                   '^structure Homeomorph',
                   '@decl')
S['homotopy'] = ('Mathlib/Topology/Homotopy/Basic.lean',
                   '^structure Homotopy ',
                   '@decl')
S['induced'] = ('Mathlib/Topology/Defs/Induced.lean',
                   '^def induced',
                   '@decl')
S['interior'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^def interior',
                   '@decl')
S['is_closed'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^def IsClosed',
                   '@decl')
S['is_compact'] = ('Mathlib/Topology/Defs/Filter.lean',
                   '^def IsCompact',
                   '@decl')
S['is_open'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^def IsOpen ',
                   '@decl')
S['locally_connected'] = ('Mathlib/Topology/Connected/LocallyConnected.lean',
                   '^class LocallyConnectedSpace',
                   '@decl')
S['metric_space'] = ('Mathlib/Topology/MetricSpace/Defs.lean',
                   '^class MetricSpace',
                   '@decl')
S['normal'] = ('Mathlib/Topology/Separation/Regular.lean',
                   '^class NormalSpace',
                   '@decl')
S['path_connected'] = ('Mathlib/Topology/Connected/PathConnected.lean',
                   '^def IsPathConnected',
                   '@decl')
S['pi_topology'] = ('Mathlib/Topology/Constructions.lean',
                   '^instance Pi\\.topologicalSpace',
                   '@decl')
S['quotient'] = ('Mathlib/Topology/Constructions.lean',
                   '^instance instTopologicalSpaceQuotient',
                   '@decl')
S['regular'] = ('Mathlib/Topology/Separation/Regular.lean',
                   '^class RegularSpace',
                   '@decl')
S['second_countable'] = ('Mathlib/Topology/Bases.lean',
                   '^class _root_\\.SecondCountableTopology',
                   '@decl')
S['separable'] = ('Mathlib/Topology/Bases.lean',
                   '^@\\[mk_iff\\] class SeparableSpace',
                   '@decl')
S['t1'] = ('Mathlib/Topology/Separation/Basic.lean',
                   '^class T1Space',
                   '@decl')
S['t2'] = ('Mathlib/Topology/Separation/Hausdorff.lean',
                   '^class T2Space',
                   '@decl')
S['topological_space'] = ('Mathlib/Topology/Defs/Basic.lean',
                   '^class TopologicalSpace',
                   '@decl')
S['tychonoff'] = ('Mathlib/Topology/Compactness/Compact.lean',
                   '^theorem isCompact_univ_pi',
                   '@decl')
