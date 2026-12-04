#!/usr/bin/env python3
"""《分析學》——組裝腳本。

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

TITLE = '分析學'
SUBTITLE = '從極限到逼近定理'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '實數的兩個面', 'Dedekind 切割與完备性的五種等價敘述、Archimedean 性質。'),
    ('ch02', '序與誤差估計', '絕對值、有序域、區間與誤差分析的基本形狀。'),
    ('ch03', '序列的極限', 'ε–N 定義、極限運算律、單調有界定理、p-級數。'),
    ('ch04', '子序列與聚點', 'Bolzano–Weierstrass、對角線論證、Cauchy 判準、濾子。'),
    ('ch05', '連續性', 'ε–δ 定義、序貫判準、一致連續與極限的關係。'),
    ('ch06', '極值與介值定理', 'Weierstrass 極值定理、介值定理、Darboux 性質。'),
    ('ch07', '導數', '差商極限、運算律、鏈式法則、隱函數求導。'),
    ('ch08', '中值定理族', 'Rolle、Lagrange、Cauchy、Taylor 餘項與凸性判準。'),
    ('ch09', '級數與冪級數', '收斂判準、絕對收斂、M 測試與收斂半徑。'),
    ('ch10', 'exp 與 log', '指數的建構、對數、冪函數與複數分支問題。'),
    ('ch11', '三角函數', '用微分方程定義 sin/cos、加法定理、極點與振盪模型。'),
    ('ch12', '一致收斂', '一致收斂的判準與后果、Weierstrass 逼近定理。'),
    ('ch13', 'Stone–Weierstrass 與 Arzelà–Ascoli', '子代數稠密判準與等度連續判準。'),
    ('ch14', '附錄：Gamma、Bessel、Zeta', '特殊函數的建構與性質。'),
]

BOOK = Book(
    key='analysis',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='實數的完備性、極限、連續、導數、級數與逼近定理。',
)

if __name__ == '__main__':
    run(BOOK)
