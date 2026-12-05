#!/usr/bin/env python3
"""從 mathlib 原始碼「逐字」抽出 Lean 片段並做語法上色。

設計原則：**程式碼不手抄**。
每個片段用 (檔案路徑, 起點 regex, 終點 regex) 定位，起點必須唯一命中，
終點取從起點往後第一個命中的行。原始碼插入或刪除行時不必重算行號。

用法：
    python3 leanhl.py                 # 自測：列出所有片段
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))     # tools/
ROOT = os.path.dirname(HERE)            # repo 根目錄
BOOKS = os.path.join(ROOT, 'html')      # html/：各本書的所在目錄

# mathlib 原始碼所在位置；片段一律從這裡逐字抽出。
MATHLIB_DIR = os.environ.get(
    'MATHLIB_DIR',
    '/Users/Shared/ccc/github/mathlib4')

# Lean 核心（toolchain）的原始碼位置：以 ``core:`` 前綴的片段會從這裡抽取。
def _find_core_dir():
    import glob
    cands = sorted(glob.glob(os.path.expanduser('~/.elan/toolchains/*/src/lean')))
    for c in cands:
        if os.path.isfile(os.path.join(c, 'Init', 'Core.lean')):
            return c
    return cands[-1] if cands else None


CORE_DIR = _find_core_dir()
CORE_REPO_URL = 'https://github.com/leanprover/lean4/blob/master'

# mathlib 原始碼的 GitHub 網址（用於把每段程式碼連回官網檔案）。
MATHLIB_REPO_URL = os.environ.get(
    'MATHLIB_REPO_URL',
    'https://github.com/leanprover-community/mathlib4')
MATHLIB_BRANCH = os.environ.get('MATHLIB_BRANCH', 'master')

# ---------------------------------------------------------------- 語法上色
KEYWORDS = set("""
theorem def instance class abbrev structure axiom example by exact refine
rw simp intro intros have cases match with induction from at in let do
where section namespace end variable variables universe universes import
open scoped attribute noncomputable protected private opaque partial unsafe
apply constructor calc show decide rfl omega field_simp simp_all subst
try this fun λ forall_ Prop_ if then else return
""".split())

CORE_TYPES = set("""
Prop Type Sort Nat Int Bool True False String List Option Array Prod Sum
Fin Elem Lean.Mem
""".split())

IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_']*")
NUM = re.compile(r"\b\d+\b")


def collect_defined_names(path):
    """收集檔案中定義的名稱（theorem/def/class/abbrev/instance/結構欄位）。"""
    text = open(path, encoding='utf-8').read()
    names = set()
    for m in re.finditer(
            r"^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|partial\s+|private\s+|protected\s+)*"
            r"(theorem|def|abbrev|class|structure|instance)\s+([A-Za-z_][A-Za-z0-9_']*)",
            text, re.M):
        names.add(m.group(2))
    for m in re.finditer(r"^\s{2}([a-zA-Z_][A-Za-z0-9_']*)\s*:", text, re.M):
        names.add(m.group(1))
    for m in re.finditer(r"^\s+(?:@\[[^\]]*\]\s*)?theorem\s+([A-Za-z_][A-Za-z0-9_']*)",
                         text, re.M):
        names.add(m.group(1))
    return names


def _tokenize_line(line, defined):
    out = []
    i, n = 0, len(line)
    while i < n:
        ch = line[i]
        if ch == '-' and line.startswith('--', i):
            out.append((line[i:], 'cm'))
            break
        if ch == '"':
            j = i + 1
            while j < n:
                if line[j] == '\\':
                    j += 2
                    continue
                if line[j] == '"':
                    j += 1
                    break
                j += 1
            out.append((line[i:j], 'str'))
            i = j
            continue
        if ch == '/' and line.startswith('/-', i):
            depth, j = 0, i
            while j < n:
                if line.startswith('/-', j):
                    depth += 1
                    j += 2
                elif line.startswith('-/', j):
                    depth -= 1
                    j += 2
                    if depth == 0:
                        break
                else:
                    j += 1
            else:
                j = n
            out.append((line[i:j], 'cm'))
            i = j
            continue
        m = IDENT.match(line, i)
        if m:
            word = m.group(0)
            if word in KEYWORDS:
                out.append((word, 'kw'))
            elif word in defined:
                out.append((word, 'bi'))
            elif word[:1].isupper() and word not in CORE_TYPES:
                out.append((word, 'bi'))
            else:
                out.append((word, ''))
            i = m.end()
            continue
        m = NUM.match(line, i)
        if m:
            out.append((m.group(0), 'num'))
            i = m.end()
            continue
        out.append((ch, ''))
        i += 1
    return out


def _esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _colorize(text, defined):
    out = []
    for raw, kind in _tokenize_line(text, defined):
        esc = _esc(raw)
        out.append('<span class="%s">%s</span>' % (kind, esc) if kind else esc)
    return ''.join(out)


def highlight(text, defined):
    return '\n'.join(_colorize(line, defined) for line in text.split('\n'))


# ---------------------------------------------------------------- 片段抽取
_CACHE = {}


def resolve_path(module):
    """把片段表裡的模組名稱解析成 mathlib 內的實際檔案路徑。

    接受三種寫法：
      * ``'Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean'``（相對於 mathlib 根目錄）
      * ``'Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic'``（Lean 模組名）
      * ``'Analysis/SpecialFunctions/Trigonometric/Basic'``（相對於 Mathlib/ 之下）
    """
    if module in _CACHE:
        return _CACHE[module]
    if module.startswith('core:'):
        rel = module[5:]
        cands = [os.path.join(CORE_DIR or '', rel),
                 os.path.join(CORE_DIR or '', rel + '.lean')]
        for p in cands:
            if p and os.path.isfile(p):
                _CACHE[module] = p
                return p
        raise SystemExit('找不到 Lean 核心檔案：%s' % module)
    cands = [module,
             module.replace('.', '/') + '.lean',
             os.path.join('Mathlib', module.replace('.', '/') + '.lean'),
             os.path.join('Mathlib', module)]
    for c in cands:
        p = os.path.join(MATHLIB_DIR, c)
        if os.path.isfile(p):
            _CACHE[module] = p
            return p
    raise SystemExit('找不到 mathlib 檔案：%s（試過 %s）'
                     % (module, ', '.join(cands)))


def repo_path(module):
    """片段在 mathlib（或 Lean 核心）repo 內的路徑（給 GitHub 連結用）。"""
    p = resolve_path(module)
    if module.startswith('core:'):
        return os.path.relpath(p, CORE_DIR)
    return os.path.relpath(p, MATHLIB_DIR)


def github_url(module):
    """片段對應的 mathlib（或 Lean 核心）官方檔案網址。

    只連到**檔案**，不帶行號錨點——mathlib 經常重構，行號會失效。
    """
    path = repo_path(module)
    if module.startswith('core:'):
        # Lean 4 倉庫的新版面：核心原始碼放在 src/ 之下（Init/Prelude.lean → src/Init/Prelude.lean）
        return '%s/src/%s' % (CORE_REPO_URL, path)
    return '%s/blob/%s/%s' % (MATHLIB_REPO_URL, MATHLIB_BRANCH, path)


def lines_of(module):
    path = resolve_path(module)
    if path not in _CACHE:
        _CACHE[path] = open(path, encoding='utf-8').read().split('\n')
    return _CACHE[path]


def _find(module, pattern, start_from=1):
    ls = lines_of(module)
    rx = re.compile(pattern)
    hits = [i for i, l in enumerate(ls, 1) if i >= start_from and rx.search(l)]
    return hits


NS_RE = re.compile(r'^namespace\s+([A-Za-z_][A-Za-z0-9_.\']*)')
END_RE = re.compile(r'^end\s')
DECL_LINE_RE = re.compile(
    r'^\s*(?:@\[[^\]]*\]\s*)?'
    r'(?:private\s+|protected\s+|noncomputable\s+|partial\s+|unsafe\s+|scoped\s+|nonrec\s+)*'
    r'(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|axiom|opaque)\s+'
    r'([A-Za-z_][A-Za-z0-9_.\'\u2080-\u2089\u00b0-\u00ff]*)')


def _ns_find(module, namespace, name):
    """找出 `namespace` 底下宣告 `name` 的所有行號。

    錨點寫法：``'@ns=Real>deriv_sin'``——在 ``namespace Real`` 裡找 ``deriv_sin``。
    這解決了 mathlib 中同名宣告出現在多個 namespace（例如 Real / Complex）的問題。
    """
    want = [p for p in namespace.split('.') if p]
    bare = name.split('.')[-1]
    ls = lines_of(module)
    stack = []
    hits = []
    for i, line in enumerate(ls, 1):
        m = NS_RE.match(line)
        if m:
            stack.append(m.group(1))
            continue
        if END_RE.match(line):
            if stack:
                stack.pop()
            continue
        m = DECL_LINE_RE.match(line)
        if m and m.group(1).split('.')[-1] == bare:
            if stack[:len(want)] == want:
                hits.append(i)
    return hits


def _resolve_start(module, start_re):
    """把起點錨點轉成命中行號清單。支援 ``@ns=Namespace>name`` 寫法。"""
    if start_re.startswith('@ns='):
        rest = start_re[4:]
        ns, _, name = rest.partition('>')
        return _ns_find(module, ns, name)
    return _find(module, start_re)


def snippet_loc(module, start_re, end_re, end_occ=1, trim=True, start_occ=None):
    """同 <code>snippet</code>，但一併回傳起點行號（給 GitHub 行號錨點用）。"""
    hits = _resolve_start(module, start_re)
    if start_occ is None:
        if len(hits) != 1:
            raise SystemExit('起點錨點不唯一（%s / %r）：%s' % (module, start_re, hits))
        a = hits[0]
    else:
        if len(hits) < start_occ:
            raise SystemExit('起點錨點找不到（%s / %r）' % (module, start_re))
        a = hits[start_occ - 1]
    if end_re == '@next':
        # 終點：下一個宣告**連同其文件註解**之前
        doc_start, decl_line = _next_decl_start(module, a + 1)
        b = decl_line - 1
    elif end_re == '@decl':
        # 終點：下一個宣告的**文件註解之前**（不包含文件註解）
        doc_start, decl_line = _next_decl_start(module, a + 1)
        b = doc_start - 1
    else:
        ends = _find(module, end_re, start_from=a)
        if len(ends) < end_occ:
            raise SystemExit('終點錨點找不到（%s / %r）' % (module, end_re))
        b = ends[end_occ - 1]
    if b < a:
        raise SystemExit('終點早於起點（%s）' % module)
    ls = lines_of(module)
    block = ls[a - 1:b]
    trimmed = _trim(block) if trim else block
    # 修剪後的實際行數（去掉開頭/結尾空行）
    start = a
    while trimmed and trimmed[0].strip() == '':
        trimmed = trimmed[1:]
        start += 1
    end = start + len(trimmed) - 1
    return '\n'.join(trimmed), start, end


def snippet(module, start_re, end_re, end_occ=1, trim=True, start_occ=None):
    """取出 [起點行, 終點行]（1-based，含兩端），回傳原始文字。

    終點錨點可寫成：
      * ``'@next'``：直到下一個頂層宣告之前（**含**下一個宣告的文件註解）；
      * ``'@decl'``：直到下一個頂層宣告（或章節邊界）的文件註解之前（不含）。

    ``start_occ`` 給定時取第 n 個符合起點 regex 的行；未給定時要求起點<strong>唯一</strong>。
    """
    return snippet_loc(module, start_re, end_re, end_occ, trim, start_occ)[0]


DECL_START = re.compile(r'^(theorem|lemma|def|abbrev|instance|structure|class|'
                         r'axiom|noncomputable|protected|private|opaque|partial|'
                         r'prefix|infixl?|notation|scoped)\b')
BOUNDARY = re.compile(r'^(end|namespace|section|open|variable|set_option|omit|include|'
                       r'prefix|infixl?|notation|scoped)\b|^/-!')
DOC_START = re.compile(r'^\s*/-')


def _next_decl_start(module, start_line):
    """下一個頂層宣告的位置。

    回傳 ``(文件註解起始行, 宣告本身所在行)``，皆為 1-based。

    「章節邊界」（``end``／``namespace``／``open``／``variable``／``/-!`` 標題）
    也算邊界，避免把這些樣板行算進前一個宣告的區塊。

    找不到時回傳 ``(len(lines) + 1, len(lines) + 1)``。
    """
    ls = lines_of(module)
    for i in range(start_line - 1, len(ls)):
        if not (DECL_START.match(ls[i]) or BOUNDARY.match(ls[i])):
            continue
        # 往回吃掉文件註解（連續的 ``/- ... -/`` 區塊）
        j = i - 1
        while j >= 0 and ls[j].strip() != '' and not DOC_START.match(ls[j]):
            j -= 1
        if j >= 0 and ls[j].strip() != '':
            return j + 1, i + 1      # 文件註解從 j+1 開始
        return i + 1, i + 1          # 沒有文件註解
    return len(ls) + 1, len(ls) + 1


def _next_decl(module, start_line):
    """回傳下一個頂層宣告的<strong>區塊起始行</strong>（往前吃掉文件註解）。"""
    ls = lines_of(module)
    for i in range(start_line, len(ls)):
        if not DECL.match(ls[i]):
            continue
        j = i
        while (j >= 0 and ls[j].strip() != '' and '/-' not in ls[j]
               and not DECL_START.match(ls[j])):
            j -= 1
        return max(j, 0)
    return len(ls)


DECL = re.compile(r'^(theorem|lemma|def|abbrev|instance|structure|class|axiom|'
                  r'noncomputable|protected|private|opaque|partial|end|/-!|'
                  r'prefix|infixl?|notation|scoped)')
DOC = re.compile(r'^\s*/-')


def _trim(block):
    """去掉尾端「下一個宣告的標頭」——終點錨點常落在下一個定理的第一行。"""
    out = list(block)
    changed = True
    while changed and len(out) >= 2:
        changed = False
        while out and out[-1].strip() == '':
            out.pop()
        if len(out) < 2 or not DECL.match(out[-1]):
            break
        # 找出這個宣告區塊（含文件註解）的起點
        j = len(out) - 2
        while j >= 0 and out[j].strip() != '' and '/-' not in out[j]:
            j -= 1
        if j < 0:
            break
        if out[j].strip() == '':
            del out[j + 1:]
        else:
            if j == 0:
                break        # 會把整塊刪掉，不做
            del out[j:]
        changed = True
    while out and out[-1].strip() == '':
        out.pop()
    return out


def snippet_html(module, start_re, end_re, end_occ=1):
    raw = snippet(module, start_re, end_re, end_occ)
    defined = collect_defined_names(resolve_path(module))
    return highlight(raw, defined)


if __name__ == '__main__':
    # 自我測試：印出指定書的所有 Lean 片段
    # 用法：python3 leanhl.py [書名]（預設 calculus）
    import importlib.util
    names = sys.argv[1:] or ['calculus']
    SNIPPETS = {}
    for nm in names:
        path = os.path.join(BOOKS, nm, 'snippets.py')
        spec = importlib.util.spec_from_file_location('snippets_%s' % nm, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        # 不同書可能用到相同的 key（例如 `st_file_head`），加上書名前綴避免互相覆蓋
        for k, v in mod.S.items():
            SNIPPETS['%s/%s' % (nm, k) if len(names) > 1 else k] = v
    for key, spec in SNIPPETS.items():
        mod, s, e = spec[0], spec[1], spec[2]
        # spec[3] 可能是 opts dict（{'trim': bool, 'label': str}），也可能是 end_occ
        occ, trim, socc = 1, True, None
        if len(spec) > 3:
            if isinstance(spec[3], int):
                occ = spec[3]
            elif isinstance(spec[3], dict):
                trim = spec[3].get('trim', True)
                socc = spec[3].get('start_occ')
        txt = snippet(mod, s, e, occ, trim, socc)
        print('--- %s (%s, %d 行)' % (key, mod, len(txt.split('\n'))))
        print(txt)
        print()
