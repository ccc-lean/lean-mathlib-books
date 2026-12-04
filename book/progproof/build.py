#!/usr/bin/env python3
"""《程式與證明》——組裝腳本。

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

TITLE = '程式與證明'
SUBTITLE = '用 Lean 把數學寫成可以檢查的東西'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '型別是契約', '可判定性、乘積、子型與依賴型別。'),
    ('ch02', '歸納型與模式匹配', 'Option、List、Sum 與索引型 Fin。'),
    ('ch03', '函數、遞迴與終止', '結構遞迴、良基遞迴與總函數／部分函數。'),
    ('ch04', '型別類與多態', 'Group、PartialOrder、字典傳遞與 FunLike。'),
    ('ch05', '可判定性與執行', 'by_cases、建構性／非建構性與反射式證明。'),
    ('ch06', '有限型與索引型', 'Fintype.card、Fin、Vector 與空型別的消去律。'),
    ('ch07', '有限集合與多重集', 'Finset 的 filter／image／fold 與基數。'),
    ('ch08', '等價與雙射', 'Equiv、重構引理與函數更新。'),
    ('ch09', '演算法與正確性證明', '排序規格、歸納證明與 Curry–Howard 對應。'),
    ('ch10', '狀態、錯誤與副作用', 'Monad、Functor、Except、StateT 與副作用邊界。'),
    ('ch11', '證明風格與策略', 'term／tactic 模式、邏輯規則對照與除錯。'),
    ('ch12', '複雜度與效能', '大 $O$ 敘述、計數引理與化簡器效能。'),
    ('ch13', '附錄：資源與練習', 'mathlib 導覽、實戰建議與由易到難的練習。'),
]

BOOK = Book(
    key='progproof',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='依賴型別與乘積子型、歸納型與模式匹配、結構遞迴與良基遞迴、型別類與多態、可判定性與建構性、有限型與索引型、有限集合與折疊、等價與雙射、演算法的正確性規格、monad 與副作用、tactic 與互動式證明、複雜度敘述與效能。',
)

if __name__ == '__main__':
    run(BOOK)
