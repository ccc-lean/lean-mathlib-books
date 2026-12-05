#!/usr/bin/env python3
"""《Lean 4 詳解》——組裝腳本。

用法：
    python3 build.py            # 產生全部章節 + 首頁
    python3 build.py ch01       # 只重產第 1 章
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools'))

from bookkit import Book, run
from snippets import S as SNIPPETS

TITLE = 'Lean 4 詳解'
SUBTITLE = '從語言到元程式設計的完整導覽'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '認識 Lean 4', 'Lean 是什麼、互動流程與工具鏈。'),
    ('ch02', '語法與註解', '綁定、註解、字串、識別字與命令。'),
    ('ch03', '型別、universe 與依賴型別', '兩種宇宙、命題即型別與 Curry–Howard 對照表。'),
    ('ch04', '函式與引數', '函式型別、lambda、顯式／隱式引數。'),
    ('ch05', '定義、命名空間與型別類', '四種定義、模式綁定、結構體與點記號。'),
    ('ch06', '歸納型與模式匹配', '構造子、窮盡性與結構分析。'),
    ('ch07', '型別類與 instance', '類別設計、instance 搜尋與衍生。'),
    ('ch08', '高階函式與組合子', 'map／filter／foldr 與它們的代數引理。'),
    ('ch09', 'Option、Except 與錯誤處理', '失敗的兩種表達與短路語義。'),
    ('ch10', '容器：List、Array、Finset', '資料表示與效能取捨。'),
    ('ch11', '索引型別：Fin 與 Vector', '把長度放進型別。'),
    ('ch12', 'Monad、IO 與狀態', '效果作為型別的一部分。'),
    ('ch13', '命題與邏輯', '邏輯的譯碼、量詞順序與建構／經典。'),
    ('ch14', '互動式證明與 tactic', 'term／tactic 兩種風格與常用策略。'),
    ('ch15', '結構歸納與良基遞迴', '歸納原理的兩個版本與除錯。'),
    ('ch16', '自動化與反射', 'mathlib 的自動化工廠與三級反射。'),
    ('ch17', '記號與宏', 'notation、macro_rules 與語法類別。'),
    ('ch18', '客製化 elaborator', 'elab 指令與自訂 tactic 的骨架。'),
    ('ch19', 'Meta 程式設計', 'Expr、環境、MetaM 與編譯期程式生成。'),
    ('ch20', '演算法與複雜度', '正確性規格、大 $O$ 敘述與從證明抽出程式。'),
    ('ch21', '專案結構與 Lake', '模組、依賴、mathlib 快取與工具鏈。'),
    ('ch22', '速查表', '關鍵字、tactic、符號與常見錯誤。'),
    ('ch23', '附錄：學習路線與練習', '官方文件地圖、四階段路線與練習題。'),
]

BOOK = Book(
    key='leanbook',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='Lean 4 語法與互動流程、兩種 universe 與依賴型別、函式與隱式引數、定義與命名空間、歸納型與模式匹配、型別類與 instance、高階函式與 Option／Except、容器與索引型別、monad 與狀態、命題邏輯與 Curry–Howard、tactic 與歸納、自動化與反射、記號與宏、elaborator 與 meta 程式設計、演算法正確性與複雜度、Lake 專案與學習路線。',
)

if __name__ == '__main__':
    run(BOOK)
