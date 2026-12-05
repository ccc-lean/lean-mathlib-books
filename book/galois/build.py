#!/usr/bin/env python3
"""《伽羅瓦理論》——組裝腳本。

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

TITLE = '伽羅瓦理論'
SUBTITLE = '從根的對稱性到域的對應'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '伽羅瓦的問題', '從「找公式」到「找對稱性」：一次翻譯，改變了整個問題的形狀。'),
    ('ch02', '域與擴張', '把「添加元素」形式化：最小多項式、次數、塔公式、單元素生成。'),
    ('ch03', '可分性與分裂域', '什麼是「好」的根？形式導數、分裂域的正規性與 Artin 引理。'),
    ('ch04', '伽羅瓦對應', '基本定理的完整證明：子群 ↔ 中間域，序反且互逆。'),
    ('ch05', '可解群', '導出群列：把「可解」定義成一個可以計算的物件。'),
    ('ch06', '準可解性定理', '根式塔的精確定義，與「Galois 群可解」的等價。'),
    ('ch07', 'Abel–Ruffini', '為什麼 $S_5$ 不可解，以及五次方程為什麼無解。'),
    ('ch08', '三次與四次方程', 'Cardano 公式、casus irreducibilis 與 Ferrari 的預解式。'),
    ('ch09', '伽羅瓦群是置換群', '傳遞作用、判別式與 $S_n$ 的正規子群。'),
    ('ch10', '函數域與 Kummer 理論', '超越擴張、超越基，以及用根式定理把 $K^*/K^{*n}$ 與單位根配對。'),
    ('ch11', '有限域與無窮伽羅瓦', '有限域上的循環 Galois 群、Frobenius，以及 Krull 拓撲。'),
    ('appA', 'mathlib 伽羅瓦 API 導覽', '把整個 mathlib 的 Galois 開發整理成一張可查的地圖。'),
    ('appB', '進階主題與文獻', '符號、特設群、局部域、類域論，以及延伸閱讀。'),
]

BOOK = Book(
    key='galois',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='專業的伽羅瓦理論：Artin 定理、基本定理、可解性、Abel–Ruffini、Kummer 理論。',
)

if __name__ == '__main__':
    run(BOOK)
