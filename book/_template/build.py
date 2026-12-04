#!/usr/bin/env python3
"""《書名》——組裝腳本。

用法：
    python3 build.py            # 產生全部章節 + 首頁
    python3 build.py ch07       # 只重產第 7 章
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools'))

from bookkit import Book, run
from snippets import S as SNIPPETS

TITLE = '書名'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '第一章標題', '一句話說明'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
]

BOOK = Book(
    key='bookkey',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='一句話介紹這本書',
)

if __name__ == '__main__':
    run(BOOK)
