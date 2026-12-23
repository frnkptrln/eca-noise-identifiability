"""Own brute-force tests of Lemma 2, Lemma 3, the halving statement, the one-flip facts and the collision statement for rule 45. All states, n = 3..18.
Rule entered by its number. State = integer, bit i = cell i."""
import numpy as np, sys
R=45
def step(x,n,R=R):
    M=(1<<n)-1; a=((x<<1)|(x>>(n-1)))&M; c=((x>>1)|(x<<(n-1)))&M; y=np.zeros_like(x)
    for v in range(8):
        if R>>v&1: y|=(a if v&4 else ~a)&(x if v&2 else ~x)&(c if v&1 else ~c)&M
    return y
def rot(x,n,k): return ((x<<k)|(x>>(n-k)))&((1<<n)-1) if k else x
def codes(x,n):
    a=rot(x,n,1); c=rot(x,n,n-1); m=np.zeros_like(x); M=(1<<n)-1
    for v in range(8):
        w=(a if v&4 else ~a)&(x if v&2 else ~x)&(c if v&1 else ~c)&M
        m|=(w!=0).astype(np.int64)<<v
    return m
def cyc(F):
    N=len(F); G=F.copy()
    for _ in range(N.bit_length()+1): G=G[G]           # F^(2^k), 2^k >= N : lands on cycles
    lab=np.full(N,-1,np.int64); C=[]
    for s in np.unique(G):
        s=int(s)
        if lab[s]<0:
            c=[]; x=s
            while lab[x]<0: lab[x]=len(C); c.append(x); x=int(F[x])
            C.append(c)
    return C,lab,lab[G]                                 # G(x) lies on the final cycle of x
for n in range(3,19):
    x=np.arange(1<<n,dtype=np.int64); F=step(x,n); cd=codes(x,n); full=(1<<n)-1
    p=np.full(1<<n,n,np.int64)
    for d in range(n-1,0,-1):
        if n%d==0: p[rot(x,n,d)==x]=d
    C,lab,end=cyc(F)
    A=sorted({int(rot(np.int64(sum(1<<i for i in range(0,n,3))),n,k)) for k in range(3)}) if n%3==0 else []
    B=sorted(full^a for a in A)
    # Lemma 2, as an equality of sets
    lack=sorted(tuple(sorted(c)) for c in C if np.bitwise_or.reduce(cd[c])!=255)
    want=sorted([(0,full)]+[(a,) for a in A]+([tuple(B)] if B else []))
    assert lack==want,(n,lack)
    # Lemma 3(a)
    half=2*p[F]==p; assert np.all((p[F]==p)|half)
    # Lemma 3(b)
    cnt=np.bincount(F,minlength=1<<n)
    for a in A+B: assert cnt[a]==1
    spec=set(int(lab[a]) for a in A+B); assert sum(int(np.sum(end==s)) for s in spec)==len(A)+len(B)
    # halving statement of Section 5
    E=sum(1<<i for i in range(0,n,2)); O=full^E; r=np.zeros(1<<n,bool)
    for q in range(2,n+1,2):
        if n%q: continue
        y=rot(x,n,q//2)
        for P,Q in((E,O),(O,E)): r|=(p==q)&((x&P)==0)&(((x^y)&Q)==Q)
    assert np.array_equal(r,half)
    # one flip of a state of period 1 or 3 in the named cycles, all cells j
    if n>=4:
        for s in [0,full]+A+B:
            for j in range(n): assert p[s^(1<<j)]==n
    # collisions (Lemma 3.6 carried over)
    o=np.argsort(F,kind='stable'); S=F[o]; same=S[1:]==S[:-1]; u,v=o[1:][same],o[:-1][same]
    if n%2: assert len(u)==0
    else:
        for a,b in zip(u.tolist(),v.tolist()):
            assert (a&E==0 and b&E==0 and a^b==O) or (a&O==0 and b&O==0 and a^b==E) or {a,b}=={E,O} or F[a]==full, (n,a,b)
        assert cnt[full^1]==0
    # e_0 / 1+e_0 : ends on {0,1}?  number of halvings on the way
    res=[]
    for s in (1,full^1):
        h=0;t=0;y=s
        while y not in(0,full) and t<=(1<<n): h+=int(half[y]); y=int(F[y]); t+=1
        res.append(('const after %d, halvings %d'%(t,h)) if y in(0,full) else 'never')
    # G1 closed classes
    edges=[set() for _ in C]
    ps=np.nonzero(lab>=0)[0]
    for j in range(n):
        for q in np.unique(lab[ps]*len(C)+end[ps^(1<<j)]): edges[q//len(C)].add(int(q%len(C)))
    import networkx as nx
    g=nx.DiGraph(); g.add_nodes_from(range(len(C))); g.add_edges_from((i,k) for i,e in enumerate(edges) for k in e if k!=i)
    cl=[K for K in nx.strongly_connected_components(g) if all(k in K for i in K for k in g[i])]
    ok=[any(np.bitwise_or.reduce(cd[C[i]])==255 for i in K) for K in cl]
    if n>=4 and n&(n-1): assert all(ok)
    print(f"n={n} cycles={len(C)} lacking={len(lack)} halved_states={int(half.sum())} e0:{res[0]} 1+e0:{res[1]} closed_classes={[len(K) for K in cl]} full_cycle_in_class={ok}",flush=True)
print("all assertions hold")
