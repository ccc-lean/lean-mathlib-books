#!/usr/bin/env python3
"""mlib —— mathlib 片段的「一站式」工具。

它把四件事綁在一起：

1. **索引**：掃描 mathlib4 的 ``Mathlib/**/*.lean``，建立
   「限定名 → 宣告位置」的索引（``mathlib_index.json``）。
2. **搜尋**：依名稱片段／正則找出 mathlib 裡對應的宣告。
3. **解析**：把一個 mathlib 宣告名（例如 ``MeasureTheory.Measure.restrict_apply``）
   轉成 bookkit 能用的片段規格
   ``(檔案, 起點 regex, 終點 regex)``。
4. **驗證**：確認片段真的抽得出來，而且頁面上的 ``{{lean:key}}``
   都有對應的片段。

片段一律用 **regex 錨點** 而不是行號定位，因此 mathlib 重構、
插入／刪除行都不會讓書頁失效。

用法::

    python3 tools/mlib.py find "sqrt"                 # 搜尋宣告
    python3 tools/mlib.py find --re "Tendsto\\..*add" # 以正則搜尋
    python3 tools/mlib.py resolve Real.sqrt           # 解析成片段規格
    python3 tools/mlib.py emit <book> <mapping.json>  # 產生 snippets.py
    python3 tools/mlib.py verify <book>               # 驗證片段與頁面佔位符
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOKS = os.environ.get('BOOKS_ROOT', os.path.join(ROOT, 'book'))
MATHLIB_DIR = os.environ.get('MATHLIB_DIR', '/Users/Shared/ccc/github/mathlib4')
INDEX_PATH = os.path.join(HERE, 'mathlib_index.json')
CORE_INDEX_PATH = os.path.join(HERE, 'core_index.json')

DECL_KW = (r'(?:theorem|lemma|def|abbrev|instance|structure|class|inductive'
            r'|axiom|opaque)')
DECL_RE = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?"
    r"(?:private\s+|protected\s+|noncomputable\s+|partial\s+|unsafe\s+|scoped\s+|nonrec\s+)*"
    r"(theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\s+"
    r"([A-Za-z_][A-Za-z0-9_'.₀-₉]*)")
NS_RE = re.compile(r"^namespace\s+([A-Za-z_][A-Za-z0-9_'.]*)")
END_RE = re.compile(r"^end\s")


# ------------------------------------------------------------------ 索引
def build_index():
    """掃描 mathlib，建立 {限定名: [(檔案, 行號, namespace, 裸名, 限定名)]}。"""
    import collections
    idx = collections.defaultdict(list)
    for dp, dn, fn in os.walk(os.path.join(MATHLIB_DIR, 'Mathlib')):
        for f in sorted(fn):
            if not f.endswith('.lean'):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, MATHLIB_DIR)
            stack = []
            with open(p, encoding='utf-8') as fh:
                for i, line in enumerate(fh, 1):
                    m = NS_RE.match(line)
                    if m:
                        stack.append(m.group(1))
                        continue
                    if END_RE.match(line):
                        if stack:
                            stack.pop()
                        continue
                    m = DECL_RE.match(line)
                    if m:
                        raw = m.group(2)
                        bare = raw.split('.')[-1]
                        ns = '.'.join(stack)
                        qual = (ns + '.' + bare) if ns else bare
                        rec = (rel, i, ns, bare, qual)
                        idx[qual].append(rec)
                        if qual != bare:
                            idx[bare].append(rec)
    return {k: sorted(set(v)) for k, v in idx.items()}


def build_core_index():
    """掃描 Lean 核心（toolchain 的 Init/），索引前綴為 ``core:``。"""
    import collections
    sys.path.insert(0, HERE)
    from leanhl import CORE_DIR
    if not CORE_DIR:
        return {}
    idx = collections.defaultdict(list)
    skip = {'Meta', 'Internal', 'System', 'Grind', 'GrindInstances'}
    files = []
    for dp, dn, fn in os.walk(os.path.join(CORE_DIR, 'Init')):
        dn[:] = [d for d in dn if d not in skip]
        for f in sorted(fn):
            if f.endswith('.lean'):
                files.append((os.path.join(dp, f),
                              os.path.relpath(os.path.join(dp, f), CORE_DIR)))
    for p, rel in files:
        stack = []
        with open(p, encoding='utf-8') as fh:
            for i, line in enumerate(fh, 1):
                m = NS_RE.match(line)
                if m:
                    stack.append(m.group(1))
                    continue
                if END_RE.match(line):
                    if stack:
                        stack.pop()
                    continue
                m = DECL_RE.match(line)
                if m:
                    raw = m.group(2)
                    bare = raw.split('.')[-1]
                    ns = '.'.join(stack)
                    qual = (ns + '.' + bare) if ns else bare
                    rec = (rel, i, ns, bare, qual)
                    for key in ('core:' + qual, 'core:' + bare):
                        idx[key].append(rec)
    return {k: sorted(set(v)) for k, v in idx.items()}


def core_index(rebuild=False):
    if rebuild or not os.path.exists(CORE_INDEX_PATH):
        idx = build_core_index()
        json.dump(idx, open(CORE_INDEX_PATH, 'w'))
        print('core index: %d names' % len(idx))
        return idx
    return json.load(open(CORE_INDEX_PATH))


def index(rebuild=False):
    if rebuild or not os.path.exists(INDEX_PATH):
        idx = build_index()
        json.dump(idx, open(INDEX_PATH, 'w'))
        print('index rebuilt: %d names' % len(idx))
        return idx
    return json.load(open(INDEX_PATH))


# ------------------------------------------------------------------ 搜尋
def find(query, limit=30, regex=False):
    """搜尋 mathlib 宣告。回傳 [(限定名, namespace, 檔案, 行號)]。"""
    idx = index()
    if regex:
        rx = re.compile(query)
        names = [n for n in idx if rx.search(n)]
    else:
        q = query.lower()
        names = [n for n in idx if q in n.lower()]
    out = []
    for n in names:
        for rec in idx[n]:
            out.append((rec[4], rec[2], rec[0], rec[1]))
    out.sort(key=lambda r: (r[0], r[2], r[3]))
    return out[:limit]


def candidates(query):
    """列出所有可能的宣告（依相似度排序）。"""
    idx = index()
    if query.startswith('core:'):
        cidx = core_index()
        out = []
        rx = re.compile(query[5:]) if regex else None
        for name, recs in cidx.items():
            if (rx.search(name[5:]) if rx else query[5:].lower() in name[5:].lower()):
                for rec in recs:
                    out.append((rec[4], rec[2], 'core:' + rec[0], rec[1]))
        out.sort()
        return out[:limit]
    q = query.lower()
    out = []
    for name, hits in idx.items():
        if name.lower() == q:
            score = 0
        elif name.lower().endswith('.' + q):
            score = 1
        elif q in name.lower():
            score = 2
        else:
            continue
        for rec in hits:
            out.append((score, len(rec[2]), rec))
    out.sort(key=lambda t: (t[0], t[1], t[2][0], t[2][1]))
    return [t[2] for t in out]


def resolve(query, must=None):
    """把名字解析成 mathlib 裡最合適的一個宣告。

    回傳 (檔案, 行號, namespace, 裸名, 限定名) 或 None。

    ``must`` 可指定 namespace（例如 ``'MeasureTheory.Measure'``），
    這時只會在該 namespace 底下找。
    """
    idx = index()
    if query.startswith('core:'):
        hits = core_index().get(query)
        if hits:
            # 優先選「頂層」（沒有 namespace）的宣告，其次 namespace 最短者
            return sorted(hits, key=lambda r: (0 if not r[2] else 1,
                                               len(r[2]), r[0], r[1]))[0]
        return None
    if must:
        key = '%s.%s' % (must, query) if '.' not in query else query
        hits = idx.get(key)
        if hits:
            return sorted(hits, key=lambda r: (r[0], r[1]))[0]
        query = key
    if query in idx:
        hits = idx[query]
        exact = [r for r in hits if r[4] == query]
        if exact:
            return sorted(exact, key=lambda r: (r[0], r[1]))[0]
        return sorted(hits, key=lambda r: (len(r[2]), r[0], r[1]))[0]
    cands = candidates(query)
    if not cands:
        return None
    return cands[0]


def anchor_for(rec):
    """由索引紀錄產生起點錨點。"""
    path, line, ns, bare, qual = rec
    if path.startswith('Init/'):
        mods = (r'(?:protected\s+|private\s+|noncomputable\s+|partial\s+|'
                r'unsafe\s+|scoped\s+|nonrec\s+)*')
        dotted = r'(?:[A-Za-z_][A-Za-z0-9_\']*\.)*'
        return (r'^\s*(?:@\[[^\]]*\]\s*)?%s%s\s+%s%s(?![\w.\'])'
                % (mods, DECL_KW, dotted, bare))
    if ns:
        return '@ns=%s>%s' % (ns, bare)
    return r'^\s*%s\s+%s(?![\w.\'])' % (DECL_KW, bare)


def spec_for(query):
    """回傳 bookkit 片段規格 (檔案, 起點 regex, 終點 regex) 或 None。"""
    rec = resolve(query)
    if not rec:
        return None
    path = rec[0]
    if path.startswith('Init/'):
        path = 'core:' + path[:-len('.lean')]
    return (path, anchor_for(rec), '@decl')


# ------------------------------------------------------------------ 產生 snippets.py
HEADER = '''# -*- coding: utf-8 -*-
"""《%s》的 Lean 片段索引表。

