# 《邏輯：從命題到形式化》

以數學為主體、Lean 形式化為參照的教科書，共 10 章。

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
| 1 | 命題與真值 | 什麼是命題、真值表，以及蘊含為什麼才是推理的主詞 |
| 2 | 否定、合取與析取 | 德摩根律、雙重否定，以及從矛盾出發的爆炸原理 |
| 3 | 蘊含與證明 | 蘊含的四種等價形式，以及反證法的邏輯骨架 |
| 4 | 等價、重言式與範式 | 排中律：整個古典邏輯唯一的一條公理 |
| 5 | 謂詞與量詞 | 「不是每個都……」不等於「每個都不是……」 |
| 6 | 前束範式與一階語意 | 給符號一個解釋，公式才會有真值 |
| 7 | 可靠性與完全性 | 凡是語意上必然的，就一定證得出來 |
| 8 | 從命題到項 | Curry–Howard 對應：命題即型別，證明即程式 |
| 9 | 歸納法與自然數 | Peano 公理，以及「無限」的嚴格表達 |
| 10 | 形式化的極限 | 哥德爾不完備定理，以及形式化實際上帶來了什麼 |

## 片段來源

所有 Lean 片段都**逐字**取自原始碼，並連回 GitHub：

* Lean 核心：`Init/Core.lean`、`Init/Classical.lean`、`Init/PropLemmas.lean`、
  `Init/SimpLemmas.lean`、`Init/Prelude.lean`、`Init/WF.lean`、`Init/Data/Nat/Basic.lean`
* mathlib：`Mathlib/ModelTheory/`（一階語意與模型論）、
  `Mathlib/Logic/Equiv/Defs.lean`、`Mathlib/Logic/Relation.lean`、
  `Mathlib/Logic/Encodable/Basic.lean`、`Mathlib/Computability/Partrec.lean`

片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/logic && python3 build.py
python3 tools/mlib.py verify logic -v
```
