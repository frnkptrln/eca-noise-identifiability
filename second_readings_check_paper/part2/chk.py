# own programs for 2(a), 2(b)
import sys
def F(x,n,R):
    y=0
    for i in range(n):
        a=x>>((i-1)%n)&1; b=x>>i&1; c=x>>((i+1)%n)&1
        if R>>(4*a+2*b+c)&1: y|=1<<i
    return y
def cyc(x,n,R):
    seen={}; t=0
    while x not in seen: seen[x]=t; t+=1; x=F(x,n,R)
    c=[x]; y=F(x,n,R)
    while y!=x: c.append(y); y=F(y,n,R)
    return frozenset(c)
def has(x,n,w):
    return any(all((x>>((i+j)%n)&1)==w[j] for j in range(3)) for i in range(n))
# (a) triples from (a),(b), all a,l,p >=; p>=1,l>=1
def triples(n):
    r=[]
    a=0
    while 2**(a+1)+1<n:
        d=2**(a+1)+1
        for l in range(1,n//d+1):
            p=n-l*d
            if p>=1 and ((a==0 and p%2==0) or (a>0 and l%2**a==0 and (l//2**a-p)%2==0)): r.append((a,l,p,p*2**a<=l*(2**a+1)))
        a+=1
    return r
for n in range(3,23): print('triples',n,triples(n))
for n in range(3,17):
    N=1<<n; m=[F(x,n,26) for x in range(N)]
    S=set(range(N))
    while True:
        T={m[x] for x in S}
        if len(T)==len(S): break
        S=T
    print('rule26 n',n,'cycle states',len(S),'with 111',sum(has(x,n,(1,1,1)) for x in S))
# (b)
def st(s): return sum(1<<i for i,c in enumerate(s) if c=='1')
def runs(x,n):
    b=[x>>i&1 for i in range(n)]
    if len(set(b))==1: return None
    k=next(i for i in range(n) if b[i]!=b[i-1]); b=b[k:]+b[:k]
    r=[]
    for c in b:
        if r and r[-1][0]==c: r[-1][1]+=1
        else: r.append([c,1])
    return r
def quiet(x,n):
    r=runs(x,n)
    return True if r is None else all(l>=(2 if c else 4) for c,l in r)
def nr(x,n):
    r=runs(x,n); return 0 if r is None else len(r)//2
def rot(x,n,s): return ((x<<s)|(x>>(n-s)))&((1<<n)-1)
def kind(c,n,Cw):
    if all(quiet(x,n) for x in c): return ('quiet',nr(min(c),n))
    if c in Cw: return ('Cw',)
    return ('other',len(c))
def quietstates(n,k):
    # all quiet states with k runs of ones, by compositions, all rotations
    out=set()
    def rec(parts,left,i):
        if i==2*k:
            if left==0:
                s=''.join(('0'*(4+e) if j%2==0 else '1'*(2+e)) for j,e in enumerate(parts))
                x=st(s)
                for q in range(n): out.add(rot(x,n,q))
            return
        for e in ([left] if i==2*k-1 else range(left+1)): rec(parts+[e],left-e,i+1)
    rec([],n-6*k,0); return out
from collections import Counter
for n in (12,18,24):
    m=n//6
    w=st('0000'+'1'+'00000'+'11'+'000011'*(m-2)); assert w<1<<n
    cw=cyc(w,n,37); Cw={frozenset(rot(x,n,s) for x in cw) for s in range(n)}
    print('n',n,'F^3 w = w moved',[s for s in range(n) if F(F(F(w,n,37),n,37),n,37)==rot(w,n,s)],'len',len(cw),'rotated cycles',len(Cw),
      'codes',len({(x>>((i-1)%n)&1,x>>i&1,x>>((i+1)%n)&1) for x in cw for i in range(n)}))
    print('  flips of the state w ->',Counter(kind(cyc(w^(1<<j),n,37),n,Cw) for j in range(n)))
    for k in (m,m-1):
        Q=quietstates(n,k); per=Counter(); reach=0; cycles=set(); dead=set()
        for x in Q:
            c=cyc(x,n,37); cycles.add(c)
            ks={kind(cyc(x^(1<<j),n,37),n,Cw) for j in range(n)}
            reach+=(('Cw',) in ks)
            for q in ks: per[q]+=1
        print('  quiet, runs',k,'states',len(Q),'cycles',len(cycles),'states with a flip to a C_w',reach,'targets',dict(per))
    # direct flip gives a rotation of w?
    W={rot(w,n,s) for s in range(n)}
    x=st('000011'*m); print('  m-run state: direct flips that are a rotation of w', [j for j in range(n) if x^(1<<j) in W])
    x=st('0'*10+'11'+'000011'*(m-2)); print('  0^10 state, runs',nr(x,n),': direct flips that are a rotation of w',[j for j in range(n) if x^(1<<j) in W])
    print('  flips of w itself that are quiet:',[(j,nr(w^(1<<j),n)) for j in range(n) if quiet(w^(1<<j),n)])
# 6 not| n: full graph
import itertools
for n in range(11,17):
    N=1<<n; mp=[F(x,n,37) for x in range(N)]; cid=[-1]*N; cs=[]
    for x in range(N):
        path=[]; y=x
        while cid[y]==-1: cid[y]=-2; path.append(y); y=mp[y]
        if cid[y]==-2:
            c=path[path.index(y):]; cs.append(c); i=len(cs)-1
        else: i=cid[y]
        for z in path: cid[z]=i
    E=[{cid[x^(1<<j)] for x in c for j in range(n)}-{i} for i,c in enumerate(cs)]
    top={i for i,c in enumerate(cs) if quiet(c[0],n) and nr(c[0],n)==n//6}
    rev=[[] for _ in cs]
    for i,e in enumerate(E):
        for j in e: rev[j].append(i)
    def reach(s,G):
        S={s};q=[s]
        while q:
            for j in G[q.pop()]:
                if j not in S:S.add(j);q.append(j)
        return S
    s=min(top); K=reach(s,E)
    print('rule37 n',n,'cycles',len(cs),'top',len(top),'all reach top cycle',len(reach(s,rev))==len(cs),'top in K',top<=K,'|K|',len(K))
