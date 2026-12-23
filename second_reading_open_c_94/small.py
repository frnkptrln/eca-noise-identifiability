# n=3,4, rule 94 from the definitions: exact stationary law + resistances + all in-trees. Own code.
import itertools,sys
from fractions import Fraction as Q
from collections import deque
T={(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,1,0)}
def run(n):
    st=list(itertools.product((0,1),repeat=n)); ix={s:i for i,s in enumerate(st)}
    code=lambda x:[(x[i-1],x[i],x[(i+1)%n]) for i in range(n)]
    F={x:tuple(int(c in T) for c in code(x)) for x in st}
    H=lambda a,b:sum(p!=q for p,q in zip(a,b))
    cyc=[];lab={}
    for x in st:
        y=x
        for _ in range(2**n):y=F[y]
        c=[y];z=F[y]
        while z!=y:c.append(z);z=F[z]
        c=tuple(sorted(c))
        if c not in cyc:cyc.append(c)
        lab[x]=cyc.index(c)
    def dist(src):   # Dijkstra by Bellman-Ford over complete graph with weights H(Fx,y)
        d={x:(0 if x in src else 99) for x in st}
        ch=True
        while ch:
            ch=False
            for x in st:
                for y in st:
                    w=d[x]+H(F[x],y)
                    if w<d[y]:d[y]=w;ch=True
        return d
    D=[dist(c) for c in cyc];m=len(cyc)
    V=[[min(D[a][x] for x in cyc[b]) for b in range(m)] for a in range(m)]
    s=lambda c:'/'.join(''.join(map(str,x)) for x in c)
    print('n',n,'cycles',[s(c) for c in cyc]);print(' V',V)
    g=[]
    for r in range(m):
        o=[a for a in range(m) if a!=r];best=99
        for ch in itertools.product(range(m),repeat=m-1):
            p=dict(zip(o,ch))
            if any(a==b for a,b in p.items()):continue
            ok=True
            for a in o:
                k=0;b=a
                while b!=r and k<=m:b=p[b];k+=1
                if b!=r:ok=False;break
            if ok:best=min(best,sum(V[a][b] for a,b in p.items()))
        g.append(best)
    gm=min(g);print(' gamma',g,'Sel',[s(cyc[i]) for i in range(m) if g[i]==gm])
    E=sorted({(s(cyc[lab[x]]),s(cyc[lab[x[:j]+(1-x[j],)+x[j+1:]]])) for c in cyc for x in c for j in range(n)})
    print(' G1 edges (one flip)',[e for e in E if e[0]!=e[1]],' V=1 pairs',[(s(cyc[a]),s(cyc[b])) for a in range(m) for b in range(m) if a!=b and V[a][b]==1])
    C=list(itertools.product((0,1),repeat=3))
    kv={''.join(map(str,v)):min(g[a]+min(D[a][x] for x in st if v in code(x)) for a in range(m))-gm for v in C}
    print(' k_v from (1)',kv)
    if n>4:return
    def stat(e):
        N=len(st);P=[[e**H(F[x],y)*(1-e)**(n-H(F[x],y)) for y in st] for x in st]
        # GTH elimination, exact
        for k in range(N-1,0,-1):
            t=sum(P[k][:k])
            for i in range(k):P[i][k]/=t
            for i in range(k):
                for j in range(k):P[i][j]+=P[i][k]*P[k][j]
        p=[Q(1)]
        for k in range(1,N):p.append(sum(p[i]*P[i][k] for i in range(k)))
        S=sum(p);p=[a/S for a in p]
        return {''.join(map(str,v)):sum(p[ix[x]]*code(x).count(v) for x in st) for v in C},p
    import math
    L=lambda q:(math.log2(q.numerator)-math.log2(q.denominator))
    a,pa=stat(Q(1,2**12));b,pb=stat(Q(1,2**14))
    print(' slope of nu_v between eps=2^-12 and 2^-14',{v:round((L(a[v])-L(b[v]))/2,3) for v in a})
    print(' pi at 2^-14 of cycles',[(s(c),float(sum(pb[ix[x]] for x in c))) for c in cyc])
for n in (3,4):run(n)
