# 《mathlib》

整個數學體系的系統性導覽

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 全景：mathlib 是什麼 | 從 Lean 核心到 mathlib 的三層結構、檔案地圖，以及「文件先行」的閱讀文化。 |
| 2 | 類別系統：數學的通用語 | typeclass、實例解析、菱形問題，以及 mathlib 如何避免它。 |
| 3 | 代數階層 I：群、環、域 | 從幺半群到域的完整 extends 鏈，以及 Hom／Subgroup 這兩套 API。 |
| 4 | 代數階層 II：模、向量空間、序與格 | Module／Algebra、向量空間的處理方式，以及格與序同態。 |
| 5 | 邏輯與集合論：地基 | Prop 與 Type、三條公理、Classical、Set 與 Cardinal。 |
| 6 | 拓撲的兩種語言 | 拓撲空間與 uniform space：為什麼 mathlib 需要兩套。 |
| 7 | 分析 I：范數空間與微積分 | NormedSpace、連續線性映射、導數與光滑性。 |
| 8 | 分析 II：測度論與積分 | 測度、可測性、幾乎處處、Bochner 積分與 $L^p$ 空間。 |
| 9 | 幾何：歐氏空間與流形 | 內積空間、Sphere、流形與光滑映射。 |
| 10 | 代數的深水區 | 群論、理想、素理想、伽羅瓦理論與數論的組織方式。 |
| 11 | 資料、有限與組合 | Finset、Fintype、Matrix、Cardinal 與「可計算」的風格。 |
| 12 | 範疇論與策略 | Category、Functor、極限；以及如何閱讀與寫作 mathlib。 |
| 附錄 A | mathlib 檔案地圖 | 完整目錄樹：每個目錄管什麼、關鍵宣告在哪裡。 |
| 附錄 B | 速查與陷阱 | 類別階層表、策略速查、常見的十個坑。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

涵蓋的 mathlib 目錄：

- `Mathlib/Algebra/`（群、環、域、模、序代數）
- `Mathlib/Order/`（序、格、篩、序同態）
- `Mathlib/Topology/`、`Mathlib/Analysis/`、`Mathlib/MeasureTheory/`
- `Mathlib/Geometry/`、`Mathlib/RingTheory/`、`Mathlib/FieldTheory/`、`Mathlib/GroupTheory/`
- `Mathlib/Data/`、`Mathlib/Logic/`、`Mathlib/SetTheory/`、`Mathlib/CategoryTheory/`

## 重新產生

```bash
cd book/mathlib && python3 build.py
python3 tools/mlib.py verify mathlib -v
```
