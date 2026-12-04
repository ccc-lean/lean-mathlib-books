#!/usr/bin/env python3
"""《非歐幾何》——組裝腳本。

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

TITLE = '非歐幾何'
SUBTITLE = '平行公理、雙曲平面與獨立性'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '問題的歷史', '歐幾里得的《原本》、平行公理的兩千年疑問，以及「能不能畫出來」。'),
    ('ch02', '公理化幾何', 'Hilbert 的公理系統：關聯、順序、度量、平行——以及什麼叫「模型」。'),
    ('ch03', '中性幾何', '去掉平行公理後仍然成立的定理：外錯角定理、歐拉定理、Saccheri–Legendre。'),
    ('ch04', '平行公理的等價形式', 'Playfair、雙側內錯角、外錯角可定、Steiner 形式之間的等價。'),
    ('ch05', '歐氏幾何與唯一性', '實數平面模型、歐拉定理的證明、希爾伯特唯一性定理。'),
    ('ch06', '龐加萊圓盤模型', '雙曲平面的座標：圓、線、距離公式與面積元素。'),
    ('ch07', '雙曲三角形', '內角和 < π、兩類平行線、超理想三角形與面積公式。'),
    ('ch08', '球面幾何', '大圓、內角和 > π、圓周角定理：另一種非歐幾何。'),
    ('ch09', '模型與獨立性', 'Beltrami–Klein 模型、Möbius 變換，以及「獨立性」在模型論中的意思。'),
    ('ch10', '雙曲幾何的度量理論', 'Busemann 函數、理想邊界、體積比較與曲率 −1。'),
    ('ch11', '非歐幾何與物理', '廣義相對論、史瓦西度規，以及「我們的空間到底彎不彎」。'),
    ('appA', 'mathlib 非歐幾何 API 導覽', '歐氏角與全等、球面幾何、上半平面雙曲度量——以及缺什麼。'),
    ('appB', '進階主題與文獻', 'Klein 群、γ 函數、索菲亞正交圓、模型論方法與歷史。'),
]

BOOK = Book(
    key='noneuclid',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='專業的非歐幾何：中性幾何、平行公理的等價形式、龐加萊模型、球面幾何與獨立性證明。',
)

if __name__ == '__main__':
    run(BOOK)
