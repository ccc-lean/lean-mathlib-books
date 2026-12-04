#!/usr/bin/env python3
"""《微分方程》——組裝腳本。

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

TITLE = '微分方程'
SUBTITLE = '從積分曲線到相平面'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '微分方程與積分曲線', '方程是什麼、解是函數、方向場與唯一性問題。'),
    ('ch02', '一階方程', '可分離方程、一階線性方程與積分因子。'),
    ('ch03', '可代換降階的方程', '齊次方程、伯努利方程、Riccati 方程與精確方程。'),
    ('ch04', '存在與唯一性', 'Peano 存在性、Picard–Lindelöf 唯一性與壓縮映射證明。'),
    ('ch05', '線性方程組', '矩陣表示、解空間結構、變分-of-constants 與線性化。'),
    ('ch06', '矩陣指數', '$e^{At}$ 的定義、計算方法與特徵值模式。'),
    ('ch07', '高階方程', '一階化、特徵多項式法與非齊次情形。'),
    ('ch08', '相平面與平衡點', '方向場、節點／鞍點／螺旋點／中心與定性方法。'),
    ('ch09', '穩定性', 'Lyapunov 穩定、Lyapunov 函數與線性化判據。'),
    ('ch10', 'Gronwall 與估計', '連續與離散 Gronwall、解的距離估計與步長限制。'),
    ('ch11', '邊值問題', '邊界條件、Sturm 比較原理與格林函數。'),
    ('ch12', 'Laplace 變換', '變換性質、求解流程與傅立葉的關係。'),
    ('ch13', '數值方法', 'Euler 法、Runge–Kutta 法、收斂性與穩定性。'),
    ('ch14', '附錄：mathlib 中的微分方程', '形式化現況、未被涵蓋的部分與練習建議。'),
]

BOOK = Book(
    key='ode',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='方向場與積分曲線、可分離與一階線性方程、Picard–Lindelöf 存在唯一性、線性方程組與矩陣指數、常係數高階方程、相平面與平衡點分類、Lyapunov 穩定性、Gronwall 估計、邊值問題與格林函數、Laplace 變換、數值方法。',
)

if __name__ == '__main__':
    run(BOOK)
