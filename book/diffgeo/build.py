#!/usr/bin/env python3
"""《微分幾何》——組裝腳本。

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

TITLE = '微分幾何'
SUBTITLE = '從切空間到黎曼曲率'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '流形：局部歐氏化', '座標圖、光滑結構，以及「微分是座標無關的」這件事的證明。'),
    ('ch02', '切空間與微分', '切向量的三種定義、微分映射、鏈式法則與反函數定理。'),
    ('ch03', '張量與外代數', '張量場、餘切空間、反對稱化、微分形式與座標變換律。'),
    ('ch04', '向量場與 Lie bracket', '向量場的完整流、Jacobi 恆等式與收縮。'),
    ('ch05', 'Lie 群與 Lie 代數', '左不變向量場、Lie 代數、Lie 的第三定理與 BCH 公式。'),
    ('ch06', 'de Rham 複形', '外微分、閉與恰、上同調，以及 de Rham 定理。'),
    ('ch07', '黎曼幾何', '度量、仿射連接、平行移動與 Levi–Civita 連接的存在唯一性。'),
    ('ch08', '曲率', '黎曼曲率張量、二次基本形式與 Gauss 方程。'),
    ('ch09', 'Stokes 與 Gauss–Bonnet', '流形上的積分、Stokes 定理與平面情形的 Gauss–Bonnet 證明。'),
    ('ch10', '曲面上的分析', '拉普拉斯–貝爾特拉米算子、調和函數、最大值原理與熱流。'),
    ('appA', 'mathlib 微分幾何 API 導覽', '把 mathlib 的流形、向量叢、連接、Lie 群整理成一張地圖。'),
    ('appB', '進階主題與文獻', '概形、纖維叢、示性類、辛幾何與延伸閱讀。'),
]

BOOK = Book(
    key='diffgeo',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='專業的微分幾何：流形、切空間、張量、Lie 群、de Rham 理論、黎曼幾何與曲率。',
)

if __name__ == '__main__':
    run(BOOK)
