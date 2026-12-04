#!/usr/bin/env python3
"""《計算理論》——組裝腳本。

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

TITLE = '計算理論'
SUBTITLE = '從有限自動機到不可判定性'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '語言、演算法與編碼', '語言的定義、三種運算與編碼技術。'),
    ('ch02', '有限自動機', 'DFA 的結構、運行與接受語言。'),
    ('ch03', '泵引理與自動機代數', '泵引理、並／交／補的構造與克林定理。'),
    ('ch04', '正則表達式', '表達式的代數、語義與匹配過程。'),
    ('ch05', '非確定性自動機', 'NFA、ε-NFA、子集構造與能力等價。'),
    ('ch06', 'Myhill–Nerode 定理', '左商、等價類與最小自動機。'),
    ('ch07', '上下文無關文法', '推導、生成語言與 PDA 的位置。'),
    ('ch08', '圖靈機', 'Post 機、堆疊機器與 Church–Turing 命題。'),
    ('ch09', '可判定與可枚舉', '兩種計算、圖靈可計算函數與編碼。'),
    ('ch10', '停止問題與 Rice 定理', '對角線論證、語義性質與不可判定性的邊界。'),
    ('ch11', '歸約與圖靈度數', '許多一歸約、圖靈歸約、度數與算術層次。'),
    ('ch12', 'Ackermann 函數', '原始遞迴的極限、對角線函數與計算階級。'),
    ('ch13', '複雜度與附錄', 'P 與 NP、NP 完全性、複雜度類與形式化現況。'),
]

BOOK = Book(
    key='toc',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='語言與編碼、有限自動機、泵引理與自動機代數、正則表達式、NFA 與 ε-NFA、Myhill–Nerode 定理、上下文無關文法、圖靈機、可判定與可枚舉、停止問題與 Rice 定理、歸約與圖靈度數、Ackermann 函數、P 與 NP。',
)

if __name__ == '__main__':
    run(BOOK)
