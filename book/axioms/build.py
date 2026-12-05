#!/usr/bin/env python3
"""《公理之書》——組裝腳本。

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

TITLE = '公理之書'
SUBTITLE = '各領域的公理：為何如此設計、歷史沿革、反例與進化'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '公理是什麼', '公理、定義、定理的分野；公理化的三個時代；Lean 的三條半公理。'),
    ('ch02', '群公理', '從 Galois 的方程可解性到抽象群；四條公理、每條的反例、加法與乘法的對稱層級。'),
    ('ch03', '環與域公理', '分配律作為唯一黏合劑；整環→域→代數閉包的階梯；零因子的破壞力。'),
    ('ch04', '序與格的公理', '預序、偏序、全序、良序四層；格的吸收律；Heyting 與 Boolean 的分裂；最小公理集。'),
    ('ch05', '拓撲公理', '開集公理的非對稱性；T₀–T₄ 分離階梯；緊緻性的三種說法；一致空間。'),
    ('ch06', '測度與機率公理', 'Kolmogorov 三公理與其歷史；Carathéodory 擴張；σ-代數該多大才合適。'),
    ('ch07', '範疇公理', 'Eilenberg–Mac Lane 的範疇；為什麼箭頭不必可逆；幺半範疇與自然同構。'),
    ('ch08', '線性空間與內積公理', '模與向量空間；內積的對稱與正定；仿射空間為何不要原點。'),
    ('ch09', '流形與李代數公理', 'Hausdorff 與第二可數為何必需；切空間的內在定義；李群與李代數。'),
    ('ch10', '集合論公理', 'Russell 悖論、ZF 與 ZFC；選擇公理為何不顯然；連續統假設與不可判定性。'),
    ('ch11', '邏輯公理', 'Hilbert 演算與不完備定理；直覺主義 vs 古典；排中律等價於選擇公理。'),
    ('ch12', '公理系統的經濟學', '獨立性與最小性；Eilenberg–Steenrod 公理；類別/實例分工；同構的哲學。'),
]

BOOK = Book(
    key='axioms',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='公理、定義與定理的分野；公理化的三個時代（歐幾里得、希爾伯特、哥德爾）；群公理與 Galois 的方程可解性；環與域公理、零因子與 $\\mathbb{Z}/4\\mathbb{Z}$ 反例；序與格的公理、吸收律、Heyting 與 Boolean 代數、塔斯基學派的最小公理集；拓撲公理與分離公理階梯、緊緻性、序數空間反例；Kolmogorov 的概率公理與 Carathéodory 擴張；Eilenberg–Mac Lane 的範疇公理；模、內積與仿射空間；流形、李群與李代數；ZF 與 ZFC、選擇公理、連續統假設；Hilbert 邏輯與不完備定理、直覺主義與古典邏輯；公理的獨立性與最小性、Eilenberg–Steenrod 同調公理。',
)

if __name__ == '__main__':
    run(BOOK)
