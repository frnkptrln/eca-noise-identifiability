# k_v, k*, gamma from the definitions of Section 2 (no use of the one-flip graph or Theorem A).
# V: 0-1 search in two layers (state before F / image being flipped). gamma: Chu-Liu/Edmonds. usage: kv94.py nmin nmax
import sys, collections
def F(x,n):
    y=0
    for i in range(n):
        a,b,c=x>>((i-1)%n)&1,x>>i&1,x>>((i+1)%n)&1
        y|=(94>>(4*a+2*b+c)&1)<<i
    return y
def codes(x,n): return {4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1) for i in range(n)}
def mina(root,V,w):  # weight of a minimum in-tree: w[(u,v)] edge u->v, every u!=root one out-edge
    V=list(V); tot=0
    while True:
        best={}
        for (u,v),c in w.items():
            if u!=root and u!=v and (u not in best or c<best[u][0]): best[u]=(c,v)
        tot+=sum(c for c,_ in best.values())
        idx={};mark={};k=0;cycf=False
        for s in V:
            path=[];u=s
            while u!=root and u not in mark and u not in idx: mark[u]=s;path.append(u);u=best[u][1]
            if u!=root and mark.get(u)==s and u not in idx:
                z=u;name=('c',k,u);k+=1
                while True:
                    idx[z]=name;z=best[z][1]
                    if z==u:break
                cycf=True
            for p in path: idx.setdefault(p,p)
        if not cycf:return tot
        idx[root]=root;nw={}
        for (u,v),c in w.items():
            a,b=idx[u],idx[v]
            if a==b or u==root:continue
            c2=c-best[u][0]
            if (a,b) not in nw or c2<nw[(a,b)]: nw[(a,b)]=c2
        w=nw;V=list(set(idx[v] for v in V))
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    N=1<<n;T=[F(x,n) for x in range(N)];cyc=[]
    seen=set()
    for x in range(N):
        y=x
        for _ in range(2*N if n<6 else 400): y=T[y]
        if y not in seen:
            o=[y];z=T[y]
            while z!=y:o.append(z);z=T[z]
            seen.update(o);cyc.append(o)
    m=len(cyc);of={x:i for i,o in enumerate(cyc) for x in o};cd=[codes(x,n) for x in range(N)]
    V={};RC=[]
    for i,o in enumerate(cyc):
        INF=99;d0=[INF]*N;d1=[INF]*N;dq=collections.deque()
        for x in o:d0[x]=0;dq.append((0,0,x))
        while dq:
            c,l,x=dq.popleft()
            if l==0:
                if d0[x]<c:continue
                y=T[x]
                if d1[y]>c:d1[y]=c;dq.appendleft((c,1,y))
            else:
                if d1[x]<c:continue
                if d0[x]>c:d0[x]=c;dq.appendleft((c,0,x))
                for j in range(n):
                    y=x^(1<<j)
                    if d1[y]>c+1:d1[y]=c+1;dq.append((c+1,1,y))
        for k,p in enumerate(cyc):
            if k!=i:V[(i,k)]=min(d0[x] for x in p)
        RC.append([min(d0[x] for x in range(N) if v in cd[x]) for v in range(8)])
    g=[mina(i,range(m),V) for i in range(m)] if m>1 else [0]
    gm=min(g);k=[min(g[i]+RC[i][v] for i in range(m))-gm for v in range(8)]
    sel=[i for i in range(m) if g[i]==gm]
    s=sorted(format(min(cyc[i]),'0%db'%n)[::-1] for i in sel)
    print(f"n={n} m={m} gmin={gm} selected={len(sel)} states={sum(len(cyc[i]) for i in sel)} k(000..111)={'-'.join(map(str,k))} kstar={max(k)} {s if len(s)<5 else ''}",flush=True)
