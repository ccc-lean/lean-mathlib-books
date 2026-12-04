# 電子書撰寫規格（mathlib 版）

這份文件是這套書的**唯一規格**。所有書、所有章節都照它寫；
新增章節時也照它寫。目標只有一個：**讓讀者真的讀得下去，而且讀完會更懂數學。**

---

## 0. 三條最高原則

1. **數學優先。** 正文只有數學：定義、定理、證明的想法、直覺、例子。
   不寫 Lean 語法教學，不假設讀者會 Lean，不寫「接下來我們用 `rw` 把它改寫成……」
   這類操作指南。Lean 只以「對照」的形式出現。
2. **深入淺出。** 每個概念都要經過三層：
   * **直覺**：用日常語言或圖像說明「這個東西在幹嘛」；
   * **形式定義**：用 LaTeX 寫出真正的定義；
   * **為什麼這樣定義**：說明換一種定義會出什麼事（這一層最常被省略，但**不可省略**）。
3. **可驗證。** 每個 Lean 片段都**逐字**取自 mathlib 原始碼，
   片段必須真的對應正文講的那件事。程式碼是同一個定理的「機器檢查版本」。

---

## 1. 檔案結構

```
book/<book>/
├── build.py        ← 組裝腳本（書名、章節表、片段表）
├── snippets.py     ← 片段索引表（由 tools/mlib.py 產生，勿手改）
├── mapping.json    ← 片段對應表（key → mathlib 宣告名），供重建 snippets.py
├── README.md       ← 這本書的說明
└── src/
    ├── index.html  ← 首頁樣板（用 __CARDS__ 等佔位符）
    ├── ch01.html … ← 各章內容片段（純 HTML + {{lean:key|標籤}} 佔位）
```

`bookkit.py` 會把 `src/*.html` 展開成 `book/<book>/chXX.html` 與 `index.html`。

---

## 2. 章節 HTML 的骨架

每個 `src/chXX.html` 是「**數個小節**」串接而成，每個小節一個 `<section class="sec">`：

```html
<section class="sec" id="s1">
  <h2>3.1 小節標題 <span class="tag">副標</span></h2>
  <div class="body">
    <p class="lead">一句話點出本小節的主張。</p>
    ...
  </div>
</section>
```

**每章必須包含的小節**（順序可調）：

| 小節 | 內容 |
|---|---|
| 開篇 | 動機：為什麼要講這個、它解決什麼問題 |
| 定義 | 用 `box def` 給出形式定義，並說明每個要件為什麼在那裡 |
| 定理／引理 | 用 `box thm` 給出命題與**證明的想法**（不是完整證明，是思路與關鍵一步） |
| 例子 | 用 `box ex`，至少一個**帶數字或具體對象**的例子 |
| 陷阱／注意 | 用 `box warn`：常見誤解、「看似成立其實不然」的命題 |
| 對照 | 至少 2 個 `{{lean:key|對照：某定理}}` 佔位符 |
| 本章要點 | 一個 `<ul>`，5～8 條，把本章的定理串起來 |

---

## 3. 可用的 HTML 類別（樣式已在 `common.css`）

```
box def    綠框：定義
box thm    紫框：定理
box ex     黃框：例子
box note   藍框：重要提醒／直覺解釋
box warn   粉紅框：常見誤解
math-block  顯示數學（KaTeX）
mermaid    流程圖（可選，但每章盡量有一張）
```

寫法範例：

```html
<div class="box def">
  <div class="hd">定義（勾股定理）</div>
  <p>對直角三角形的三邊 $a, b, c$（$c$ 為斜邊），有</p>
  <div class="math-block">$$a^2 + b^2 = c^2.$$</div>
</div>
```

---

## 4. 數學寫作規則

* 公式用 **KaTeX**：`$...$` 行內、`$$...$$` 獨立成行。
* 引用定理寫「**名稱**（**陳述**）」的形式，讓讀者可以自己驗證。
* 說明「為什麼這樣定義」時，舉一個**反例**或**對照的替代定義**：
  > 「如果把『連續』定義成『極限存在』而不要求極限等於函數值，
  > 那麼 $f(x)=\frac1x$ 在 $0$ 就會被算成連續——這不是我們要的。」
