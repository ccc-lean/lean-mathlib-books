#!/usr/bin/env python3
"""把各本書的 snippets.py 從 Minilib 模組對應到 mathlib 檔案。

做法：
  1. 從 snippet 的起點 regex 抽出「宣告名」（例如 ``^theorem lim_add`` → ``lim_add``）。
  2. 在 mathlib 的宣告索引裡找同名（或帶 namespace 前綴）的宣告。
  3. 產生新的 spec：(mathlib 檔案路徑, 起點 regex, 終點 regex)。

找不到的會列在報告裡，交人工指定對應的 mathlib 宣告。
"""
import argparse
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOKS = os.path.join(ROOT, 'html')

INDEX = '/tmp/mathlib_ns_index.json'
OUT_INDEX = os.path.join(HERE, 'mathlib_index.json')

DECL_KW = {'theorem', 'lemma', 'def', 'abbrev', 'instance', 'structure', 'class',
           'noncomputable', 'protected', 'private', 'opaque', 'partial', 'axiom'}


def build_index():
    import collections
    DECL = re.compile(
        r"^\s*(?:@\[[^\]]*\]\s*)?"
        r"(?:private\s+|protected\s+|noncomputable\s+|partial\s+|unsafe\s+|scoped\s+)*"
        r"(?:theorem|lemma|def|abbrev|instance|structure|class)\s+"
        r"([A-Za-z_][A-Za-z0-9_'.]*)")
    NS = re.compile(r"^namespace\s+([A-Za-z_][A-Za-z0-9_'.]*)")
    END = re.compile(r"^end\s")
    idx = collections.defaultdict(list)
    for dp, dn, fn in os.walk('Mathlib'):
        for f in fn:
            if not f.endswith('.lean'):
                continue
            p = os.path.join(dp, f)
            stack = []
            for i, line in enumerate(open(p, encoding='utf-8'), 1):
                m = NS.match(line)
                if m:
                    stack.append(m.group(1))
                    continue
                if END.match(line):
                    if stack:
                        stack.pop()
                    continue
                m = DECL.match(line)
                if m:
                    raw = m.group(1)
                    bare = raw.split('.')[-1]
                    ns = '.'.join(stack)
                    qual = (ns + '.' + bare) if ns else bare
                    rec = (p, i, ns, bare, qual)
                    idx[qual].append(rec)
                    if qual != bare:
                        idx[bare].append(rec)
    return {k: sorted(set(v)) for k, v in idx.items()}


def decl_name(start_re):
    """從起點 regex 猜宣告名。

    例：``r'^theorem lim_add \\{f g`` → ``lim_add``
        ``r'^noncomputable def exp \\(x'`` → ``exp``
    """
    s = start_re
    # 去掉 regex 的跳脫與跳脫括號
    s = s.replace('\\{', ' ').replace('\\(', ' ').replace('\\)', ' ')
    # 取所有識別子 token
    toks = re.findall(r"[A-Za-z_][A-Za-z0-9_'.]*", s)
    # 找宣告關鍵字，之後第一個 token 就是名字
    for i, t in enumerate(toks):
        if t in DECL_KW:
            for j in range(i + 1, len(toks)):
                if toks[j] not in DECL_KW:
                    return toks[j]
    # 沒有關鍵字：取最後一個 token
    for t in reversed(toks):
        if t not in DECL_KW:
            return t
    return None


def candidates(name, index):
    """在索引裡找候選檔案（依「專屬度」排序：名字愈長愈具體愈好）。"""
    hits = index.get(name, [])
    if hits:
        return hits
    # 嘗試縮短 namespace 前綴
    if '.' in name:
        parts = name.split('.')
        for cut in range(len(parts) - 1, 0, -1):
            sub = '.'.join(parts[cut:])
            if sub in index:
                return index[sub]
    return []


def anchor_for(rec):
    """由索引紀錄產生起點錨點。

    rec = (file, line, namespace, bare, qualified)
    """
    path, line, ns, bare, qual = rec
    if ns:
        return '@ns=%s>%s' % (ns, bare)
    return r'^\s*(?:theorem|lemma|def|abbrev|instance|structure|class)\s+%s(?![\w.\'])' % re.escape(bare)


def best_rec(name, index):
    """挑一個最合適的候選：優先 namespace 與名字尾段相符者。"""
    hits = candidates(name, index)
    if not hits:
        return None
    if len(hits) == 1:
        return hits[0]
    # 分數：qualified 名與查詢名越接近越好
    def score(rec):
        qual = rec[4]
        s = 0
        if qual == name:
            s += 100
        elif qual.endswith('.' + name):
            s += 60
        elif name.endswith('.' + qual):
            s += 60
        else:
            s += 20
        if rec[2]:
            s += 5
        return s
    return sorted(hits, key=lambda r: (-score(r), r[0], r[1]))[0]


def load_book(path):
    spec = importlib.util.spec_from_file_location('snip_' + os.path.basename(path), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.S


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('books', nargs='*', help='書名（預設全部）')
    ap.add_argument('--build-index', action='store_true')
    ap.add_argument('--emit', help='輸出某本書的自動對應表 JSON')
    args = ap.parse_args()

    if args.build_index or not os.path.exists(OUT_INDEX):
        cwd = os.getcwd()
        mb = os.environ.get('MATHLIB_DIR', '/Users/Shared/ccc/github/mathlib4')
        os.chdir(mb)
        idx = build_index()
        os.chdir(cwd)
        json.dump(idx, open(OUT_INDEX, 'w'))
        print('index: %d names' % len(idx))
        return

    if args.emit:
        emit_mapping(args.emit, '/tmp/map_%s.json' % args.emit)
        return

    index = json.load(open(OUT_INDEX))
    names = args.books or sorted(
        d for d in os.listdir(BOOKS)
        if os.path.isfile(os.path.join(BOOKS, d, 'snippets.py')))

    report = {}
    for book in names:
        path = os.path.join(BOOKS, book, 'snippets.py')
        if not os.path.isfile(path):
            continue
        S = load_book(path)
        found, missing = [], []
        for key, spec in S.items():
            name = decl_name(spec[1])
            rec = best_rec(name, index) if name else None
            if rec:
                found.append((key, name, rec))
            else:
                missing.append((key, name, spec[0]))
        report[book] = {'found': found, 'missing': missing}
        print('%-10s %4d found  %4d missing' % (book, len(found), len(missing)))
    json.dump(report, open('/tmp/migration_report.json', 'w'), indent=1, ensure_ascii=False)


def emit_mapping(book, out_path):
    """把自動找到的部分輸出成對應表 JSON（人工只需補剩下的）。"""
    index = json.load(open(OUT_INDEX))
    report = json.load(open('/tmp/migration_report.json'))
    m = {}
    for key, name, rec in report[book]['found']:
        path, line, ns, bare, qual = rec
        m[key] = {'file': path, 'name': qual,
                  'anchor': anchor_for(rec),
                  'namespace': ns}
    json.dump(m, open(out_path, 'w'), indent=1, ensure_ascii=False)
    print('wrote', out_path, len(m), 'entries')


if __name__ == '__main__':
    main()
