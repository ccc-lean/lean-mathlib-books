#!/usr/bin/env python3
"""《機率統計》——組裝腳本。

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

TITLE = '機率統計'
SUBTITLE = '從公理到中央極限定理'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '樣本空間與事件', '機率公理、隨機變數與分布。'),
    ('ch02', '條件機率', '條件測度、乘法公式、Bayes 公式與資訊量。'),
    ('ch03', '獨立性', '相互獨立、事件與隨機變數的獨立性。'),
    ('ch04', '隨機變數與分布函數', 'CDF、原子、連續分布與常見分布族。'),
    ('ch05', '期望', '期望的存在性、基本性質與計算技巧。'),
    ('ch06', '變異數與矩', '變異數、協方差、Cauchy–Schwarz 與母函數。'),
    ('ch07', '聯合分布與邊際', '聯合 CDF、獨立與條件分布。'),
    ('ch08', '條件期望', '定義、塔法則與投影觀點。'),
    ('ch09', '大數定律', '弱/強大數定律與 Borel–Cantelli 引理。'),
    ('ch10', '中央極限定理', 'Lindeberg–Lévy、Lindeberg 條件與 Berry–Esseen。'),
    ('ch11', '收斂模式', '依概率、依分佈、$L^p$、幾乎必然及其關係。'),
    ('ch12', '抽樣與估計', '抽樣分佈、充分統計量與 UMVU。'),
    ('ch13', '假設檢定與 p 值', '型 I/II 錯誤、p 值與 Neyman–Pearson。'),
    ('ch14', '隨機過程', 'Markov 鏈、Chapman–Kolmogorov 與平穩性。'),
    ('ch15', '附錄：貝氏計算與後驗', '共軛先驗、後驗分布與 MCMC 直覺。'),
]

BOOK = Book(
    key='probstat',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='樣本空間、條件機率、獨立性、期望與矩、大數定律、中央極限定理、收斂模式、抽樣估計與貝氏計算。',
)

if __name__ == '__main__':
    run(BOOK)
