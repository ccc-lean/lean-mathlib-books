# 《機率統計》

從公理到中央極限定理

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 樣本空間與事件 | 機率公理、隨機變數與分布。 |
| 2 | 條件機率 | 條件測度、乘法公式、Bayes 公式與資訊量。 |
| 3 | 獨立性 | 相互獨立、事件與隨機變數的獨立性。 |
| 4 | 隨機變數與分布函數 | CDF、原子、連續分布與常見分布族。 |
| 5 | 期望 | 期望的存在性、基本性質與計算技巧。 |
| 6 | 變異數與矩 | 變異數、協方差、Cauchy–Schwarz 與母函數。 |
| 7 | 聯合分布與邊際 | 聯合 CDF、獨立與條件分布。 |
| 8 | 條件期望 | 定義、塔法則與投影觀點。 |
| 9 | 大數定律 | 弱/強大數定律與 Borel–Cantelli 引理。 |
| 10 | 中央極限定理 | Lindeberg–Lévy、Lindeberg 條件與 Berry–Esseen。 |
| 11 | 收斂模式 | 依概率、依分佈、$L^p$、幾乎必然及其關係。 |
| 12 | 抽樣與估計 | 抽樣分佈、充分統計量與 UMVU。 |
| 13 | 假設檢定與 p 值 | 型 I/II 錯誤、p 值與 Neyman–Pearson。 |
| 14 | 隨機過程 | Markov 鏈、Chapman–Kolmogorov 與平穩性。 |
| 15 | 附錄：貝氏計算與後驗 | 共軛先驗、後驗分布與 MCMC 直覺。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/probstat && python3 build.py
python3 tools/mlib.py verify probstat -v
```
