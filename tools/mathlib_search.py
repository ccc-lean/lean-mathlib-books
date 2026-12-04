#!/usr/bin/env python3
"""mathlib 宣告搜尋工具（開發用）。

用法：
    python3 tools/mathlib_search.py "Tendsto.add"      # 依名稱找宣告
    python3 tools/mathlib_search.py --grep "lebesgue.*measure"
"""
import os
import re
import sys

MATHLIB_DIR = os.environ.get('MATHLIB_DIR', '/Users/Shared/ccc/github/mathlib4')

DECL = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?"
    r"(?:private\s+|protected\s+|noncomputable\s+|partial\s+|unsafe\s+|scoped\s+)*"
    r"(theorem|lemma|def|abbrev|instance|structure|class)\s+"
    r"([A-Za-z_][A-Za-z0-9_'.]*)")


def iter_decls():
    for dp, dn, fn in os.walk(os.path.join(MATHLIB_DIR, 'Mathlib')):
        for f in fn:
            if not f.endswith('.lean'):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, MATHLIB_DIR)
            for i, line in enumerate(open(p, encoding='utf-8'), 1):
                m = DECL.match(line)
                if m:
                    yield m.group(2), m.group(1), rel, i, line.rstrip()


def main():
    args = sys.argv[1:]
    if args and args[0] == '--grep':
        pat = re.compile(args[1])
        n = 0
        for name, kind, rel, line, raw in iter_decls():
            if pat.search(name) or pat.search(raw):
                print('%-58s %-10s %s:%d' % (name, kind, rel, line))
                n += 1
                if n >= 200:
                    print('... (more)')
                    break
        return
    for q in args:
        qn = q.replace('.', r'\.').replace('*', '.*')
        pat = re.compile('(^|\\.)' + qn + '$')
        found = [(n, k, r, l) for n, k, r, l, _ in iter_decls()
                 if pat.search(n) or n.endswith('.' + q)]
        for n, k, r, l in found[:40]:
            print('%-70s %-10s %s:%d' % (n, k, r, l))
        if not found:
            print('!! 找不到：%s' % q)


if __name__ == '__main__':
    main()
