import subprocess,shutil,re,os
R='/home/claude/pruef_copy/repo/paper/'
tex=open(R+'ring_size_paper.tex').read(); num=open(R+'numbers.tex').read(); tab=open(R+'table_kstar.tex').read()
def run():
    p=subprocess.run(['python3','-m','pytest','-q','-x','paper/test_paper.py','-p','no:cacheprovider','--deselect','paper/test_paper.py::test_pdf_builds','--deselect','paper/test_paper.py::test_figures_are_reproduced'],cwd='/home/claude/pruef_copy/repo',capture_output=True,text=True)
    f=re.findall(r'FAILED (\S+)',p.stdout); return p.returncode,f
def one(t,a,b,count=1):
    assert t.count(a)>=1,('not found',a); return t.replace(a,b,count)
M=[
 ('macro KzeroThirtySeven: 30 -> 28',None,lambda:one(num,'23, 24, 29, 30','23, 24, 28, 29'),None),
 ('macro SixtyFourSeedStates 2112 -> 2048',None,lambda:one(num,'{2112}','{2048}'),None),
 ('macro CheckerboardNotSelected 10, 18 -> 10, 14',None,lambda:one(num,'{10, 18}','{10, 14}'),None),
 ('macro KposTwentyTwo without 30',None,lambda:one(num,'14, 15, 16, 30}','14, 15, 16}'),None),
 ('macro LeanVersion 4.36.0 -> 4.35.0',None,lambda:one(num,'{4.36.0}','{4.35.0}'),None),
 ('table: rule 94 at n=4 theorem 1 -> 0',None,None,lambda:one(tab,r'Cor.~\ref{94:cor:all} & 1',r'Cor.~\ref{94:cor:all} & 0')),
 ('text 6.2: k*>=1 at n=10 -> n=12',lambda:one(tex,r'$\kst\ge1$ at $n=10$, the residue',r'$\kst\ge1$ at $n=12$, the residue'),None,None),
 ('text 6.2: n=64 -> n=62 (condition (i))',lambda:one(tex,r'For $n=64$ condition (i)',r'For $n=62$ condition (i)'),None,None),
 ('text 6.2: "at n=3 the zero state is the only cycle" -> n=5',lambda:one(tex,'at $n=3$\nthe zero state is the only cycle','at $n=5$\nthe zero state is the only cycle'),None,None),
 ('Cor 3.47: n=4 -> n=5',lambda:one(tex,r'For rule 94 and every $n\ge3$: $\kst=1$ if $3\mid n$ or $n=4$',r'For rule 94 and every $n\ge3$: $\kst=1$ if $3\mid n$ or $n=5$'),None,None),
 ('Prop 3.45: gmin=m-1=3 -> 2',lambda:one(tex,r'and $\gmin=m-1=3$. Moreover',r'and $\gmin=m-1=2$. Moreover'),None,None),
 ('abstract: "or $n=4$" -> "or $n=5$"',lambda:one(tex,r'$\kst=1$ if $3$ divides $n$ or $n=4$',r'$\kst=1$ if $3$ divides $n$ or $n=5$'),None,None),
 ('Thm 6.10(a): k_v<=1 -> k_v<=2',lambda:one(tex,r'\item $k_v\le1$ for every $n\ge3$ and every code $v$; hence $\kst\le1$',r'\item $k_v\le2$ for every $n\ge3$ and every code $v$; hence $\kst\le2$'),None,None),
 ('Thm 6.11: n=2 mod 6 -> 4 mod 6',lambda:one(tex,r'Let $n\equiv2\pmod 6$ and not a power of two. Then the cycle',r'Let $n\equiv4\pmod 6$ and not a power of two. Then the cycle'),None,None),
 ('Prop 6.12(c): +2 -> +4',lambda:one(tex,r'suppose that $\chi>2\lfloor n/6\rfloor+2$',r'suppose that $\chi>2\lfloor n/6\rfloor+4$'),None,None),
 ('Thm 6.6(c): n/2 divides i -> n/4',lambda:one(tex,r'then $\sigma^iC_Z=C_Z$ iff $n/2$ divides $i$',r'then $\sigma^iC_Z=C_Z$ iff $n/4$ divides $i$'),None,None),
 ('conjecture class 73: n>=10 -> n>=9',lambda:one(tex,'Conjecture: $\\kst=0$ for every $n\\ge10$.','Conjecture: $\\kst=0$ for every $n\\ge9$.'),None,None),
 ('conjecture class 37: n>=8 -> n>=5',lambda:one(tex,r'Conjecture: this holds for every $n\ge8$',r'Conjecture: this holds for every $n\ge5$'),None,None),
 ('Lean paragraph: "for the cell j=0 only" dropped',lambda:one(tex,r'is stated for the cell $j=0$ only',r'is stated for every cell'),None,None),
]
try:
    for name,a,b,c in M:
        open(R+'ring_size_paper.tex','w').write(a() if a else tex); open(R+'numbers.tex','w').write(b() if b else num); open(R+'table_kstar.tex','w').write(c() if c else tab)
        rc,f=run(); print(('NOTICED   ' if rc else 'NOT NOTICED'),name,'|',', '.join(x.split('::')[1] for x in f),flush=True)
finally:
    open(R+'ring_size_paper.tex','w').write(tex); open(R+'numbers.tex','w').write(num); open(R+'table_kstar.tex','w').write(tab)
rc,f=run(); print('restored, rc',rc,f)
