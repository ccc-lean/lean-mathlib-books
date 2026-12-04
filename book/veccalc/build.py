#!/usr/bin/env python3
"""《向量微積分》——組裝腳本。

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

TITLE = '向量微積分'
SUBTITLE = '從重積分到格林函數'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '向量與向量場', 'ℝⁿ 的向量代數、向量場，以及 grad／div／curl／Δ 的定義與恆等式。'),
    ('ch02', '重積分與換元', 'Fubini 與 Tonelli、Jacobian 與換元定理、極座標的由來。'),
    ('ch03', '曲線與曲面', '參數化、弧長、曲率、切與法、面積元與第一基本形式。'),
    ('ch04', '線積分與面積分', '功、環量、通量；定向與符號；保守場的初步。'),
    ('ch05', '三大定理', '格林定理、斯托克斯定理、高斯定理的完整證明與格林恆等式。'),
    ('ch06', '微分形式的統一', '$d$ 算子、拉回、廣義 Stokes 定理與 Poincaré 引理。'),
    ('ch07', 'Helmholtz 分解', '把向量場拆成梯度、無旋無散與諧波三部分；位勢的存在性。'),
    ('ch08', '格林函數與基本解', 'Green 恆等式、Dirichlet 格林函數、Laplace 的基本解與映像法。'),
    ('ch09', '曲線坐標系', '柱坐標與球坐標中的 grad／div／curl，以及典型計算。'),
    ('ch10', '物理應用', '連續性方程、不可壓流、馬克斯威方程與電位方程。'),
    ('ch11', '張量記號', 'Einstein 求和約定、Levi-Civita 符號與 Maxwell 方程的指標形式。'),
    ('appA', 'mathlib 向量微積分 API 導覽', 'Fubini、散度定理、曲線積分與同倫不變性——以及缺什麼。'),
    ('appB', '進階主題與文獻', '變分法與最小作用原理、卷積定理、留數與層析成像。'),
]

BOOK = Book(
    key='veccalc',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='專業的向量微積分：重積分、線面積分、格林／斯托克斯／高斯定理、微分形式、Helmholtz 分解與格林函數。',
)

if __name__ == '__main__':
    run(BOOK)
