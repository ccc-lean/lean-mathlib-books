#!/usr/bin/env python3
"""《複分析》——組裝腳本。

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

TITLE = '複分析'
SUBTITLE = '複變函數論：把區域內的訊息搬到邊界上'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '複數的結構', '代數、幾何與分析三種看法，以及共軛。'),
    ('ch02', '複指數', '冪級數定義、週期性與單位圓。'),
    ('ch03', '輻角與複對數', '分支的必要性、單值對數與導數。'),
    ('ch04', '可微與解析', 'Cauchy–Riemann 方程與「局部可微等於解析」的奇蹟。'),
    ('ch05', 'Cauchy 積分定理與公式', '閉曲線積分為零，內部值由邊界決定。'),
    ('ch06', '奇點與留數', '可去、極點、本性與留數定理。'),
    ('ch07', '最大模、Liouville 與 Schwarz', '三大定理與單位圓盤的自同構。'),
    ('ch08', '保角映射與 Möbius 變換', '保角、反射原理與雙曲幾何。'),
    ('ch09', '多項式與根', '代數基本定理與 Gauss–Lucas。'),
    ('ch10', '調和函數', 'Poisson 公式、Jensen 公式與值分布的入口。'),
    ('ch11', '積分形式與極限', '保守與精確、Weierstrass 定理與 Picard。'),
    ('ch12', '附錄：學習路線與練習', '四階段路線、讀 mathlib 的方式與練習題。'),
]

BOOK = Book(
    key='complex',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='複數的代數與幾何結構、複指數與複對數、輻角與多值性的問題、複可微與 Cauchy–Riemann 方程、解析性與冪級數展開、Cauchy 積分定理與積分公式、留數與奇點分類、最大模原理與開映射定理、Liouville 定理、Schwarz 引理與保角映射、Möbius 變換與雙曲幾何、代數基本定理與 Gauss–Lucas、調和函數與 Poisson 公式、Jensen 公式與值分布、保守與精確形式、局部一致收斂與 Hurwitz–Picard 定理。',
)

if __name__ == '__main__':
    run(BOOK)
