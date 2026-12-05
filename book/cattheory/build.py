#!/usr/bin/env python3
"""《範疇論》——組裝腳本。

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

TITLE = '範疇論'
SUBTITLE = '把「有哪些東西、它們怎麼連」本身當成研究對象'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '範疇是什麼', '箭袋、資料與公理，以及對偶的想法。'),
    ('ch02', '第一批判例', '離散範疇、預序範疇、關係範疇與型別範疇。'),
    ('ch03', '函子', '作用在物件與箭頭上，並保持單位與複合。'),
    ('ch04', '自然變換與卡瑞化', '自然性方形、垂直複合與雙參數函子的範疇版。'),
    ('ch05', '同構與範疇等價', '可逆箭頭、消去律與等價。'),
    ('ch06', '範疇的範疇與對偶', 'Cat、函子範疇、對偶與群oid。'),
    ('ch07', '極限與餘極限', '錐、萬能性質與「存在」和「是」的區分。'),
    ('ch08', '具體範疇與陪範疇', '值與函式、切片範疇與 Grothendieck 構造。'),
    ('ch09', '伴隨', '同型等價、單位–餘單位與 Galois 連接。'),
    ('ch10', '幺半範疇', '張量、結合子、五邊形與三角形。'),
    ('ch11', '編織與閉範疇', 'Yang–Baxter、對稱性與內部 hom。'),
    ('ch12', '預加性與阿貝爾範疇', '加法、核、餘核與像–餘像分解。'),
    ('ch13', 'Yoneda 引理', '表示、萬能性質與「一切都是相對的」。'),
    ('ch14', '雙範疇與偽範疇', '兩種複合、幺范畴與字符串圖。'),
    ('ch15', '導出函子', '沒有右伴隨時的替代品與自由–遺忘。'),
    ('ch16', '局部化與提升', '把箭頭變成可逆、分數計算與提升條件。'),
    ('ch17', '附錄：學習路線與練習', '四階段路線、讀 mathlib 的方式與練習題。'),
]

BOOK = Book(
    key='cattheory',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='範疇與箭袋、離散與預序範疇、函子與自然變換、同構與範疇等價、對偶範疇、極限與餘極限、具體範疇與陪範疇、伴隨與 Galois 連接、幺半範疇與五邊形、編織與 Yang–Baxter、閉幺半範疇、預加性與阿貝爾範疇、Yoneda 引理與表示、雙範疇與幺范畴、導出函子、局部化與提升。',
)

if __name__ == '__main__':
    run(BOOK)
