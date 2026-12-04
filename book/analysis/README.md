# 《分析學》

從極限到逼近定理

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 實數的兩個面 | Dedekind 切割與完备性的五種等價敘述、Archimedean 性質。 |
| 2 | 序與誤差估計 | 絕對值、有序域、區間與誤差分析的基本形狀。 |
| 3 | 序列的極限 | ε–N 定義、極限運算律、單調有界定理、p-級數。 |
| 4 | 子序列與聚點 | Bolzano–Weierstrass、對角線論證、Cauchy 判準、濾子。 |
| 5 | 連續性 | ε–δ 定義、序貫判準、一致連續與極限的關係。 |
| 6 | 極值與介值定理 | Weierstrass 極值定理、介值定理、Darboux 性質。 |
| 7 | 導數 | 差商極限、運算律、鏈式法則、隱函數求導。 |
| 8 | 中值定理族 | Rolle、Lagrange、Cauchy、Taylor 餘項與凸性判準。 |
| 9 | 級數與冪級數 | 收斂判準、絕對收斂、M 測試與收斂半徑。 |
| 10 | exp 與 log | 指數的建構、對數、冪函數與複數分支問題。 |
| 11 | 三角函數 | 用微分方程定義 sin/cos、加法定理、極點與振盪模型。 |
| 12 | 一致收斂 | 一致收斂的判準與后果、Weierstrass 逼近定理。 |
| 13 | Stone–Weierstrass 與 Arzelà–Ascoli | 子代數稠密判準與等度連續判準。 |
| 14 | 附錄：Gamma、Bessel、Zeta | 特殊函數的建構與性質。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/analysis && python3 build.py
python3 tools/mlib.py verify analysis -v
```
