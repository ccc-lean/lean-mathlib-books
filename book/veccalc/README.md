# 《向量微積分》

從重積分到格林函數

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 向量與向量場 | ℝⁿ 的向量代數、向量場，以及 grad／div／curl／Δ 的定義與恆等式。 |
| 2 | 重積分與換元 | Fubini 與 Tonelli、Jacobian 與換元定理、極座標的由來。 |
| 3 | 曲線與曲面 | 參數化、弧長、曲率、切與法、面積元與第一基本形式。 |
| 4 | 線積分與面積分 | 功、環量、通量；定向與符號；保守場的初步。 |
| 5 | 三大定理 | 格林定理、斯托克斯定理、高斯定理的完整證明與格林恆等式。 |
| 6 | 微分形式的統一 | $d$ 算子、拉回、廣義 Stokes 定理與 Poincaré 引理。 |
| 7 | Helmholtz 分解 | 把向量場拆成梯度、無旋無散與諧波三部分；位勢的存在性。 |
| 8 | 格林函數與基本解 | Green 恆等式、Dirichlet 格林函數、Laplace 的基本解與映像法。 |
| 9 | 曲線坐標系 | 柱坐標與球坐標中的 grad／div／curl，以及典型計算。 |
| 10 | 物理應用 | 連續性方程、不可壓流、馬克斯威方程與電位方程。 |
| 11 | 張量記號 | Einstein 求和約定、Levi-Civita 符號與 Maxwell 方程的指標形式。 |
| 附錄 A | mathlib 向量微積分 API 導覽 | Fubini、散度定理、曲線積分與同倫不變性——以及缺什麼。 |
| 附錄 B | 進階主題與文獻 | 變分法與最小作用原理、卷積定理、留數與層析成像。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

涵蓋的 mathlib 檔案：

- `Mathlib/MeasureTheory/Integral/Prod.lean`（**Fubini 定理**）
- `Mathlib/MeasureTheory/Integral/DivergenceTheorem.lean`（**一維／二維散度定理**）
- `Mathlib/MeasureTheory/Integral/CurveIntegral/Basic.lean`（**曲線積分**）
- `Mathlib/MeasureTheory/Integral/CurveIntegral/Poincare.lean`（**閉形式的同倫不變性**）
- `Mathlib/MeasureTheory/Measure/Lebesgue/VolumeOfBalls.lean`（球體體積）
- `Mathlib/Analysis/Calculus/Deriv/Basic.lean`、`FDeriv/Defs.lean`（導數）
- `Mathlib/Analysis/InnerProductSpace/`、`Mathlib/LinearAlgebra/Matrix/`（內積、行列式）

## 重新產生

```bash
cd book/veccalc && python3 build.py
python3 tools/mlib.py verify veccalc -v
```
