#!/usr/bin/env python3
"""《數論》——組裝腳本。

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

TITLE = '數論'
SUBTITLE = '從整除到費馬最後定理'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '整除與同餘', '整除、Euclid 引理、gcd、互質與同餘運算律。'),
    ('ch02', '算術基本定理', '質數、唯一分解、Euclid 與素數定理的敘述。'),
    ('ch03', '中國剩餘定理', '同餘方程組、構造法與 $\\mathbb{Z}/n\\mathbb{Z}$。'),
    ('ch04', '費馬小定理與乘法階', '費馬小定理、乘法階與 Euler 定理。'),
    ('ch05', '二次剩餘', 'Legendre 符號、Euler 判別法與補充律。'),
    ('ch06', '二次互反律', 'Gauss 引理、互反律與其應用。'),
    ('ch07', '原根與指標', '原根的存在、指標與 Dirichlet 特徵。'),
    ('ch08', '二次型與類數', '二元型、化約與 Gauss 的類群。'),
    ('ch09', '解析數論工具', '算術函數、Dirichlet 生成級數、$\\zeta$ 函數與 Euler 積。'),
    ('ch10', 'Dirichlet 定理與解析方法', '$L$ 函數、等差級數中的質數與非消失定理。'),
    ('ch11', '費馬大定理與 Wiles', 'Frey 曲線、Ribet 定理與模形式主定理。'),
    ('ch12', '附錄：$p$-進數與局部方法', '$p$-進整數、Hensel 引理與局部—全域原則。'),
]

BOOK = Book(
    key='nt',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='整除與同餘、算術基本定理、中國剩餘定理、費馬小定理、二次剩餘與互反律、原根與指標、二次型、$\\zeta$ 與 $L$ 函數、費馬大定理與 $p$-進方法。',
)

if __name__ == '__main__':
    run(BOOK)
