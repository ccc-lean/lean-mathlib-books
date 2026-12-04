# 《測度論》

從長度到機率

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 為什麼要測度 | 測度公理、外測度的動機與不可測集合的存在。 |
| 2 | σ-代數 | 可測集合族、Borel σ-代數與生成的 σ-代數。 |
| 3 | Carathéodory 可測性 | 外測度、切開條件與測度的構造。 |
| 4 | Lebesgue 測度 | 區間測度、平移不變性與 a.e. 等價。 |
| 5 | Riemann 與 Lebesgue 積分 | 兩種積分的比較、各自的適用範圍。 |
| 6 | 可測函數 | 水平集預像、a.e. 概念與閉包性質。 |
| 7 | Lebesgue 積分 | 簡單函數、非負積分與可積性。 |
| 8 | 收斂定理與 $L^p$ | MCT、Fatou、DCT 與 L^p 空間。 |
| 9 | 乘積測度與 Fubini | Tonelli、Fubini 與多重積分的基礎。 |
| 10 | 複測度 | 帶符號測度、變差與 Jordan 分解。 |
| 11 | Radon–Nikodym 定理 | 絕對連續性、密度與 Lebesgue 分解。 |
| 12 | 測度與對偶 | Riesz–Markov 定理與測度對偶方法論。 |
| 13 | 附錄：機率基礎 | 隨機變數、期望、條件機率與獨立性。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/measure && python3 build.py
python3 tools/mlib.py verify measure -v
```
