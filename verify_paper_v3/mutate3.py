import subprocess,re
R='/home/claude/pruef_copy/repo/paper/'
tex=open(R+'ring_size_paper.tex').read()
def run():
    p=subprocess.run(['python3','-m','pytest','-q','-x','paper/test_paper.py','-p','no:cacheprovider','--deselect','paper/test_paper.py::test_pdf_builds','--deselect','paper/test_paper.py::test_figures_are_reproduced'],cwd='/home/claude/pruef_copy/repo',capture_output=True,text=True)
    return re.findall(r'FAILED \S+::(\S+)',p.stdout)
def one(a,b):
    assert tex.count(a)==1,(tex.count(a),a); return tex.replace(a,b)
M=[('Thm 6.6(d): 1 if n=2^k with k odd -> k even',one(r'it is $1$ if $n=2^k$ with $k$ odd',r'it is $1$ if $n=2^k$ with $k$ even')),
 ('Thm 6.10(b): odd -> even',one(r'If $n\ge3$ is odd, then $k_{\code{010}}=1$ and $\kst=1$',r'If $n\ge3$ is even, then $k_{\code{010}}=1$ and $\kst=1$')),
 ('introduction: rule 122, every odd n -> every even n',one("$\\kst=1$ for every odd $n$ (Theorem~\\ref{122:thm:kst})","$\\kst=1$ for every even $n$ (Theorem~\\ref{122:thm:kst})")),
 ('Lean paragraph: Theorem 3.9(c) "without the bound" -> "with the bound"',one(r'Theorem~\ref{154:thm:pow2}(c) without the bound',r'Theorem~\ref{154:thm:pow2}(c) with the bound')),
 ('6.2: "Three of them are settled" -> "Four"',one('Three of them are settled.','Four of them are settled.')),
 ('6.2: 22 = 4 (mod 6) -> 2 (mod 6)',one(r'As $22\equiv4\pmod 6$',r'As $22\equiv2\pmod 6$')),
 ('6.2, class 37: residue 5 -> 4',one(r'$n\equiv0$ or $n\equiv5\pmod 6$',r'$n\equiv0$ or $n\equiv4\pmod 6$')),
]
try:
    for name,t in M:
        open(R+'ring_size_paper.tex','w').write(t); f=run(); print('NOTICED    ' if f else 'NOT NOTICED',name,'|',f,flush=True)
finally: open(R+'ring_size_paper.tex','w').write(tex)
print('restored',run())
