# whole one-flip graph of rule 94, n=3..14, own code: closed classes, codes, cycles without 101 in them
import sys
def run(n):
    N=1<<n;M=N-1
    def F(x):
        l=((x<<1)|(x>>(n-1)))&M;r=(x>>1)|((x&1)<<(n-1))
        return (x&~(l&r))|(~x&M&(l^r))
    f=[F(x) for x in range(N)];lab=[-1]*N;cyc=[]
    for x in range(N):
        p=[];y=x
        while lab[y]==-1:lab[y]=-2;p.append(y);y=f[y]
        if lab[y]==-2:
            k=p.index(y);cyc.append(p[k:]);L=len(cyc)-1
        else:L=lab[y]
        for q in p:lab[q]=L
    m=len(cyc);adj=[{lab[x^(1<<j)] for x in c for j in range(n)}-{a} for a,c in enumerate(cyc)]
    def reach(a):
        s={a};q=[a]
        while q:
            for b in adj[q.pop()]:
                if b not in s:s.add(b);q.append(b)
        return frozenset(s)
    # closed classes: minimal reach sets
    seen=set();cl=set()
    for a in range(m):
        if a in seen:continue
        r=reach(a);cur=r;
        while True:
            t=None
            for b in cur:
                rb=reach(b)
                if len(rb)<len(cur):t=rb;break
            if t is None:break
            cur=t
        cl.add(cur);seen|={a}
        if len(cl)==1 and a>40:break
    # certify: every cycle reaches union of the classes
    rev=[[] for _ in range(m)]
    for a in range(m):
        for b in adj[a]:rev[b].append(a)
    s=set().union(*cl);q=list(s)
    while q:
        for b in rev[q.pop()]:
            if b not in s:s.add(b);q.append(b)
    assert len(s)==m
    codes=lambda x:{(x>>((i-1)%n)&1)*4+(x>>i&1)*2+(x>>((i+1)%n)&1) for i in range(n)}
    K=set().union(*cl);cs=set().union(*(codes(x) for a in K for x in cyc[a]))
    emp=[a for a in range(m) if all(5 not in codes(x) for x in cyc[a])]
    print('n',n,'m',m,'closed',len(cl),'sizes',sorted(len(c) for c in cl),'codes in union',sorted(cs),'no-101 cycles excl {0}:',len(emp)-1,'no-101 in K:',sum(a in K for a in emp),'{0} in K:',lab[0] in K,'edge into {0}:',bool(set(rev[lab[0]])),flush=True)
for n in map(int,sys.argv[1:]):run(n)
