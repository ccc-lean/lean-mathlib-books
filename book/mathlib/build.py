#!/usr/bin/env python3
"""《mathlib》——組裝腳本。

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

TITLE = 'mathlib'
SUBTITLE = '整個數學體系的系統性導覽'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '全景：mathlib 是什麼', '從 Lean 核心到 mathlib 的三層結構、檔案地圖，以及「文件先行」的閱讀文化。'),
    ('ch02', '類別系統：數學的通用語', 'typeclass、實例解析、菱形問題，以及 mathlib 如何避免它。'),
    ('ch03', '代數階層 I：群、環、域', '從幺半群到域的完整 extends 鏈，以及 Hom／Subgroup 這兩套 API。'),
    ('ch04', '代數階層 II：模、向量空間、序與格', 'Module／Algebra、向量空間的處理方式，以及格與序同態。'),
    ('ch05', '邏輯與集合論：地基', 'Prop 與 Type、三條公理、Classical、Set 與 Cardinal。'),
    ('ch06', '拓撲的兩種語言', '拓撲空間與 uniform space：為什麼 mathlib 需要兩套。'),
    ('ch07', '分析 I：范數空間與微積分', 'NormedSpace、連續線性映射、導數與光滑性。'),
    ('ch08', '分析 II：測度論與積分', '測度、可測性、幾乎處處、Bochner 積分與 $L^p$ 空間。'),
    ('ch09', '幾何：歐氏空間與流形', '內積空間、Sphere、流形與光滑映射。'),
    ('ch10', '代數的深水區', '群論、理想、素理想、伽羅瓦理論與數論的組織方式。'),
    ('ch11', '資料、有限與組合', 'Finset、Fintype、Matrix、Cardinal 與「可計算」的風格。'),
    ('ch12', '範疇論與策略', 'Category、Functor、極限；以及如何閱讀與寫作 mathlib。'),
    ('appA', 'mathlib 檔案地圖', '完整目錄樹：每個目錄管什麼、關鍵宣告在哪裡。'),
    ('appB', '速查與陷阱', '類別階層表、策略速查、常見的十個坑。'),
]

BOOK = Book(
    key='mathlib',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='系統性介紹 mathlib：類別階層、代數、序與格、邏輯集合論、拓撲、分析、測度論、幾何、範疇論，以及如何閱讀與寫作。',
)

if __name__ == '__main__':
    run(BOOK)
