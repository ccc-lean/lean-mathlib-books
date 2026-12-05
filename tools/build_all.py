#!/usr/bin/env python3
"""build_all —— 產生 book/index.html（所有書籍的總目錄）。

用法：
    python3 tools/build_all.py            # 只產生總目錄
    python3 tools/build_all.py --all      # 順便重建所有書

總目錄會自動讀取每一本書的 config.json（書名、說明、章節數），
所以新增一本書只要在 book/<book>/ 放好 config.json 與 build.py，
再把書名加到 BOOKS 清單即可。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOKS_ROOT = os.environ.get('BOOKS_ROOT', os.path.join(ROOT, 'book'))

# 全部書籍（順序即總目錄的排列順序）
BOOKS = [
    ('leanbook', 'Lean 4 詳解', '命題即型別，證明即程式。', '數學 · Lean'),
    ('mathlib', 'mathlib', '整個數學體系在 mathlib 裡是怎麼被組織起來的。', '數學 · mathlib'),
    ('axioms', '公理之書', '各領域的公理：為何如此設計、歷史沿革、反例與進化。', '數學 · 公理'),
    ('theorems', '定理之書', '一百個重量級數學定理：敘述、動機與 mathlib 對照。', '數學 · 定理'),
    ('algebra', '代數學', '把「怎麼算」換成「遵守什麼律」。', '數學 · 代數'),
    ('geometry', '幾何學', '把點變成數之後，畢氏定理只是一行代數。', '數数学 · 幾何'),
    ('calculus', '微積分', '從導數到黎曼積分，順帶把極限與完備性講清楚。', '數學 · 微積分'),
    ('probstat', '機率統計', '整個機率論只有五條公理，其餘全是推論。', '數學 · 機率統計'),
    ('linalg', '線性代數', '唯一性定理是樞紐：行列式由兩條性質唯一決定。', '數學 · 線性代數'),
    ('logic', '邏輯學', '從命題到形式化。', '數學 · 邏輯'),
    ('sets', '集合論', '所有數學的共同語言：外延性、單射、對角線法。', '數學 · 集合論'),
    ('analysis', '分析學', '把「趨近」變成可以計算的東西。', '數學 · 分析'),
    ('measure', '測度論', '先給上界，再問哪些集合的切分是精確的。', '數學 · 測度論'),
    ('toc', '計算理論', '機械地遵循規則，能做什麼，不能做什麼。', '數學 · 計算理論'),
    ('cattheory', '範疇論', '把「有哪些東西、它們怎麼連」本身當成研究對象。', '數學 · 範疇論'),
    ('complex', '複分析', '複變函數論：把區域內的訊息搬到邊界上。', '數學 · 複分析'),
    ('funcana', '泛函分析', '從 σ-代數與測度出發，收束在傅立葉分析。', '數學 · 泛函分析'),
    ('noneuclid', '非歐幾何', '把歐幾里得五公設的第五條拿掉，世界不會塌掉——它會變成另一個世界。', '數學 · 非歐幾何'),
    ('diffgeo', '微分幾何', '把「局部像歐氏空間」這件事，做到能算出曲率為止。', '數學 · 微分幾何'),
    ('ode', '微分方程', '把「未知函數」放進方程裡去，然後看它怎麼動。', '數學 · 微分方程'),
    ('veccalc', '向量微積分', '「微分」與「積分」如何在邊界上相遇。', '數學 · 向量微積分'),
    ('topology', '拓撲學', '什麼情況下兩個空間「看起來一樣」？', '數學 · 拓撲'),
    ('nt', '數論', '從整數的性質一路走到費馬大定理。', '數學 · 數論'),
    ('galois', '伽羅瓦理論', '解方程的問題，被翻譯成了計數子群的問題。', '數學 · 伽羅瓦理論'),
]


TEMPLATE = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="stylesheet" href="common.css">
<script src="common.js" defer></script>
</head>
<body>

<header>
  <h1>數學電子書</h1>
  <span class="sub">以數學為主體、Lean 形式化為參照</span>
  <span class="spacer"></span>
  <button class="btn" id="themeBtn">切換深色</button>
</header>

<div class="layout">
<main id="main">
<div class="prose">

<section class="sec" id="intro">
  <div class="hero">
    <h2>數學電子書</h2>
    <p class="tagline">同一批定理，兩個版本：給人讀的，和給機器檢查的。</p>
    <div class="row">
      <a class="btn current" href="#books">看全部書籍</a>
    </div>
  </div>

  <p class="lead-in">每一本書的正文都是<strong>純數學</strong>：定義、定理、證明的想法。
  旁邊附上的 Lean 版本<strong>預設收合</strong>——想確認「這話到底對不對」時才打開。
  程式碼逐字取自 <code>mathlib</code> 與 Lean 核心原始碼，與原始碼完全一致。</p>
</section>

<section class="sec" id="books">
  <h2>書籍 __COUNT__ 本</h2>
  <div class="body">
    <div class="cards">
__CARDS__
    </div>
  </div>
</section>

<section class="sec" id="howto">
  <h2>怎麼用 說明</h2>
  <div class="body">
    <div class="howto" style="margin:0">
      <h3>每一本書都一樣的規則</h3>
      <ul>
        <li><strong>數學優先</strong>：正文只有數學，沒有 Lean 語法教學。</li>
        <li><strong>點選才對照</strong>：每個「▸ 對照：…」區塊預設收合；
        右上角有「展開／收合本章 Lean 程式碼」的一鍵切換。</li>
        <li><strong>由淺入深</strong>：每章都有「本章要點」複習。</li>
        <li><strong>可驗證</strong>：程式碼逐字取自 <code>mathlib</code> 與 Lean 核心，
        並在頁面上連回 GitHub 的原始檔案。</li>
      </ul>
    </div>
  </div>
</section>

</div>
</main>

<aside class="side">
  <h3>本書目錄</h3>
  <nav class="toc" id="toc"></nav>
  <hr>
  <h3>全部書籍</h3>
  <nav class="toc" id="chaplist">__BOOKLIST__</nav>
</aside>
</div>

</body>
</html>
'''


def load_config(key):
    path = os.path.join(BOOKS_ROOT, key, 'config.json')
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def card(key, title, desc, nch, tag, idx, ready):
    todo = '' if ready else '<p class="todo">（撰寫中）</p>'
    return '''  <a class="card" href="%s/index.html">
    <div class="card-head"><span class="n">%02d</span><span class="t">%s</span></div>
    <div class="card-body">%s%s</div>
    <div class="card-foot"><span class="tag">%s</span><span class="tag">%s</span>
      <span class="go">開始閱讀 →</span></div>
  </a>''' % (key, idx, title, desc, todo, tag, nch)


def build():
    cards = []
    booklist = []
    for i, (key, title, desc, tag) in enumerate(BOOKS):
        cfg = load_config(key)
        nch = '%d 章' % len(cfg['chapters']) if cfg else '—'
        if cfg:
            title = cfg.get('title', title)
            desc = cfg.get('desc', desc)
            title = '%s：%s' % (title, cfg['subtitle']) if cfg.get('subtitle') else title
        ready = cfg is not None and os.path.exists(
            os.path.join(BOOKS_ROOT, key, 'index.html'))
        cards.append(card(key, title, desc, nch, tag, i + 1, ready))
        booklist.append('<a href="%s/index.html"><span class="n">▤</span>%s</a>' % (key, title))

    page = (TEMPLATE
            .replace('__TITLE__', '數學電子書')
            .replace('__DESC__', '以數學為主體、Lean 形式化為參照的教科書系列')
            .replace('__COUNT__', str(len(BOOKS)))
            .replace('__CARDS__', '\n'.join(cards))
            .replace('__BOOKLIST__', '\n'.join(booklist)))
    out = os.path.join(BOOKS_ROOT, 'index.html')
    open(out, 'w', encoding='utf-8').write(page)
    print('wrote', out, len(page), 'bytes')


if __name__ == '__main__':
    if '--all' in sys.argv:
        for key, _, _, _ in BOOKS:
            path = os.path.join(BOOKS_ROOT, key, 'build.py')
            if os.path.exists(path):
                os.system('%s %s' % (sys.executable, path))
    build()