* 每章至少有一處**具體的數字例子**（$2+2=4$ 這種不用，但要有真的算）。
* 不要害怕寫長一點：正文的目標是**每一章 5.5 KB 以上**（繁體中文，UTF-8）。
* 用詞：繁體中文（台港用語優先），術語第一次出現時括號給出英文原文，
  例如「**完备性**（completeness）」。
* 不要用「讀者應該已經知道」這種話；要麼簡單複述，要麼明確說「下一節就會講到」。

---

## 5. Lean 片段的規則

* 片段**只**透過 `snippets.py` 的 key 引用，寫法：

  ```html
  {{lean:deriv_def|對照：導數的定義}}
  ```

* key 用小寫英文加底線，語意清楚（例如 `hasDerivAt_def`、`mvt`、
  `sum_of_geometric`）。
* 標籤（`|` 後面）用中文，格式：**對照：XXX**。
* 每章 **2～5 個**片段即可，不要濫用；片段必須對應正文**確實講到的**東西。
* 片段的程式碼**逐字**取自 mathlib，不要手寫、不要改寫。

### 片段表怎麼產生

不要手寫 `snippets.py`。做法是：

1. 在 `book/<book>/mapping.json` 寫對應表：

   ```json
   {
     "hasDerivAt_def": {"name": "HasDerivAt"},
     "mvt":            {"name": "exists_ratio_hasDerivAt_eq_ratio_slope"}
   }
   ```

2. 產生並驗證：

   ```bash
   python3 tools/mlib.py emit <book> book/<book>/mapping.json
   python3 tools/mlib.py verify <book> -v
   ```

   `verify` 會確認每個片段都抽得出來，而且頁面上的 `{{lean:key}}`
   都有對應片段。**沒有通過驗證就不能算完成。**

3. 不知道 mathlib 裡有什麼定理時，先搜尋：

   ```bash
   python3 tools/mlib.py find "keyword"          # 依名稱片段搜尋
   python3 tools/mlib.py find --re "regex"       # 以正則搜尋
   python3 tools/mlib.py resolve Name            # 看解析到哪個檔案
   ```

   數學概念 → mathlib 名字的常見對應：

   | 概念 | mathlib 候選 |
   |---|---|
   | 連續 | `ContinuousAt` `ContinuousOn` `continuousAt_iff` |
   | 導數 | `HasDerivAt` `deriv` `HasDerivAt.deriv` `deriv_nonneg` |
   | 極限 | `Filter.Tendsto` `tendsto_nhdsWithin_iff` `Real.tendsto_iff` |
   | 連續性（拓撲） | `Continuous` `IsOpen.preimage` |
   | 集合 | `Set` `sSubset` `Set.union` |
   | 群 | `Group` `Monoid` `CommGroup` `Subgroup` `Quotient` |
   | 環 | `Ring` `CommRing` `Ideal` `Ideal.Quotient` |
   | 向量空間 | `Module` `LinearMap` `Basis` `Module.finrank` |
   | 測度 | `MeasureTheory.Measure` `MeasurableSet` `MeasureTheory.integral` |
   | 機率 | `MeasureTheory.MeasureTheory` `PMF` `ProbabilityTheory` |
   | 拓撲 | `TopologicalSpace` `IsOpen` `IsCompact` `Connected` |
   | 集合論 | `SetTheory` `Cardinal` `Zorn` |

---

## 6. 每章的品質檢查表

寫完一章之後自己檢查：

- [ ] 有直覺、定義、為什麼這樣定義
- [ ] 至少一個具體例子
- [ ] 至少一個「陷阱」
- [ ] 2～5 個 Lean 對照片段，key 都存在
- [ ] 公式用 KaTeX，沒有未渲染的 `$`
- [ ] 章末有「本章要點」
- [ ] 正文不少於 5.5 KB
- [ ] 繁體中文，術語一致

---

## 7. 組裝

```bash
cd book/<book> && python3 build.py      # 產生 index.html 與 chXX.html
python3 tools/mlib.py verify <book> -v  # 片段與佔位符驗證
python3 tools/build_all.py              # 產生總目錄 book/index.html
```

`build.py` 的樣板見 `book/_template/build.py`。
