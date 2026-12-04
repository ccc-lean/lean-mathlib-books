# 《泛函分析與傅立葉》

從測度到頻譜

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 從 $L^p$ 出發 | 測度空間上的 $L^p$、Hölder、Minkowski 與完备性。 |
| 2 | 範數空間 | 范數、收斂、連續、Banach 空間與等價范數。 |
| 3 | 三大定理 | 一致有界原理、逆映射定理、閉圖定理與 Baire 的角色。 |
| 4 | 弱收斂 | 弱拓撲、弱收斂與 Alaoglu 定理。 |
| 5 | Hahn–Banach 定理 | 延拓定理、分離超平面與凸集的分離。 |
| 6 | 對偶空間 | 連續線性泛函、雙對偶與弱* 拓撲。 |
| 7 | Hilbert 空間 | 內積空間、射影定理與 Riesz 表示定理。 |
| 8 | 正交基與 Parseval | 標準正交系、Bessel 不等式與能量守恆。 |
| 9 | 傅立葉級數 | $L^2$ 上的三角基、收斂定理與 Fejér 核。 |
| 10 | 傅立葉變換 | 卷積定理、反演公式與 Plancherel 定理。 |
| 11 | 譜論導論 | 譜、自伴算子與譜定理。 |
| 12 | 緊算子與 Fredholm 理論 | 緊算子、譜的特徵值與 Schauder 逼近。 |
| 13 | 附錄 A：分布理論 | 測試函數、Schwartz 分布與 Dirac delta。 |
| 14 | 附錄 B：無界算子 | 稠密定義、閉算子與共軛算子。 |
| 15 | 附錄 C：Banach–Alaoglu 與弱* 緊性 | 對偶的緊化與變分方法的應用。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/funcana && python3 build.py
python3 tools/mlib.py verify funcana -v
```
