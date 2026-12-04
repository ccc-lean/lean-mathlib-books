# -*- coding: utf-8 -*-
"""《noneuclid》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

S['angle_def'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/Basic.lean',
                   '@ns=InnerProductGeometry>angle',
                   '@decl')
S['angle_eq_zero_iff'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/Basic.lean',
                   '@ns=InnerProductGeometry>angle_eq_zero_iff',
                   '@decl')
S['angle_le_pi'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/Basic.lean',
                   '@ns=InnerProductGeometry>angle_le_pi',
                   '@decl')
S['angle_nonneg'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/Basic.lean',
                   '@ns=InnerProductGeometry>angle_nonneg',
                   '@decl')
S['congruence_aas'] = ('Mathlib/Geometry/Euclidean/Congruence.lean',
                   '@ns=EuclideanGeometry>angle_angle_side',
                   '@decl')
S['congruence_asa'] = ('Mathlib/Geometry/Euclidean/Congruence.lean',
                   '@ns=EuclideanGeometry>angle_side_angle',
                   '@decl')
S['congruence_sas'] = ('Mathlib/Geometry/Euclidean/Congruence.lean',
                   '@ns=EuclideanGeometry>side_angle_side',
                   '@decl')
S['congruence_sss'] = ('Mathlib/Geometry/Euclidean/Congruence.lean',
                   '@ns=EuclideanGeometry>side_side_side',
                   '@decl')
S['cos_angle'] = ('Mathlib/Geometry/Euclidean/Angle/Unoriented/Basic.lean',
                   '@ns=InnerProductGeometry>cos_angle',
                   '@decl')
S['cospherical'] = ('Mathlib/Geometry/Euclidean/Sphere/Basic.lean',
                   '@ns=EuclideanGeometry>Cospherical',
                   '@decl')
S['oangle_center'] = ('Mathlib/Geometry/Euclidean/Angle/Sphere.lean',
                   '@ns=EuclideanGeometry.Sphere>oangle_center_eq_two_zsmul_oangle',
                   '@decl')
S['ptolemy'] = ('Mathlib/Geometry/Euclidean/Sphere/Ptolemy.lean',
                   '@ns=EuclideanGeometry>mul_dist_add_mul_dist_eq_mul_dist_of_cospherical',
                   '@decl')
S['sphere_structure'] = ('Mathlib/Geometry/Euclidean/Sphere/Basic.lean',
                   '@ns=EuclideanGeometry>Sphere',
                   '@decl')
S['upper_half_plane_center'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>center',
                   '@decl')
S['upper_half_plane_center_im'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>center_im',
                   '@decl')
S['upper_half_plane_cosh_dist'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>cosh_dist',
                   '@decl')
S['upper_half_plane_cosh_half_dist'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>cosh_half_dist',
                   '@decl')
S['upper_half_plane_dist_coe_center'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>dist_coe_center',
                   '@decl')
S['upper_half_plane_dist_coe_center_sq'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>dist_coe_center_sq',
                   '@decl')
S['upper_half_plane_dist_eq'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>dist_eq',
                   '@decl')
S['upper_half_plane_dist_le_iff_le_sinh'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>dist_le_iff_le_sinh',
                   '@decl')
S['upper_half_plane_exp_half_dist'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>exp_half_dist',
                   '@decl')
S['upper_half_plane_metric_space'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>metricSpaceAux',
                   '@decl')
S['upper_half_plane_sinh_half_dist'] = ('Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean',
                   '@ns=UpperHalfPlane>sinh_half_dist',
                   '@decl')
