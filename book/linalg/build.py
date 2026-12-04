#!/usr/bin/env python3
"""《線性代數》——組裝腳本。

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

TITLE = '線性代數'
SUBTITLE = '從矩陣到特徵值'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '向量空間與模', '加法群 + 相容的純量作用；模是向量空間的推廣。'),
    ('ch02', '線性映射', '核、像、第一同定理與秩–零度定理。'),
    ('ch03', '基與維數', '交換引理：所有基等長，所以維數是不變量。'),
    ('ch04', '矩陣', '線性映射的座標表；乘法即合成；改基即相似變換。'),
    ('ch05', '行列式', '由兩條性質唯一決定；體積、伴隨矩陣與 Cramer 公式。'),
    ('ch06', '秩與線性方程組', '高斯消元、行階梯形、Rouché–Capelli 定理。'),
    ('ch07', '特徵多項式與特徵值', '三種等價定義、代數重數與幾何重數。'),
    ('ch08', '對角化與最小多項式', '可對角化的充要條件、不變子空間與最小多項式。'),
    ('ch09', '內積空間', '內積、范數、Cauchy–Schwarz、正交性與 Parseval。'),
    ('ch10', '正交化與分解', 'Gram–Schmidt、QR、LU 與 Cholesky 分解。'),
    ('ch11', '雙線性形式與對偶', '對偶空間、轉置算子、辛形式。'),
    ('ch12', '范數與壓縮算子', '有限維范數等價性、緊算子與 Schauder 基。'),
    ('ch13', 'Jordan 與奇異值分解', 'Jordan 標準形、SVD、極分解與最佳逼近。'),
    ('ch14', '無限維線性代數預覽', '收斂、算子范數與 Baire 定理的預告。'),
    ('ch15', '附錄：張量與外積', '張量積、外代數、體積形式與辛形式。'),
]

BOOK = Book(
    key='linalg',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='向量空間、線性映射、行列式、特徵值與分解定理。',
)

if __name__ == '__main__':
    run(BOOK)
