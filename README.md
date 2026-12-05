# lean-mathlib-books

以數學為主體、以 Lean + mathlib 為參照的繁體中文電子教科書系列。

每本書的正文都是**純數學**：定義、定理、證明的想法。
每個概念旁邊附上**同一件事的 Lean 形式化版本**——
那個版本逐字取自 [mathlib4](https://github.com/leanprover-community/mathlib4) 與
[Lean 4 核心](https://github.com/leanprover/lean4) 原始碼，**預設收合起來，點一下才會出現**。

---

## 線上書入口

### 📖 總目錄（全部書籍）

**<https://ccc-lean.github.io/lean-mathlib-books/book/index.html>**

一鍵開啟所有書的入口。也可以在本地用瀏覽器開 `book/index.html`。

### 每本書的直接連結

| # | 書名 | 副標 | 章數 |
|---|------|------|-----:|
| 01 | [Lean 4 詳解](https://ccc-lean.github.io/lean-mathlib-books/book/leanbook/index.html) | 從語言到元程式設計的完整導覽 | 23 |
| 02 | [mathlib](https://ccc-lean.github.io/lean-mathlib-books/book/mathlib/index.html) | 整個數學體系的系統性導覽 | 14 |
| 03 | [公理之書](https://ccc-lean.github.io/lean-mathlib-books/book/axioms/index.html) | 各領域的公理：為何如此設計、歷史沿革、反例與進化 | 12 |
| 04 | [定理之書](https://ccc-lean.github.io/lean-mathlib-books/book/theorems/index.html) | 一百個重量級數學定理：敘述、動機與 mathlib 對照 | 11 |
| 05 | [代數學](https://ccc-lean.github.io/lean-mathlib-books/book/algebra/index.html) | 從半群到伽羅瓦理論 | 14 |
| 06 | [幾何學](https://ccc-lean.github.io/lean-mathlib-books/book/geometry/index.html) | 從座標到定理 | 12 |
| 07 | [微積分](https://ccc-lean.github.io/lean-mathlib-books/book/calculus/index.html) | 從直覺到形式化 | 14 |
| 08 | [機率統計](https://ccc-lean.github.io/lean-mathlib-books/book/probstat/index.html) | 從公理到中央極限定理 | 15 |
| 09 | [線性代數](https://ccc-lean.github.io/lean-mathlib-books/book/linalg/index.html) | 從矩陣到特徵值 | 15 |
| 10 | [邏輯學](https://ccc-lean.github.io/lean-mathlib-books/book/logic/index.html) | 從命題到形式化 | 10 |
| 11 | [集合論](https://ccc-lean.github.io/lean-mathlib-books/book/sets/index.html) | 從集合代數到 Cantor 定理 | 12 |
| 12 | [分析學](https://ccc-lean.github.io/lean-mathlib-books/book/analysis/index.html) | 從極限到逼近定理 | 14 |
| 13 | [測度論](https://ccc-lean.github.io/lean-mathlib-books/book/measure/index.html) | 從長度到機率 | 13 |
| 14 | [計算理論](https://ccc-lean.github.io/lean-mathlib-books/book/toc/index.html) | 從有限自動機到不可判定性 | 13 |
| 15 | [範疇論](https://ccc-lean.github.io/lean-mathlib-books/book/cattheory/index.html) | 把「有哪些東西、它們怎麼連」本身當成研究對象 | 17 |
| 16 | [複分析](https://ccc-lean.github.io/lean-mathlib-books/book/complex/index.html) | 複變函數論：把區域內的訊息搬到邊界上 | 12 |
| 17 | [泛函分析與傅立葉](https://ccc-lean.github.io/lean-mathlib-books/book/funcana/index.html) | 從測度到頻譜 | 15 |
| 18 | [非歐幾何](https://ccc-lean.github.io/lean-mathlib-books/book/noneuclid/index.html) | 平行公理、雙曲平面與獨立性 | 13 |
| 19 | [微分幾何](https://ccc-lean.github.io/lean-mathlib-books/book/diffgeo/index.html) | 從切空間到黎曼曲率 | 12 |
| 20 | [微分方程](https://ccc-lean.github.io/lean-mathlib-books/book/ode/index.html) | 從積分曲線到相平面 | 14 |
| 21 | [向量微積分](https://ccc-lean.github.io/lean-mathlib-books/book/veccalc/index.html) | 從重積分到格林函數 | 13 |
| 22 | [拓撲學](https://ccc-lean.github.io/lean-mathlib-books/book/topology/index.html) | 從開集到基本群 | 13 |
| 23 | [數論](https://ccc-lean.github.io/lean-mathlib-books/book/nt/index.html) | 從整除到費馬最後定理 | 12 |
| 24 | [伽羅瓦理論](https://ccc-lean.github.io/lean-mathlib-books/book/galois/index.html) | 從根的對稱性到域的對應 | 13 |

共 **24 本、326 章**。

> **路徑說明**：GitHub Pages 由 `.github/workflows/static.yml` 發佈整個 repository，
> 因此線上路徑前綴是 `/lean-mathlib-books/book/`。
> 總目錄在 `/lean-mathlib-books/book/index.html`。

---

## 特色

- **數學優先**：正文只有數學——公式、定義、證明的想法。沒有 Lean 語法教學，
  也不要求你會寫 Lean。
- **可驗證**：每個「▸ 對照：…」區塊都是**逐字**取自 mathlib / Lean 核心的原始碼，
  頁面上直接連回 GitHub 的對應行號。上游重構時書頁不會失效
  （片段用 regex 錨點定位，不用行號）。
- **誠實標示**：mathlib 尚未形式化的定理（四色、Faltings、龐加萊猜想、
  Cook–Levin、費馬大定理……）會明確標示，並給出最接近的已證結果作對照。
- **統一排版**：所有書共用同一份 `common.css` 與 `common.js`；
  深色模式、章節導覽、KaTeX 公式、程式碼收合全部一致。

---

## 目錄結構

```
lean-mathlib-books/
├── README.md                  ← 你正在看的這份
├── book/                      ← 所有書的內容（也是 GitHub Pages 的根目錄）
│   ├── index.html             ← 總目錄（由 tools/build_all.py 產生）
│   ├── common.css             ← 全站共用樣式
│   ├── common.js              ← 全站共用互動（主題、目錄、KaTeX、程式碼收合）
│   ├── <book>/
│   │   ├── config.json        ← 書的 metadata（標題、章節列表…）
│   │   ├── build.py           ← 組裝腳本
│   │   ├── mapping.json       ← Lean 片段對照表（宣告名 → 原始碼位置）
│   │   ├── snippets.py        ← 由 mapping.json 產生的片段規格
│   │   └── src/
│   │       ├── index.html     ← 首頁
│   │       └── ch01.html …    ← 各章內容
├── tools/
│   ├── build_all.py           ← 重建總目錄（BOOKS 清單＝書的順序）
│   ├── bookkit.py             ← 排版引擎（把 src/*.html 變成完整頁面）
│   ├── mlib.py                ← mathlib 片段工具：find / emit / verify
│   ├── leanhl.py              ← 片段擷取、語法上色、GitHub 連結
│   └── new_book.py            ← 產生新書骨架
└── .github/workflows/static.yml  ← 自動發佈到 GitHub Pages
```

---

## 本地閱讀

不需要安裝 Lean 或 mathlib——書頁是純靜態 HTML。

```bash
# 直接用瀏覽器開總目錄
open book/index.html          # macOS
xdg-open book/index.html      # Linux
```

---

## 重新產生

### 重建總目錄

```bash
python3 tools/build_all.py
```

`tools/build_all.py` 裡的 `BOOKS` 清單決定了總目錄裡的**順序**；
新增一本書只要把 `(key, 標題, 說明, 分類)` 加進去即可。

### 重建全部書籍

```bash
python3 tools/build_all.py --all
```

### 只重建某一本

```bash
cd book/axioms && python3 build.py          # 全部章節 + 首頁
cd book/axioms && python3 build.py ch03     # 只重產第 3 章
```

---

## Lean 片段工具

片段一律用 **regex 錨點**（而非行號）定位，因此 mathlib 重構、插入／刪除行都不會讓書頁失效。

```bash
# 搜尋 mathlib 裡的宣告
python3 tools/mlib.py find "sqrt"
python3 tools/mlib.py find --re "Tendsto\..*add"

# 依 mapping.json 重新產生 snippets.py
python3 tools/mlib.py emit axioms book/axioms/mapping.json

# 驗證：片段數 == 頁面上的佔位符數，且每個片段都抽得出來
python3 tools/mlib.py verify axioms
python3 tools/mlib.py verify axioms -v
```

`mapping.json` 的兩種寫法：

```json
{
  "片段鍵": {"name": "Real.sqrt"},
  "片段鍵2": {
    "file": "Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean",
    "start": "^structure Measure ",
    "end": "@decl"
  }
}
```

- `name`：mathlib 宣告的限定名（或核心宣告前綴 `core:`）。
- `file` + `start` / `end`：當名稱不唯一時，用檔案與 regex 錨點唯一指定。
  `end` 可用 `@decl`（到下一個宣告為止）、`@next`（到下一個宣告含其文件註解前），
  或任意 regex。

---

## 新增一本書

```bash
# 1. 寫 config.json（標題、章節列表、首頁文案…）
python3 tools/new_book.py mybook book/mybook/config.json

# 2. 撰寫各章：book/mybook/src/ch01.html …
#    骨架：直覺 → 形式定義 → 為什麼這樣定義 → 例子 → 陷阱 → Lean 對照 → 本章要點

# 3. 建立片段對照表並產生 snippets.py
python3 tools/mlib.py emit mybook book/mybook/mapping.json

# 4. 加進總目錄
#    在 tools/build_all.py 的 BOOKS 清單中插入 ('mybook', '書名', '說明', '分類')

# 5. 產生頁面並驗證
python3 book/mybook/build.py
python3 tools/mlib.py verify mybook
python3 tools/build_all.py
```

---

## 貢獻

歡迎 issues 與 pull request。撰寫新章節時請注意：

1. **正文只寫數學**——不要寫 Lean 語法教學。
2. **Lean 片段必須逐字取自 mathlib / Lean 核心**，用 `tools/mlib.py` 抽取，不要手抄。
3. 每個片段在頁面上**恰好使用一次**（`mlib.py verify` 會檢查）。
4. 樣式一律用 `common.css` 的既有 class，不要在 `src/index.html` 內嵌 `<style>`。
5. 章節 id 慣例為 `ch01`、`ch02`…；附錄用 `appA`、`appB`。

---

## 部署

`.github/workflows/static.yml` 在 push 到 `main` 時自動把整個 repository 發佈到
GitHub Pages：**<https://ccc-lean.github.io/lean-mathlib-books/book/index.html>**

---

## 相關資源

- [mathlib4](https://github.com/leanprover-community/mathlib4) — 形式化數學的官方函式庫
- [Lean 4](https://github.com/leanprover/lean4) — 定理證明器本體
- [lean-mathlib4-docs](https://leanprover-community.github.io/mathlib4_docs/) — mathlib API 文件

---

## 授權

見 [LICENSE](LICENSE)。
