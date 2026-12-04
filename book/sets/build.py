#!/usr/bin/env python3
"""《集合論：從集合代數到 Cantor 定理》——組裝腳本。

用法：
    python3 build.py            # 產生全部章節 + 首頁
    python3 build.py ch08       # 只重產第 8 章
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools'))

from bookkit import Book, run
from snippets import S as SNIPPETS

TITLE = '集合論：從集合代數到 Cantor 定理'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '集合與外延公理', '集合是一個謂詞，而外延公理說它完全由元素決定'),
    ('ch02', '集合代數', '交、並、補、冪集：布林代數的四個運算'),
    ('ch03', '笛卡兒積與函數', '函數就是一個集合——「恰好一個」的配對'),
    ('ch04', '等價關係與商', '把相同的東西捏成一團，以及在商上定義運算'),
    ('ch05', '偏序、全序與格', '「大小」的各種形狀，以及最小元與極小元之別'),
    ('ch06', '選擇公理與 Zorn 引理', '「挑一個」也能是一條定理'),
    ('ch07', '序數與超限歸納', '把良序分類的語言，以及兩種「大小」的差別'),
    ('ch08', '基數與 Cantor 對角線法', '數不完：冪集永遠比原集合大'),
    ('ch09', '基數算術', '加、乘、冪，以及 Aleph 與連續統'),
    ('ch10', 'ZF 公理與 rank', '用「有限高度」換取無矛盾性'),
    ('ch11', '連續性假設與獨立性', '一個既不能證明也不能否證的問題'),
    ('ch12', '附錄：從集合到類別', 'Russell 悖論，以及類別理論的解法'),
]

BOOK = Book(
    key='sets',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='集合是一切數學的共同語言：外延、等價與商，以及 Cantor 的對角線法。',
)

if __name__ == '__main__':
    run(BOOK)
