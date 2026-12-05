#!/usr/bin/env python3
"""《定理之書》——組裝腳本。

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

TITLE = '定理之書'
SUBTITLE = '一百個重量級數學定理：敘述、動機與 mathlib 對照'

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
    ('ch01', '幾何', '畢氏、餘弦、正弦、泰勒斯、切瓦、高斯–博內、絕妙定理、零點定理、分離定理、納什嵌入、霍普夫–里諾、法爾廷斯。'),
    ('ch02', '代數', '代數基本定理、秩–零度、譜定理、SVD、凱萊–哈密頓、拉格朗日、同構基本定理、伽羅瓦、希爾伯特基、西羅、莫德爾–韋伊。'),
    ('ch03', '分析的微積分核心', '微積分基本定理、均值、中間值、極值、Taylor、隱函數、斯托克斯、柯西積分、留數、Bolzano–Weierstrass、控制收斂。'),
    ('ch04', '泛函分析與變分', 'Hahn–Banach、Riesz、Fourier 逆變換、Picard–Lindelöf、Poincaré–Bendixson、最大模原理、Cauchy–Kowalevski、諾特定理、KKT、逼近、不動點、閉圖像。'),
    ('ch05', '解析性、緊緻性與遍歷', '黎曼映射、Picard 大定理、貝爾綱、Krein–Milman、Plancherel、Birkhoff 遍歷。'),
    ('ch06', '數論', '算術基本定理、Euclid、質數定理、費馬小、CRT、二次互反律、費馬大、Euler 總數、Wilson、貝祖、Dirichlet、Roth、Lindemann–Weierstrass。'),
    ('ch07', '拓撲', '歐拉多面體公式、Brouwer、龐加萊猜想、Urysohn、Tietze、Tychonoff、Seifert–van Kampen、毛球定理、Borsuk–Ulam、Atiyah–Singer。'),
    ('ch08', '邏輯與集合論', '哥德爾不完備、哥德爾完備、康托爾、策梅洛良序。'),
    ('ch09', '機率論', '鴿籠、拉姆齊、四色、最大流最小割、大數法則、中央極限定理、貝氏、Shannon 通道編碼、Radon–Nikodym、Cramer–Rao、鞅收斂、Itô 引理。'),
    ('ch10', '組合、計算與資訊', 'Hall 婚配、容斥、Kuratowski、主定理、停機問題、Cook–Levin、Nash 均衡、Dilworth、Shannon 信源編碼。'),
    ('ch11', '索引、形式化現況與練習', '100 個定理的索引、mathlib 形式化程度一覽、閱讀方法與練習題。'),
]

BOOK = Book(
    key='theorems',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc='畢氏定理、餘弦定理、正弦定理、泰勒斯定理、切瓦定理、高斯–博內定理、高斯絕妙定理、希爾伯特零點定理、超平面分離定理、納什嵌入定理、霍普夫–里諾定理、法爾廷斯定理、代數基本定理、秩–零度定理、譜定理、奇異值分解、凱萊–哈密頓定理、拉格朗日定理、同構基本定理、伽羅瓦基本定理、希爾伯特基定理、西羅定理、莫德爾–韋伊定理、微積分基本定理、均值定理、中間值定理、極值定理、泰勒定理、隱函數定理、廣義斯托克斯定理、柯西積分定理、留數定理、波爾查諾–魏爾斯特拉斯定理、控制收斂定理、哈恩–巴拿赫定理、里斯表示定理、傅立葉逆變換定理、皮卡–林德洛夫定理、龐加萊–本迪克森定理、最大模原理、柯西–科瓦列夫斯卡婭定理、諾特定理、KKT 條件、魏爾斯特拉斯逼近定理、巴拿赫不動點定理、閉圖像定理、黎曼映射定理、貝爾綱定理、克萊因–米爾曼定理、普朗歇爾定理、伯克霍夫遍歷定理、算術基本定理、歐幾里得質數無窮定理、質數定理、費馬小定理、中國剩餘定理、二次互反律、費馬大定理、歐拉總數定理、威爾遜定理、貝祖定理、狄利克雷定理、羅斯定理、林德曼–魏爾斯特拉斯定理、歐拉多面體公式、布勞威爾不動點定理、龐加萊猜想、烏雷松引理、蒂茨擴張定理、吉洪諾夫定理、塞弗特–范坎彭定理、毛球定理、博蘇克–烏拉姆定理、阿蒂亞–辛格指標定理、哥德爾不完備定理、哥德爾完備性定理、康托爾定理、策梅洛良序定理、鴿籠原理、拉姆齊定理、四色定理、最大流最小割定理、大數法則、中央極限定理、貝氏定理、夏農通道編碼定理、拉東–尼科迪姆定理、克拉美–羅下界、鞅收斂定理、伊藤引理、霍爾婚配定理、容斥原理、庫拉托夫斯基定理、主定理、停機問題不可判定性、庫克–萊文定理、納什均衡存在定理、迪爾沃斯定理、夏農信源編碼定理。',
)

if __name__ == '__main__':
    run(BOOK)