每個片段 = (mathlib 檔案路徑, 起點 regex, 終點 regex)。

程式碼**逐字**取自 mathlib 原始碼，並在頁面上連回 mathlib GitHub 檔案；
用 regex 錨點而非行號定位，因此 mathlib 重構不會讓書頁失效。
"""
S = {}

'''


def emit(book, mapping):
    """mapping: {key: {"name": "Real.sqrt"} 或 {"file":..., "start":..., "end":...}}"""
    lines = []
    missing = []
    for key in sorted(mapping):
        info = mapping[key]
        if 'name' in info:
            rec = resolve(info['name'])
            if not rec:
                missing.append((key, info['name']))
                continue
            path = rec[0]
            if path.startswith('Init/'):
                path = 'core:' + path[:-len('.lean')]
            spec = (path, anchor_for(rec), '@decl')
        else:
            spec = (info['file'], info['start'], info.get('end', '@decl'))
        lines.append("S[%r] = (%r,\n                   %r,\n                   %r)"
                     % (key, spec[0], spec[1], spec[2]))
    if missing:
        print('找不到 %d 個宣告：' % len(missing))
        for k, n in missing:
            print('  !', k, '->', n)
    path = os.path.join(BOOKS, book, 'snippets.py')
    open(path, 'w', encoding='utf-8').write(HEADER % book + '\n'.join(lines) + '\n')
    print('wrote', path, len(lines), 'snippets')
    return missing


# ------------------------------------------------------------------ 驗證
def load_snippets(book):
    path = os.path.join(BOOKS, book, 'snippets.py')
    spec = importlib.util.spec_from_file_location('snip_' + book, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.S


def verify(book, verbose=False):
    """驗證：片段抽得出來 + 頁面佔位符都有對應片段（並回報沒被用到的片段）。"""
    sys.path.insert(0, HERE)
    from leanhl import snippet_loc
    S = load_snippets(book)
    errors = []
    for key, spec in sorted(S.items()):
        mod, start, end = spec[0], spec[1], spec[2]
        opts = spec[3] if len(spec) > 3 else {}
        try:
            raw, a, b = snippet_loc(mod, start, end, opts.get('end_occ', 1),
                                    opts.get('trim', True), opts.get('start_occ'))
        except SystemExit as e:
            errors.append('%s: %s' % (key, e))
            continue
        if not raw.strip():
            errors.append('%s: 片段是空的' % key)
        if verbose:
            print('OK %-30s %-60s %s:%d-%d (%d 行)'
                  % (key, os.path.basename(mod), mod, a, b, len(raw.split('\n'))))
    used = set()
    srcdir = os.path.join(BOOKS, book, 'src')
    if os.path.isdir(srcdir):
        for f in sorted(os.listdir(srcdir)):
            if not f.endswith('.html'):
                continue
            txt = open(os.path.join(srcdir, f), encoding='utf-8').read()
            for m in re.finditer(r'\{\{lean:([A-Za-z0-9_]+)', txt):
                used.add(m.group(1))
                if m.group(1) not in S:
                    errors.append('%s: 頁面用了未定義的片段 %s' % (f, m.group(1)))
    unused = sorted(set(S) - used)
    if unused:
        print('（未被頁面使用：%s）' % ', '.join(unused))
    return errors, used, unused


# ------------------------------------------------------------------ CLI
def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    cmd = args[0]
    if cmd == 'index':
        index(rebuild='--rebuild' in args)
        core_index(rebuild='--rebuild' in args)
    elif cmd == 'find':
        if args[1] == '--re':
            for qual, ns, path, line in find(args[2], limit=60, regex=True):
                print('%-72s %-26s %s:%d' % (qual, ns or '-', path, line))
        else:
            for qual, ns, path, line in find(args[1], limit=60):
                print('%-72s %-26s %s:%d' % (qual, ns or '-', path, line))
    elif cmd == 'resolve':
        for q in args[1:]:
            rec = resolve(q)
            print(q, '->', rec)
    elif cmd == 'emit':
        book = args[1]
        mapping = json.load(open(args[2], encoding='utf-8'))
        missing = emit(book, mapping)
        sys.exit(1 if missing else 0)
    elif cmd == 'verify':
        book = args[1]
        errors, used, unused = verify(book, verbose='-v' in args)
        if errors:
            print('\n%d 個問題：' % len(errors))
            for e in errors:
                print('  !', e)
            sys.exit(1)
        print('OK：%d 個片段、%d 個佔位符全部通過' % (len(load_snippets(book)), len(used)))
    else:
        print('未知指令：%s' % cmd)


if __name__ == '__main__':
    main()
