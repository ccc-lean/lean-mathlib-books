#!/usr/bin/env python3
"""把「片段對應表」（JSON）轉成 snippets.py，並驗證每個片段真的抽得出來。

對應表格式：
    {
      "key": {"file": "Mathlib/....lean", "name": "Tendsto.comp"},
      ...
    }

用法：
    python3 tools/apply_mapping.py <book> mapping.json          # 產生 snippets.py
    python3 tools/apply_mapping.py <book> mapping.json --check  # 只驗證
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

sys.path.insert(0, HERE)
from leanhl import resolve_path, snippet_loc   # noqa: E402

DECL_KW = r'(?:theorem|lemma|def|abbrev|instance|structure|class)'


def start_regex(info):
    """產生能唯一命中 mathlib 宣告的起點 regex。

    對應表可給 ``anchor``（例如 ``@ns=Real>deriv_sin``），
    否則依宣告名自動產生。
    """
    if info.get('anchor'):
        return info['anchor']
    n = re.escape(info['name'])
    return r'^\s*%s\s+%s(?![\w.\'])' % (DECL_KW, n)


def check(book, mapping, verbose=False):
    sys.path.insert(0, os.path.join(BOOKS, book))
    spec = importlib.util.spec_from_file_location('snip_' + book,
                                                  os.path.join(BOOKS, book, 'snippets.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    S = mod.S

    errors = []
    out = {}
    for key, info in mapping.items():
        if key not in S:
            errors.append('%s: 片段鍵不存在於 snippets.py' % key)
            continue
        path = os.path.join(MATHLIB_DIR, info['file'])
        if not os.path.isfile(path):
            errors.append('%s: 找不到檔案 %s' % (key, info['file']))
            continue
        mod_id = info['file']
        rx = start_regex(info)
        try:
            raw, a, b = snippet_loc(mod_id, rx, '@decl')
        except SystemExit as e:
            errors.append('%s: %s' % (key, e))
            continue
        bare = info['name'].split('.')[-1]
        if not re.search(r'\b%s\b' % re.escape(bare), raw):
            errors.append('%s: 抽到的內容不含 %s' % (key, info['name']))
            continue
        out[key] = (mod_id, rx, '@decl')
        if verbose:
            print('OK %-28s %-40s %s:%d-%d' % (key, info['name'], info['file'], a, b))
    return out, errors


def write_snippets(book, mapping, out):
    path = os.path.join(BOOKS, book, 'snippets.py')
    header = '''# -*- coding: utf-8 -*-
"""《%s》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。
程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案。
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))), 'tools'))

S = {}

'''
    lines = []
    for key in sorted(out):
        mod, rx, end = out[key]
        lines.append("S[%r] = (%r,\n                   %r,\n                   %r)" % (key, mod, rx, end))
    open(path, 'w', encoding='utf-8').write(header + '\n'.join(lines) + '\n')
    print('wrote', path)


def main():
    book = sys.argv[1]
    mapping = json.load(open(sys.argv[2], encoding='utf-8'))
    verbose = '--check' not in sys.argv
    out, errors = check(book, mapping, verbose)
    if errors:
        print('\n%d 個問題：' % len(errors))
        for e in errors[:60]:
            print('  !', e)
        sys.exit(1)
    print('全部 %d 個片段通過驗證' % len(out))
    if '--check' not in sys.argv:
        write_snippets(book, mapping, out)


if __name__ == '__main__':
    main()
