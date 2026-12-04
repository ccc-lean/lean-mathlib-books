# 《伽瑪瓦理論》

從根的對稱性到域的對應

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 伽瑪瓦的問題 | 從「找公式」到「找對稱性」：一次翻譯，改變了整個問題的形狀。 |
| 2 | 域與擴張 | 把「添加元素」形式化：最小多項式、次數、塔公式、單元素生成。 |
| 3 | 可分性與分裂域 | 什麼是「好的」根？形式導數、分裂域的正規性與 Artin 引理。 |
| 4 | 伽瑪瓦對應 | 基本定理的完整證明：子群 ↔ 中間域，序反且互逆。 |
| 5 | 可解群 | 導出群列：把「可解」定義成一個可以計算的物件。 |
| 6 | 準可解性定理 | 根式塔的精確定義，與「Galois 群可解」的等價。 |
| 7 | Abel–Ruffini | 為什麼 $S_5$ 不可解，以及五次方程為什麼無解。 |
| 8 | 三次與四次方程 | Cardano 公式、casus irreducibilis 與 Ferrari 的預解式。 |
| 9 | 伽瑪瓦群是置換群 | 傳遞作用、判別式與 $S_n$ 的正規子群。 |
| 10 | 函數域與 Kummer 理論 | 超越擴張、超越基，以及用根式定理把 $K^*/K^{*n}$ 與單位根配對。 |
| 11 | 有限域與無窮伽瑪瓦 | 有限域上的循環 Galois 群、Frobenius，以及 Krull 拓撲。 |
| 附錄 A | mathlib 伽瑪瓦 API 導覽 | 把整個 mathlib 的 Galois 開發整理成一張可查的地圖。 |
| 附錄 B | 進階主題與文獻 | 符號、特設群、局部域、類域論，以及延伸閱讀。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

涵蓋的 mathlib 檔案：

- `Mathlib/FieldTheory/Galois/Basic.lean`、`IsGaloisGroup.lean`、`Abelian.lean`、
  `Sylow.lean`、`GaloisClosure.lean`、`Infinite.lean`、`Profinite.lean`
- `Mathlib/FieldTheory/Minpoly/Basic.lean`、`Separable.lean`、`Normal/Defs.lean`
- `Mathlib/FieldTheory/SplittingField/`、`KummerExtension.lean`、`AbelRuffini.lean`
- `Mathlib/FieldTheory/Finite/GaloisField.lean`、`AbsoluteGaloisGroup.lean`
- `Mathlib/GroupTheory/Solvable.lean`、`SpecificGroups/Alternating/Simple.lean`

## 重新產生

```bash
cd book/galois && python3 build.py
python3 tools/mlib.py verify galois -v
```
