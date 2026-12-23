"""k_v from the definition (potentials by minimum in-trees, resistances by 0-1 search over all states) for rules 45, 101, 75, 89, n = 3..11 (rule 45: ..12)."""
import networkx as nx, collections, sys
def F(x,n,R): 
    return sum((R>>(4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1))&1)<<i for i in range(n))
def run(R,n):
    N=1<<n; f=[F(x,n,R) for x in range(N)]
    cd=[{4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1) for i in range(n)} for x in range(N)]
    lab={};C=[]
    for s in range(N):
        x=s
        for _ in range(N): 
            if x in lab: break
            y=f[x]; seen=[x]; d={x}
            while y not in d and y not in lab: d.add(y); seen.append(y); y=f[y]
            if y in d: c=seen[seen.index(y):]; [lab.__setitem__(q,len(C)) for q in c]; C.append(c)
            break
    m=len(C); V=[[None]*m for _ in C]; D=[]
    for i,c in enumerate(C):
        # nodes: (x,0) before F, (x,1) after F with flips allowed; path cost = flips
        d0=[10**9]*N; d1=[10**9]*N; dq=collections.deque()
        for x in c: d0[x]=0; dq.append((x,0,0))
        while dq:
            x,h,k=dq.popleft()
            if h==0:
                if k>d0[x]: continue
                y=f[x]
                if k<d1[y]: d1[y]=k; dq.appendleft((y,1,k))
            else:
                if k>d1[x]: continue
                if k<d0[x]: d0[x]=k; dq.appendleft((x,0,k))
                for j in range(n):
                    y=x^(1<<j)
                    if k+1<d1[y]: d1[y]=k+1; dq.append((y,1,k+1))
        for l,e in enumerate(C): V[i][l]=min(d0[x] for x in e)
        D.append([min(d0[x] for x in range(N) if v in cd[x]) for v in range(8)])
    gam=[]
    for r in range(m):
        if m==1: gam.append(0); break
        g=nx.DiGraph()
        for i in range(m):
            for l in range(m):
                if i!=l and i!=r: g.add_edge(l,i,weight=V[i][l])      # reversed: out-tree from r
        t=nx.minimum_spanning_arborescence(g); gam.append(sum(w for *_,w in t.edges(data='weight')))
    g0=min(gam); kv=[min(gam[i]+D[i][v] for i in range(m))-g0 for v in range(8)]
    return m,g0,sum(g==g0 for g in gam),kv
for R in (45,101,75,89):
    for n in range(3,13 if R==45 else 11):
        m,g,s,kv=run(R,n); pw=n&(n-1)==0
        if n>=4: assert (max(kv)==0) if not pw else (kv==[0,1,1,1,1,1,1,0] or max(kv)==0)
        print(f"rule {R} n={n}: cycles {m}, gamma_min {g}, selected {s}, k_000..k_111 {kv}",flush=True)
