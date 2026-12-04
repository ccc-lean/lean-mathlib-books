#!/usr/bin/env python3
"""《拓撲學》——組裝腳本。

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

TITLE = '拓撲學'
SUBTITLE = '從開集到基本群'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '拓撲的動機', '連續變形下的不變量；「打洞」為何重要。'),
    ('ch02', '開集與閉集', '內部、閉包、邊界與稠密性。'),
    ('ch03', '連續映射', '逆像刻畫、局部連續與同胚。'),
    ('ch04', '子空間、乘積、粘合', '子空間拓撲、乘積拓撲與商空間。'),
    ('ch05', '連通性', '連通、連續像、連通分支與路徑連通。'),
    ('ch06', '緊緻性', '開覆蓋、Heine–Borel 與 Lebesgue 數引理。'),
    ('ch07', 'Hausdorff、規則、正規', '分離公理的層次與 Urysohn 引理。'),
    ('ch08', '度量空間', '度量、序列收斂與完备度量空間。'),
    ('ch09', '序列空間與第一可數性', '第一/第二可數、可分離與權重。'),
    ('ch10', '局部性質與覆蓋', '局部基、覆蓋引理與局部緊緻。'),
    ('ch11', '選擇公理與 Tychonoff 定理', '乘積緊緻性與 Baire 定理。'),
    ('ch12', '基本群與同倫', '道路同倫、基本群與其不變量。'),
    ('ch13', '附錄：覆蓋空間與 Euler 示性數', '覆蓋、提升、纏繞數與分類曲面。'),
]

BOOK = Book(
    key='topology',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='開集與閉集、連續映射、連通性、緊緻性、分離公理、度量空間、Tychonoff 與 Baire 定理、基本群與覆蓋空間。',
)

if __name__ == '__main__':
    run(BOOK)
