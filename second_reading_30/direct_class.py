"""Own computation of k_v and k* from the definitions, n=3..8 (gamma by the matrix-tree theorem with weights t^V, t=2^-60, exact)."""
from fractions import Fraction
from collections import deque
import sys
R=int(sys.argv[1])
f=[R>>v&1 for v in range(8)]
def run(n):
    N=1<<n
    cod=lambda x:[4*(x>>(i-1)%n&1)+2*(x>>i&1)+(x>>(i+1)%n&1) for i in range(n)]
    C=[set(cod(x)) for x in range(N)]
    F=[sum(f[c]<<i for i,c in enumerate(cod(x))) for x in range(N)]
    cyc=[];where={}
    for s in range(N):
        path=[];x=s
        while x not in where and x not in path: path.append(x);x=F[x]
        if x in where:k=where[x]
        else:k=len(cyc);cyc.append(path[path.index(x):])
        for y in path:where[y]=k
    m=len(cyc)
    def dist(c):
        INF=99;d=[[INF]*N,[INF]*N];q=deque()
        for x in c:d[0][x]=0;q.append((0,0,x))
        while q:
            D,l,x=q.popleft()
            if D>d[l][x]:continue
            nb=[(0,1,F[x])] if l==0 else [(0,0,x)]+[(1,1,x^1<<j) for j in range(n)]
            for w,l2,y in nb:
                if D+w<d[l2][y]:
                    d[l2][y]=D+w;(q.append if w else q.appendleft)((D+w,l2,y))
        return d[0]
    d=[dist(c) for c in cyc]
    V=[[min(d[i][x] for x in cyc[j]) for j in range(m)] for i in range(m)]
    t=lambda e:Fraction(1,1<<60*e)
    gam=[]
    for r in range(m):
        idx=[i for i in range(m) if i!=r]
        M=[[(sum(t(V[i][k]) for k in range(m) if k!=i) if i==j else -t(V[i][j])) for j in idx] for i in idx]
        det=Fraction(1);K=len(M)
        for a in range(K):
            p=next(b for b in range(a,K) if M[b][a]);
            if p!=a:M[a],M[p]=M[p],M[a];det=-det
            det*=M[a][a]
            for b in range(a+1,K):
                q=M[b][a]/M[a][a]
                if q:M[b]=[u-q*w for u,w in zip(M[b],M[a])]
        g=0
        while det<t(g):g+=1
        gam.append(g)
    gm=min(gam)
    kv=[min(gam[i]+min(d[i][x] for x in range(N) if v in C[x]) for i in range(m))-gm for v in range(8)]
    print('n=%d cycles=%d gamma=%s selected lengths %s k_v=%s k*=%d'%(n,m,gam,[len(cyc[i]) for i in range(m) if gam[i]==gm],kv,max(kv)),flush=True)
print("rule",R)
for n in range(3,8):run(n)
