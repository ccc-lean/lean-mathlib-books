#!/usr/bin/env python3
"""check_math —— 檢查各書的 HTML 裡的 KaTeX 數學是否安全。

檢查四件事：

1. **$ 配對**：整個檔案的 ``$`` 數量必須是偶數（奇數代表某處漏了 ``$``，
   會讓 KaTeX 把後面的整頁都當成數學）。
2. **數學模式裡的 CJK**：KaTeX 的數學模式不容許直接出現中文，
   中文必須放在 ``\\text{...}`` 裡。
3. **花括號平衡**：數學片段內的 ``{`` / ``}`` 必須配對。
4. **可疑的巨集**：mathlib / Lean 慣用但 **KaTeX 不認識**的巨集
   （例如 ``\\minpoly``），會直接讓 KaTeX 報錯。

用法::

    python3 tools/check_math.py                 # 檢查 book/*/src/*.html
    python3 tools/check_math.py book/galois/src  # 只檢查某本書
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

CJK = re.compile(r'[　-鿿＀-￯]')

TEXT_FAMILY = {'text', 'textbf', 'textit', 'texttt', 'textnormal', 'operatorname',
               'mbox', 'mathsf', 'mathtt', 'bm'}

# KaTeX 不认识的巨集（Lean/mathlib 慣用，會讓 KaTeX 丟錯）
BAD_COMMANDS = {
    'minpoly', 'solvableByRad', 'IsGalois', 'ContMDiff', 'mfderiv',
    'TangentSpace', 'hasMFDerivAt', 'mapRoots', 'rate', 'norm_num',
}

# 允許出現在數學模式裡的巨集（KaTeX 支援或只是文字）
SAFE = {'text', 'textbf', 'texttt', 'operatorname', 'mathbb', 'mathbf',
        'mathcal', 'mathfrak', 'mathit', 'mathrm', 'mathsf', 'mathtt'}

# 只在「數學模式」合法、在文字模式（\text / \texttt / \textbf …）會讓 KaTeX 報錯
MATH_ONLY = re.compile(
    r'\\(mathbb|mathbf|mathcal|mathfrak|mathrm|mathit|mathsf|mathtt|to|leftarrow|'
    r'rightarrow|in|notin|subset|subseteq|subsetneq|neq|ne|le|leq|ge|geq|cdot|times|'
    r'circ|oplus|otimes|land|lor|forall|exists|Rightarrow|iff|mapsto|colon|mid|'
    r'sum|prod|int|infty|partial|nabla|alpha|beta|gamma|delta|epsilon|theta|lambda|'
    r'pi|sigma|phi|psi|omega|Gamma|Delta|Theta|Lambda|Sigma|Phi|Psi|Omega|dots|'
    r'ldots|cdots|frac|tfrac|dfrac|sqrt|log|exp|sin|cos|tan|lim|sup|inf|max|min|'
    r'det|dim|deg|ker|im|hom|rank)')


def mask_text_groups(b):
    """把 ``\\text{...}`` 之類的文字群組挖空，避免誤判裡面的中文。"""
    out = list(b)
    i = 0
    while i < len(b):
        if b[i] == '\\':
            m = re.match(r'\\([A-Za-z]+)\s*', b[i:])
            if m and m.group(1) in TEXT_FAMILY:
                j = i + m.end()
                if j < len(b) and b[j] == '{':
                    depth, k = 1, j + 1
                    while k < len(b) and depth > 0:
                        if b[k] == '{':
                            depth += 1
                        elif b[k] == '}':
                            depth -= 1
                        k += 1
                    for t in range(i, k):
                        out[t] = ' '
                    i = k
                    continue
            i += m.end() if m else 2
        else:
            i += 1
    return ''.join(out)


def strip_ignored(text):
    """移除 KaTeX auto-render 會忽略的元素（common.js 的 ignoredTags）。"""
    for tag in ('pre', 'code', 'script', 'noscript', 'style', 'textarea'):
        text = re.sub(r'<%s\b.*?</%s>' % (tag, tag), '', text, flags=re.S)
    return text


def math_segments(text):
    """取出檔案裡所有數學片段。"""
    segs = [m.group(1) for m in
            re.finditer(r'<div class="math-block">(.*?)</div>', text, re.S)]
    # 行內數學：不含 '<'，避免跨過 HTML 標籤
    segs += [m.group(1) for m in
             re.finditer(r'(?<!\$)\$([^$]+)\$(?!\$)', text) if '<' not in m.group(1)]
    return segs


def text_groups(b):
    """找出數學片段裡所有文字模式群組：``\\text{...}``、``\\texttt{...}`` …"""
    out = []
    i = 0
    while i < len(b):
        if b[i] == '\\':
            m = re.match(r'\\([A-Za-z]+)\s*', b[i:])
            if m and m.group(1) in TEXT_FAMILY:
                j = i + m.end()
                if j < len(b) and b[j] == '{':
                    depth, k = 1, j + 1
                    while k < len(b) and depth > 0:
                        if b[k] == '{':
                            depth += 1
                        elif b[k] == '}':
                            depth -= 1
                        k += 1
                    out.append((m.group(1), b[j + 1:k - 1]))
                    i = k
                    continue
            i += m.end() if m else 2
        else:
            i += 1
    return out


def check_file(path):
    problems = []
    text = strip_ignored(open(path, encoding='utf-8').read())

    n_dollar = len(re.findall(r'(?<!\\)\$', text))
    if n_dollar % 2:
        problems.append('整個檔案的 $ 數量為奇數（%d）：某處漏了 $' % n_dollar)

    for seg in math_segments(text):
        masked = mask_text_groups(seg)
        m = CJK.search(masked)
        if m:
            problems.append('數學模式裡出現中文：%r'
                            % seg[max(0, m.start() - 30):m.start() + 20])

        depth = 0
        for ch in seg:
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth < 0:
                    break
        if depth != 0:
            problems.append('花括號不配對：%r' % seg[:60])

        for cmd in re.findall(r'\\([A-Za-z]+)', seg):
            if cmd in BAD_COMMANDS:
                problems.append('KaTeX 不認識的巨集 \\%s：%r' % (cmd, seg[:60]))

        for cmd, content in text_groups(seg):
            hit = MATH_ONLY.search(content)
            if hit:
                problems.append('文字模式（\\%s）裡用了數學模式專用巨集 %s：%r'
                                % (cmd, hit.group(0), content[:50]))
            if '$' in content:
                problems.append('文字模式（\\%s）裡出現 $：%r' % (cmd, content[:50]))

    return problems


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    built = '--built' in sys.argv[1:]
    if args:
        paths = []
        for a in args:
            paths += sorted(glob.glob(os.path.join(a, '*.html')))
    elif built:
        paths = sorted(glob.glob(os.path.join(ROOT, 'book', '*', '*.html')))
    else:
        paths = sorted(glob.glob(os.path.join(ROOT, 'book', '*', 'src', '*.html')))

    bad = 0
    for p in paths:
        probs = check_file(p)
        if probs:
            bad += 1
            print('%s:' % os.path.relpath(p, ROOT))
            for x in probs:
                print('   !', x)
    print('檢查了 %d 個檔案，%d 個有問題' % (len(paths), bad))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
