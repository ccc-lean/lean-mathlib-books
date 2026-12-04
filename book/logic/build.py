#!/usr/bin/env python3
"""《邏輯：從命題到形式化》——組裝腳本。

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

TITLE = '邏輯：從命題到形式化'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '命題與真值', '什麼是命題、真值表，以及蘊含為什麼才是推理的主詞'),
    ('ch02', '否定、合取與析取', '德摩根律、雙重否定，以及從矛盾出發的爆炸原理'),
    ('ch03', '蘊含與證明', '蘊含的四種等價形式，以及反證法的邏輯骨架'),
    ('ch04', '等價、重言式與範式', '排中律：整個古典邏輯唯一的一條公理'),
    ('ch05', '謂詞與量詞', '「不是每個都……」不等於「每個都不是……」'),
    ('ch06', '前束範式與一階語意', '給符號一個解釋，公式才會有真值'),
    ('ch07', '可靠性與完全性', '凡是語意上必然的，就一定證得出來'),
    ('ch08', '從命題到項', 'Curry–Howard 對應：命題即型別，證明即程式'),
    ('ch09', '歸納法與自然數', 'Peano 公理，以及「無限」的嚴格表達'),
    ('ch10', '形式化的極限', '哥德爾不完備定理，以及形式化實際上帶來了什麼'),
]

BOOK = Book(
    key='logic',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='從一個有真值的句子，走到可被機器檢查的系統；並說明這件事的極限在哪裡。',
)

if __name__ == '__main__':
    run(BOOK)
