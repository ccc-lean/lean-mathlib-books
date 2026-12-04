#!/usr/bin/env python3
"""片段對應的輔助工具：看片段原本的內容、搜尋 mathlib 候選。

用法：
    python3 tools/snippet_context.py <book> [key ...]   # 列出片段的原始內容
    python3 tools/snippet_context.py --search <regex>    # 在 mathlib 搜尋宣告
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOKS = os.path.join(ROOT, 'html')
MATHLIB_DIR = os.environ.get('MATHLIB_DIR', '/Users/Shared/ccc/github/mathlib4')
MINILIB_DIR = os.environ.get('MINILIB_LEAN_DIR',
                              '/Users/Shared/ccc/project/lean-minilib-1.165/Minilib')

sys.path.insert(0, HERE)
import leanhl   # noqa: E402

INDEX = os.path.join(HERE, 'mathlib_index.json')


def load_book(book):
    path = os.path.join(BOOKS, book, 'snippets.py')
    spec = importlib.util.spec_from_file_location('snip_' + book, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.S


def minilib_text(mod, start_re, end_re):
    """從 Minilib 原始碼抽出片段（若 Minilib 原始碼還在）。"""
    path = os.path.join(MINILIB_DIR, mod + '.lean')
    if not os.path.isfile(path):
        return None
    ls = open(path, encoding='utf-8').read().split('\n')
    try:
        hits = [i for i, l in enumerate(ls, 1) if re.search(start_re, l)]
        if len(hits) != 1:
            return None
        a = hits[0]
    except Exception:
        return None
    # 終點：下一個頂層宣告之前
    DECL = re.compile(r'^(theorem|lemma|def|abbrev|instance|structure|class|axiom|'
                      r'noncomputable|protected|private|opaque|partial|end|namespace)')
    b = len(ls)
    for i in range(a, len(ls)):
        if DECL.match(ls[i]):
            b = i
            break
    return '\n'.join(ls[a - 1:b]).rstrip()


def mathlib_search(pattern, limit=40):
    idx = json.load(open(INDEX))
    rx = re.compile(pattern)
    hits = []
    for name, recs in idx.items():
        if rx.search(name):
            for path, line, ns, bare, qual in recs:
                hits.append((qual, ns, path, line))
    hits.sort()
    return hits[:limit]


def main():
    args = sys.argv[1:]
    if args and args[0] == '--search':
        for qual, ns, path, line in mathlib_search(args[1]):
            print('%-70s %-24s %s:%d' % (qual, ns or '-', path, line))
        return

    book = args[0]
    keys = args[1:]
    S = load_book(book)
    for key, spec in S.items():
        if keys and key not in keys:
            continue
        mod, start_re = spec[0], spec[1]
        print('=' * 78)
        print('KEY: %s   (Minilib module: %s)' % (key, mod))
        print('--- 原片段內容 ---')
        txt = minilib_text(mod, start_re, spec[2] if len(spec) > 2 else '@decl')
        if txt is None:
            print('（Minilib 原始碼不在 %s，無法顯示）' % MINILIB_DIR)
        else:
            print(txt)


if __name__ == '__main__':
    main()
