import numpy as np,sys
from collections import defaultdict
def run(n):
    S=1<<n; x=np.arange(S,dtype=np.int64); M=S-1
    l=((x<<1)|(x>>(n-1)))&M; r=((x>>1)|((x&1)<<(n-1)))&M
    F=np.zeros(S,np.int64)
    code=4*l*0
    img=np.zeros(S,np.int64)
    hc=np.zeros(S,np.int64) # code set per state
    for i in range(n):
        c=4*((x>>((i-1)%n))&1)+2*((x>>i)&1)+((x>>((i+1)%n))&1)
        img|=((122>>c)&1)<<i; hc|=1<<c
    F=img
    G=F.copy()
    for _ in range(n+4): G=G[G]     # F^(2^(n+4)) : on cycles
    per=np.zeros(S,bool); per[G]=True
    # N, Lemma 1
    inN=(hc>>2&1)==0
    dif=((x^l)|(x^r))&M
    assert (F[inN]==dif[inN]).all(); assert inN[F[inN]].all()
    CBs={sum(1<<j for j in range(b,n,2)) for b in (0,1)}
    ps=np.nonzero(per)[0]
    assert all(inN[p] or p in CBs for p in ps)
    lin=(l^r)&M; no101=(hc>>5&1)==0; assert ((F==lin)==no101).all()
    cid=-np.ones(S,np.int64); cyc=[]
    for p in ps:
        if cid[p]<0:
            c=[];z=p
            while cid[z]<0: cid[z]=len(cyc);c.append(int(z));z=F[z]
            cyc.append(c)
    end=cid[G]
    E=defaultdict(set)
    for j in range(n):
        for a,b in zip(cid[ps],end[ps^(1<<j)]):
            if a!=b: E[int(a)].add(int(b))
    m=len(cyc)
    # closed classes by reachability from tarjan
    sys.setrecursionlimit(100000)
    idx={};low={};st=[];on=set();comp={};k=[0]
    def tar(v):
        idx[v]=low[v]=k[0];k[0]+=1;st.append(v);on.add(v)
        for w in E[v]:
            if w not in idx: tar(w);low[v]=min(low[v],low[w])
            elif w in on: low[v]=min(low[v],idx[w])
        if low[v]==idx[v]:
            while 1:
                w=st.pop();on.discard(w);comp[w]=v
                if w==v:break
    for v in range(m):
        if v not in idx: tar(v)
    comps=defaultdict(set)
    for v,c in comp.items(): comps[c].add(v)
    closed=[c for c in comps.values() if all(E[v]<=c for v in c)]
    z=int(cid[0]); cb=int(cid[min(CBs)])
    K=closed[0]; assert len(closed)==1
    # prop 4
    odd=sum(1<<j for j in range(1,n,2));ev=M^odd
    par=((x&odd)==0)|((x&ev)==0); par[0]=False
    assert ((end==cb)==par).all() and par.sum()==2**(n//2+1)-2
    T=0b11|(1<<(n-1)); rots=[((T<<s)|(T>>(n-s)))&M if s else T for s in range(n)]
    Om={int(end[t]) for t in rots}
    pw=((n+2)&(n+1))==0
    assert E[z]=={cb}; assert E[cb]==Om
    assert (Om=={z})==pw
    into_cb={v for v in range(m) if cb in E[v]}
    assert into_cb==({z}|Om if n%4==0 else {z}),n
    into0={v for v in range(m) if z in E[v]}
    ck=lambda c: int(np.bitwise_or.reduce(hc[c]))
    codes=lambda vs: np.bitwise_or.reduce([ck(cyc[v]) for v in vs])
    if n>=8 and not pw:
        assert codes([end[T]])==255-4
    kv=[]
    fl=0
    for v in K:
        for s in cyc[v]:
            for j in range(n): fl|=int(hc[s^(1<<j)])
    for v in range(8): kv.append(0 if codes(K)>>v&1 else (1 if fl>>v&1 else 9))
    ks=max(kv)
    if n>=8:
        if not pw: assert (ks==0)==(cb in K)
        assert (z in K)==(cb in K)
        if n%4==0: assert comp[z]==comp[cb] and all(comp[o]==comp[z] and z in E[o] for o in Om)
        # reverse reach 0
        R={z};fr=[z];rev=defaultdict(set)
        for a in E:
            for b in E[a]: rev[b].add(a)
        while fr:
            v=fr.pop()
            for w in rev[v]:
                if w not in R:R.add(w);fr.append(w)
        H=len(R)==m;Z=not into0
        if Z: assert z not in K and ks==1
        if H: assert z in K and (ks==0)!=pw
        assert not Z or n%8==2
    else: H=Z=None
    if n%8==6:
        k=(n-6)//8; w="00"+"11110000"*k+"1111"; s=sum(1<<i for i,c in enumerate(w) if c=="1")
        b=s^4; assert per[s] and s not in CBs and F[F[b]]==M
    # Lemma 11, Cor 13
    walls=(x^r)&M
    def kap(s):
        W=[i for i in range(n) if ((s>>i)^(s>>((i+1)%n)))&1]
        return sum((W[(i+1)%len(W)]-W[i]-1)%n+1&1 for i in range(len(W))) if W else 0
    ka=defaultdict(int); 
    for i,c in enumerate(cyc):
        ks_={kap(s) for s in c}; assert len(ks_)==1; ka[ks_.pop()]+=1
    for kk,c in ka.items():
        if kk<n and (n+kk)&(n+kk-1)==0: assert kk==0 and c==1,(n,kk)
    if n<=14:
        kp=[kap(s) for s in range(S)]
        assert all(kp[F[s]]<=kp[s] for s in range(S) if inN[s] and 0<s<M)
    print(n,"cycles",m,"K",len(K),"0inK",z in K,"CBinK",cb in K,"in0",len(into0),"inCB",len(into_cb),"missing",[v for v in range(8) if kv[v]],"kv",kv,"H",H,"Z",Z,dict(ka),flush=True)
for n in range(4,19,2): run(n)
