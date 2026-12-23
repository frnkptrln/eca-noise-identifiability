# k_v and Sel from the definition (1): V by 0-1 BFS on all states, gamma by minimum in-trees (own Chu-Liu/Edmonds), rule 122
import sys
from collections import deque
from orbits_lib import F
def edmonds(n,root,edges):          # min arborescence weight, edges (u,v,w) directed away from root
    res=0
    while True:
        INF=10**9; inn=[INF]*n; pre=[-1]*n
        for u,v,w in edges:
            if u!=v and v!=root and w<inn[v]: inn[v]=w;pre[v]=u
        inn[root]=0; res+=sum(inn); idn=[-1]*n; vis=[-1]*n; c=0
        for i in range(n):
            v=i
            while v!=root and vis[v]!=i and idn[v]<0: vis[v]=i; v=pre[v]
            if v!=root and idn[v]<0:
                u=pre[v]
                while u!=v: idn[u]=c;u=pre[u]
                idn[v]=c;c+=1
        if c==0: return res
        for i in range(n):
            if idn[i]<0: idn[i]=c;c+=1
        edges=[(idn[u],idn[v],w-inn[v]) for u,v,w in edges if idn[u]!=idn[v]]
        n=c;root=idn[root]
for n in range(3,int(sys.argv[1])+1):
    N=1<<n; f=[F(x,n) for x in range(N)]
    cod=[{4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1) for i in range(n)} for x in range(N)]
    cyc={};cy=[]
    for x in range(N):
        y=x
        for _ in range(N if n<6 else 4*n+400): y=f[y]
        if y not in cyc:
            c=[y];z=f[y]
            while z!=y: c.append(z);z=f[z]
            for z in c: cyc[z]=len(cy)
            cy.append(c)
    m=len(cy);V=[];Rv=[]
    for c in cy:
        d=[99]*N;q=deque()
        for x in c:d[x]=0;q.append(x)
        while q:
            x=q.popleft();b=f[x]
            # step x->y costs H(f(x),y); split: go to node "image b" then flip bits
            if d[b]>d[x]: d[b]=d[x];q.appendleft(b)
        # flips after the map: Dijkstra by levels on (phase) = cost-1 neighbours of every image
        # image set at level r: im; y at distance h from an image of a level-r state has level <= r+h
            for j in range(n):
                y=b^(1<<j)
                if d[y]>d[x]+1: d[y]=d[x]+1;q.append(y)
        # multi-flip steps
        ch=True
        while ch:
            ch=False
            g=[99]*N
            for x in range(N): g[f[x]]=min(g[f[x]],d[x])
            for j in range(n):
                for y in range(N):
                    w=g[y^(1<<j)]+1
                    if w<g[y]: g[y]=w
            for y in range(N):
                if g[y]<d[y]: d[y]=g[y];ch=True
        V.append([min(d[x] for x in e) for e in cy]); Rv.append([min(d[x] for x in range(N) if v in cod[x]) for v in range(8)])
    E=[(b,a,V[a][b]) for a in range(m) for b in range(m) if a!=b]   # in-tree edge a->b reversed
    g=[edmonds(m,r,E) if m>1 else 0 for r in range(m)]
    gm=min(g); k=[min(g[c]+Rv[c][v] for c in range(m))-gm for v in range(8)]
    sel=[c for c in range(m) if g[c]==gm]
    print(n,'m',m,'gmin',gm,'|Sel|',len(sel),'{0} sel',cyc[0] in sel,'k_v',k,'k*',max(k),flush=True)
