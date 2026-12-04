# 《微分幾何》

從切空間到黎曼曲率

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 流形：局部歐氏化 | 座標圖、光滑結構，以及「微分是座標無關的」這件事的證明。 |
| 2 | 切空間與微分 | 切向量的三種定義、微分映射、鏈式法則與反函數定理。 |
| 3 | 張量與外代數 | 張量場、餘切空間、反對稱化、微分形式與座標變換律。 |
| 4 | 向量場與 Lie bracket | 向量場的完整流、Jacobi 恆等式與收縮。 |
| 5 | Lie 群與 Lie 代數 | 左不變向量場、Lie 代數、Lie 的第三定理與 BCH 公式。 |
| 6 | de Rham 複形 | 外微分、閉與恰、上同調，以及 de Rham 定理。 |
| 7 | 黎曼幾何 | 度量、仿射連接、平行移動與 Levi–Civita 連接的存在唯一性。 |
| 8 | 曲率 | 黎曼曲率張量、二次基本形式與 Gauss 方程。 |
| 9 | Stokes 與 Gauss–Bonnet | 流形上的積分、Stokes 定理與平面情形的 Gauss–Bonnet 證明。 |
| 10 | 曲面上的分析 | 拉普拉斯–貝爾特拉米算子、調和函數、最大值原理與熱流。 |
| 附錄 A | mathlib 微分幾何 API 導覽 | 把 mathlib 的流形、向量叢、連接、Lie 群整理成一張地圖。 |
| 附錄 B | 進階主題與文獻 | 概形、纖維叢、示性類、辛幾何與延伸閱讀。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

涵蓋的 mathlib 檔案：

- `Mathlib/Geometry/Manifold/ChartedSpace.lean`、`IsManifold/`、`Instances/`
- `Mathlib/Geometry/Manifold/ContMDiff/`、`MFDeriv/`
- `Mathlib/Geometry/Manifold/VectorBundle/`（切叢、張量叢、協變微分、Levi–Civita、撓曲）
- `Mathlib/Geometry/Manifold/VectorField/LieBracket.lean`、`IntegralCurve/`
- `Mathlib/Geometry/Manifold/Algebra/`（Lie 群、Lie 加法群、左不變導子）
- `Mathlib/Geometry/Manifold/Riemannian/`

## 重新產生

```bash
cd book/diffgeo && python3 build.py
python3 tools/mlib.py verify diffgeo -v
```
