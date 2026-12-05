#!/usr/bin/env python3
"""《代數學》——組裝腳本。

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

TITLE = '代數學'
SUBTITLE = '從半群到伽羅瓦理論'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '半群與幺半群', '從運算的結合律談起：為什麼要有抽象結構。'),
    ('ch02', '群', '每個元素都可逆的世界：唯一逆元、元素的階、交換群。'),
    ('ch03', '同態、子群與商群', '結構之間的映射、核與像、Lagrange 定理、正規子群。'),
    ('ch04', '群的作用', '用群改變東西：軌道、穩定子、Burnside 引理、表示。'),
    ('ch05', '環與理想', '把加法與乘法放在一起：整環、零因子、理想與商環。'),
    ('ch06', '多項式環', '自由交換環：次數、因式定理、商環上的多項式。'),
    ('ch07', '唯一分解', 'UFD 與分式域：分解的存在性與唯一性。'),
    ('ch08', '域與域擴張', '每個非零元素都可逆：塔公式、簡單擴張。'),
    ('ch09', '伽羅瓦理論', '把根式解問題翻譯成群論問題：固定域與可解群。'),
    ('ch10', '有限群', 'Lagrange、Cauchy、Sylow 定理與分類策略。'),
    ('ch11', '對稱群與多面體', '$S_n$、交錯群 $A_n$，以及多面體的旋轉群。'),
    ('ch12', '範疇論導論', '物件與態射：幺半群是單一物件的範疇。'),
    ('ch13', '結構的階層', '回頭整理整條類別鏈：加什麼、失去什麼。'),
    ('ch14', '有限域', '$\\mathbb{F}_{p^n}$ 的存在與唯一性、Frobenius 自同構。'),
]

BOOK = Book(
    key='algebra',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='抽象代數：半群、群、環、域、商與 Galois 理論。',
)

if __name__ == '__main__':
    run(BOOK)
