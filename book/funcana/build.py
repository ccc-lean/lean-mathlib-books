#!/usr/bin/env python3
"""《泛函分析與傅立葉》——組裝腳本。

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

TITLE = '泛函分析與傅立葉'
SUBTITLE = '從測度到頻譜'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '從 $L^p$ 出發', '測度空間上的 $L^p$、Hölder、Minkowski 與完备性。'),
    ('ch02', '範數空間', '范數、收斂、連續、Banach 空間與等價范數。'),
    ('ch03', '三大定理', '一致有界原理、逆映射定理、閉圖定理與 Baire 的角色。'),
    ('ch04', '弱收斂', '弱拓撲、弱收斂與 Alaoglu 定理。'),
    ('ch05', 'Hahn–Banach 定理', '延拓定理、分離超平面與凸集的分離。'),
    ('ch06', '對偶空間', '連續線性泛函、雙對偶與弱* 拓撲。'),
    ('ch07', 'Hilbert 空間', '內積空間、射影定理與 Riesz 表示定理。'),
    ('ch08', '正交基與 Parseval', '標準正交系、Bessel 不等式與能量守恆。'),
    ('ch09', '傅立葉級數', '$L^2$ 上的三角基、收斂定理與 Fejér 核。'),
    ('ch10', '傅立葉變換', '卷積定理、反演公式與 Plancherel 定理。'),
    ('ch11', '譜論導論', '譜、自伴算子與譜定理。'),
    ('ch12', '緊算子與 Fredholm 理論', '緊算子、譜的特徵值與 Schauder 逼近。'),
    ('ch13', '附錄 A：分布理論', '測試函數、Schwartz 分布與 Dirac delta。'),
    ('ch14', '附錄 B：無界算子', '稠密定義、閉算子與共軛算子。'),
    ('ch15', '附錄 C：Banach–Alaoglu 與弱* 緊性', '對偶的緊化與變分方法的應用。'),
]

BOOK = Book(
    key='funcana',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='$L^p$ 空間、範數空間與 Banach 空間、三大定理、Hahn–Banach、對偶與弱收斂、Hilbert 空間、傅立葉分析、譜論與緊算子。',
)

if __name__ == '__main__':
    run(BOOK)
