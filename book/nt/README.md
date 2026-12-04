# 《數論》

從整除到費馬最後定理

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 整除與同餘 | 整除、Euclid 引理、gcd、互質與同餘運算律。 |
| 2 | 算術基本定理 | 質數、唯一分解、Euclid 與素數定理的敘述。 |
| 3 | 中國剩餘定理 | 同餘方程組、構造法與 $\mathbb{Z}/n\mathbb{Z}$。 |
| 4 | 費馬小定理與乘法階 | 費馬小定理、乘法階與 Euler 定理。 |
| 5 | 二次剩餘 | Legendre 符號、Euler 判別法與補充律。 |
| 6 | 二次互反律 | Gauss 引理、互反律與其應用。 |
| 7 | 原根與指標 | 原根的存在、指標與 Dirichlet 特徵。 |
| 8 | 二次型與類數 | 二元型、化約與 Gauss 的類群。 |
| 9 | 解析數論工具 | 算術函數、Dirichlet 生成級數、$\zeta$ 函數與 Euler 積。 |
| 10 | Dirichlet 定理與解析方法 | $L$ 函數、等差級數中的質數與非消失定理。 |
| 11 | 費馬大定理與 Wiles | Frey 曲線、Ribet 定理與模形式主定理。 |
| 12 | 附錄：$p$-進數與局部方法 | $p$-進整數、Hensel 引理與局部—全域原則。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/nt && python3 build.py
python3 tools/mlib.py verify nt -v
```
