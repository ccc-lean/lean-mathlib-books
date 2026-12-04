#!/usr/bin/env python3
"""new_book —— 產生一本新書的骨架（build.py、src/index.html、README.md）。

用法：
    python3 tools/new_book.py <book> config.json

config.json 格式：
    {
      "title": "書名",
      "subtitle": "副標",
      "tagline": "首頁的大標題下方那句話",
      "math": "$$首頁的數學式$$",
      "desc": "一句話介紹（用於總目錄）",
      "chapters": [["ch01", "章節標題", "一句話說明"], ...],
      "keypoints": "第 1 章、第 5 章、第 9 章",
      "features": ["第一個特點", "第二個特點", "第三個特點"],
      "foundation": "<p>…</p>"
    }
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOKS = os.environ.get('BOOKS_ROOT', os.path.join(ROOT, 'book'))
TEMPLATE = os.path.join(BOOKS, '_template')


def build_py(key, cfg):
    ch = '\n'.join("    (%r, %r, %r)," % (c[0], c[1], c[2]) for c in cfg['chapters'])
    return '''#!/usr/bin/env python3
"""《%(title)s》——組裝腳本。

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

TITLE = %(title)r
SUBTITLE = %(subtitle)r

# (章節 id, 章節標題, 一句話說明)
CHAPTERS = [
%(ch)s
]

BOOK = Book(
    key=%(key)r,
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    desc=%(desc)r,
)

if __name__ == '__main__':
    run(BOOK)
''' % dict(title=cfg['title'], subtitle=cfg['subtitle'], ch=ch, key=key, desc=cfg['desc'])


def index_html(cfg):
    s = open(os.path.join(TEMPLATE, 'src', 'index.html'), encoding='utf-8').read()
    n = len(cfg['chapters'])
    s = s.replace('<h2>章節 <span class="tag">8 章</span></h2>',
                  '<h2>章節 <span class="tag">%d 章</span></h2>' % n)
    leadin = cfg.get('leadin')
    if not leadin:
        raise SystemExit('config.json 缺少 "leadin"（首頁簡介段落）')
    if '__LEADIN__' not in s:
        raise SystemExit('模板缺少 __LEADIN__ 佔位符')
    s = s.replace('__LEADIN__', leadin)
    s = s.replace('<p>建議從第 1 章一路讀下來；如果只想快速看過全貌，'
                  '第 1 章、第 3 章、第 7 章是三個關鍵點。</p>',
                  '<p>建議從第 1 章一路讀下來；如果只想快速看過全貌，%s。</p>'
                  % cfg.get('keypoints', '第 1 章與最後一章是兩個關鍵點'))
    for ph, val in (('__HEROTITLE__', cfg['title']),
                    ('__HEROTAGLINE__', cfg['tagline']),
                    ('__HEROMATH__', cfg['math'])):
        if ph not in s:
            raise SystemExit('模板缺少 %s 佔位符' % ph)
        s = s.replace(ph, val)
    # 三個特點
    old_features = '''      <li><strong>數學優先。</strong>正文只有數學：公式、定義、證明的想法。
      沒有 Lean 語法教學，也不要求你會寫 Lean。</li>
      <li><strong>由淺入深。</strong>第 1～3 章幾乎不需要任何背景（連真值表都會從頭講）；
      真正的難點（量詞、德摩根律、歸納法、Russell 悖論）都留到後面，
      並且先給直覺再給形式。</li>
      <li><strong>可驗證。</strong>Lean 程式碼逐字取自 <code>Minilib/Logic.lean</code>——
      整個檔案 181 行、<strong>只有一條公理</strong>，其餘全部是定理。
      你可以把「書上的數學」和「機器的檢查」並排放著看。</li>'''
    feats = '\n'.join('      <li>%s</li>' % f for f in cfg.get('features', []))
    s = s.replace(old_features, feats)
    # 基礎
    i = s.find('<section class="sec" id="stack">')
    j = s.find('</section>', i)
    s = s[:i] + '<section class="sec" id="stack">\n  <h2>這本書站在什麼基礎上 <span class="tag">形式化</span></h2>\n  <div class="body">\n' + cfg.get('foundation', '') + '\n  </div>\n' + s[j:]
    return s


def readme(key, cfg):
    rows = '\n'.join('| %s | %s | %s |' % (i + 1, c[1], c[2]) for i, c in enumerate(cfg['chapters']))
    return '''# 《%s》

%s

## 章節

| 章 | 標題 | 一句話 |
|---|---|---|
%s

## 片段來源

所有 Lean 片段都**逐字**取自 mathlib 與 Lean 核心原始碼，並連回 GitHub。
片段由 `tools/mlib.py` 以正則錨點定位，因此上游重構時書頁不會失效。

## 重新產生

```bash
cd book/%s && python3 build.py
python3 tools/mlib.py verify %s -v
```
''' % (cfg['title'], cfg['subtitle'], rows, key, key)


def main():
    key = sys.argv[1]
    cfg = json.load(open(sys.argv[2], encoding='utf-8'))
    d = os.path.join(BOOKS, key)
    os.makedirs(os.path.join(d, 'src'), exist_ok=True)
    open(os.path.join(d, 'build.py'), 'w', encoding='utf-8').write(build_py(key, cfg))
    open(os.path.join(d, 'src', 'index.html'), 'w', encoding='utf-8').write(index_html(cfg))
    open(os.path.join(d, 'README.md'), 'w', encoding='utf-8').write(readme(key, cfg))
    print('created', d)


if __name__ == '__main__':
    main()
