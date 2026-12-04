# 《非歐幾何》

平行公理、雙曲平面與獨立性

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 問題的歷史 | 歐幾里得的《原本》、平行公理的兩千年疑問，以及「能不能畫出來」。 |
| 2 | 公理化幾何 | Hilbert 的公理系統：關聯、順序、度量、平行——以及什麼叫「模型」。 |
| 3 | 中性幾何 | 去掉平行公理後仍然成立的定理：外錯角定理、歐拉定理、Saccheri–Legendre。 |
| 4 | 平行公理的等價形式 | Playfair、雙側內錯角、外錯角可定、Steiner 形式之間的等價。 |
| 5 | 歐氏幾何與唯一性 | 實數平面模型、歐拉定理的證明、希爾伯特唯一性定理。 |
| 6 | 龐加萊圓盤模型 | 雙曲平面的座標：圓、線、距離公式與面積元素。 |
| 7 | 雙曲三角形 | 內角和 < π、兩類平行線、超理想三角形與面積公式。 |
| 8 | 球面幾何 | 大圓、內角和 > π、圓周角定理：另一種非歐幾何。 |
| 9 | 模型與獨立性 | Beltrami–Klein 模型、Möbius 變換，以及「獨立性」在模型論中的意思。 |
| 10 | 雙曲幾何的度量理論 | Busemann 函數、理想邊界、體積比較與曲率 −1。 |
| 11 | 非歐幾何與物理 | 廣義相對論、史瓦西度規，以及「我們的空間到底彎不彎」。 |
| 附錄 A | mathlib 非歐幾何 API 導覽 | 歐氏角與全等、球面幾何、上半平面雙曲度量——以及缺什麼。 |
| 附錄 B | 進階主題與文獻 | Klein 群、γ 函數、索菲亞正交圓、模型論方法與歷史。 |

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

涵蓋的 mathlib 檔案：

- `Mathlib/Geometry/Euclidean/Angle/Unoriented/Basic.lean`（角與角度比較）
- `Mathlib/Geometry/Euclidean/Angle/Sphere.lean`（球面圓周角定理）
- `Mathlib/Geometry/Euclidean/Sphere/`（球面、共球性、Ptolemy）
- `Mathlib/Geometry/Euclidean/Congruence.lean`（SSS / SAS / ASA / AAS）
- `Mathlib/Analysis/Complex/UpperHalfPlane/Metric.lean`（**上半平面的雙曲度量**）

## 重新產生

```bash
cd book/noneuclid && python3 build.py
python3 tools/mlib.py verify noneuclid -v
```
