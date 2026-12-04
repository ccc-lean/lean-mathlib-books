#!/usr/bin/env python3
"""《幾何學》——組裝腳本。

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

TITLE = '幾何學'
SUBTITLE = '從座標到定理'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '歐氏幾何的公理', '五條公理、仿射點與「平行公設的命運」。'),
    ('ch02', '三角形與全等', 'SSS/SAS/ASA 判準、模糊角與座標證明。'),
    ('ch03', '相似與比例', '平行線截比、相似三角形、Thales 定理與重心。'),
    ('ch04', '圓與角', '切線–弦定理、圓周角與圓內接四邊形。'),
    ('ch05', '面積', '三角形面積、Heron 公式、畢氏定理與圓的面積。'),
    ('ch06', '座標幾何', '直線、圓、拋物線的方程；距離與內積。'),
    ('ch07', '圓錐曲線', '橢圓、雙曲線、拋物線的標準形與性質。'),
    ('ch08', '向量幾何', '點積、叉積、正交分解與力學。'),
    ('ch09', '仿射幾何', '仿射變換保持什麼；重心與質心。'),
    ('ch10', '射影幾何', '齊次座標、射影平面與交叉比。'),
    ('ch11', '非歐幾何', '平行公設的獨立性、雙曲平面模型與曲率。'),
    ('ch12', '附錄：黎曼幾何導論', '流形、切空間、度量與 Gauss–Bonnet。'),
]

BOOK = Book(
    key='geometry',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='歐氏幾何、座標幾何、圓錐曲線、射影與非歐幾何。',
)

if __name__ == '__main__':
    run(BOOK)
