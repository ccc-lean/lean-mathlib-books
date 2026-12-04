#!/usr/bin/env python3
"""《測度論》——組裝腳本。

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

TITLE = '測度論'
SUBTITLE = '從長度到機率'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '為什麼要測度', '測度公理、外測度的動機與不可測集合的存在。'),
    ('ch02', 'σ-代數', '可測集合族、Borel σ-代數與生成的 σ-代數。'),
    ('ch03', 'Carathéodory 可測性', '外測度、切開條件與測度的構造。'),
    ('ch04', 'Lebesgue 測度', '區間測度、平移不變性與 a.e. 等價。'),
    ('ch05', 'Riemann 與 Lebesgue 積分', '兩種積分的比較、各自的適用範圍。'),
    ('ch06', '可測函數', '水平集預像、a.e. 概念與閉包性質。'),
    ('ch07', 'Lebesgue 積分', '簡單函數、非負積分與可積性。'),
    ('ch08', '收斂定理與 $L^p$', 'MCT、Fatou、DCT 與 L^p 空間。'),
    ('ch09', '乘積測度與 Fubini', 'Tonelli、Fubini 與多重積分的基礎。'),
    ('ch10', '複測度', '帶符號測度、變差與 Jordan 分解。'),
    ('ch11', 'Radon–Nikodym 定理', '絕對連續性、密度與 Lebesgue 分解。'),
    ('ch12', '測度與對偶', 'Riesz–Markov 定理與測度對偶方法論。'),
    ('ch13', '附錄：機率基礎', '隨機變數、期望、條件機率與獨立性。'),
]

BOOK = Book(
    key='measure',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='σ-代數、Carathéodory 可測性、Lebesgue 測度、積分、收斂定理、$L^p$ 空間、Fubini 與 Radon–Nikodym。',
)

if __name__ == '__main__':
    run(BOOK)
