#!/usr/bin/env python3
"""《微積分》——組裝腳本。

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

TITLE = '微積分'
SUBTITLE = '從直覺到形式化'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '導數的直覺', '割線變切線、瞬時變化率與局部近似的觀念。'),
    ('ch02', '極限的語言', 'ε–δ 與序貫定義、無窮小、夾擠定理。'),
    ('ch03', '連續', '定義、介值定理、連續的運算與不連續的分類。'),
    ('ch04', '導數', '差商、運算律、鏈式法則、隱函數求導。'),
    ('ch05', '中值定理', 'Rolle、Lagrange、單調性與凸性判準。'),
    ('ch06', '極值與拐點', 'Fermat 引理、二階導數的意義、最佳化與牛頓法。'),
    ('ch07', '超越函數', 'exp、log、sin、cos、tan、雙曲函數與微分方程。'),
    ('ch08', '無窮級數', '收斂判準、泰勒級數與 e、π 的表示。'),
    ('ch09', '黎曼積分', '上、下和、可積性與計算技巧。'),
    ('ch10', '反常積分與 Gamma', '收斂判準、Gamma 函數與高斯積分的技巧。'),
    ('ch11', '微積分基本定理', '一個定理兩個方向：微分與積分互逆。'),
    ('ch12', '多元微積', '偏導數、全微分、梯度、Jacobian 與 Lagrange 乘數。'),
    ('ch13', '多重積分與換元', 'Fubini、極座標與換元公式。'),
    ('ch14', '附錄：格林與 Stokes', '向量場、格林公式與 Stokes 定理的直覺。'),
]

BOOK = Book(
    key='calculus',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='導數、積分、微積分基本定理與多元微積分。',
)

if __name__ == '__main__':
    run(BOOK)
