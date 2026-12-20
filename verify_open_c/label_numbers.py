"""Numbers of the cited LaTeX labels in the paper version of the open pull request
(paper/ring_size_paper.tex as on the branch paper-open-cases-update, commit a2a248e): theorem-like environments share one counter
per section (\\newtheorem{theorem}{Theorem}[section] and [theorem] for the others); appendix sections are lettered.
Compared with the numbers the documents of proofs_open_c give in brackets.
usage: python3 label_numbers.py > out/label_numbers.txt
"""
import os, re

tex = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'paper', 'ring_size_paper.tex')).read()
envs = ('theorem', 'lemma', 'proposition', 'corollary', 'remark', 'definition')
sec = 0
app = False
cnt = 0
labels = {}
pat = re.compile(r'\\(section\*?)\{|\\appendix|\\begin\{(' + '|'.join(envs) + r')\}(\[[^\]]*\])?\s*(\\label\{([^}]*)\})?')
for m in pat.finditer(tex):
    s = m.group(0)
    if s.startswith('\\appendix'):
        app = True
        sec = 0
        continue
    if m.group(1):
        if m.group(1) == 'section':
            sec += 1
            cnt = 0
        continue
    cnt += 1
    num = (chr(ord('A') + sec - 1) if app else str(sec)) + '.' + str(cnt)
    if m.group(5):
        labels[m.group(5)] = num
claimed = {'lem:kzero': '2.2', 'lem:edge': '2.3', 'lem:closure': '2.6', 'thm:A': '2.8', '94:thm:main': '3.43',
           '94:rem:small': '3.44', '94:lem:live': '3.35', '26:def': '5.1', '26:lem:chi': '5.3', '26:lem:domain': '5.4',
           '26:lem:parity': '5.6', '26:thm:main': '5.7', '26:prop:indices': '5.8', '26:prop:even': '5.9',
           '26:lem:kinds': 'B.2', '26:lem:carrier': 'B.3', '26:lem:domaingamma': 'B.5', '22:prop:seed': '6.3',
           '22:prop:cond': '6.4', '122:thm:checker': '6.7', '122:cor:k': '6.8'}
for w, c in claimed.items():
    print(f"{w}: {labels.get(w)}  (documents: {c}, {'agree' if c == labels.get(w) else 'DIFFER'})")
for w in ('94:thm:zero', '94:thm:emptyK', '94:lem:empty', '26:lem:topar', '26:lem:oneparity', '26:lem:ancestors', '26:lem:codes'):
    print(f"{w}: {labels.get(w)}")
