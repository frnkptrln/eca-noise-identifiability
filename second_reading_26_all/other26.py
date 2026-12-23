"""Own checks of PROOF_26_all.md: Proposition 5 for n < 700 (rule taken from its number), Lemma 7 by its own enumeration of (a, M, p),
G1 with strongly connected components and k* for n <= 15 (via Theorem A, resp. gamma = m for n = 2^k), remarks at the end of Section 6."""
import sys
from math import comb
f=[26>>k&1 for k in range(8)]
def F(x): n=len(x); return [f[4*x[i-1]+2*x[i]+x[(i+1)%n]] for i in range(n)]
def U(x): y=F(x); return [y[-1]]+y[:-1]
def doms(x):
    n=len(x); s=[]
    for j in range(n):
        if x[j]:
            g=1
            while not x[(j-g)%n]: g+=1
            if g%2: s.append(j)
    return [(s[i],((s[(i+1)%len(s)]-s[i]-1)%n)+1) for i in range(len(s))]
def adm(n):
    r=[]
    for a in range(0,18):
        d=2**(a+1)+1
        for M in range(1,n//d+1):
            p=n-M*d
            if p in(1,2) and ((a==0 and p==2) or (a>=1 and M%2**a==0 and (M//2**a-p)%2==0)): r.append((a,p,M))
    return r
def W(n):
    return (n%3==2 and n>=5) or any((n%B==2 and n>2) or n%B==1+B//2 for b in range(2,14) for B in [2**b*(2**b+1)])
bad=0;cnt=0;m1=0
for n in range(3,700):
    A=adm(n)
    if bool(A)!=W(n): bad+=1
    if n%2==0 and W(n)!=any((n-2)%(g*(g-1))==0 for g in (3,5,17,257)): bad+=1
    for a,p,M in A:
        r=2**a;d=2*r+1;y=[0]*n
        for i in range(p): y[i]=1
        for i in range(1,M+1):
            s=p+(i-1)*d; y[s]=1
            for k in range(1,r+1): y[s+2*k]=comb((M-i)*(r+1),k)&1
        z=y
        for _ in range(r+1): z=U(z)
        ok=z==[y[(i-d)%n] for i in range(n)]
        D=doms(y); ok&=sorted(l for _,l in D)==[1]*p+[d]*M
        x=y[:]; x[p-1]^=1; E=doms(x); ok&=len(E)>0 and min(l for _,l in E)>=3
        cnt+=1; m1+=M==1; bad+=not ok
for k in range(2,40):
    if W(2**k)!=(k%2==1): bad+=1
print("Proposition 5: %d cases n < 700 (M = 1: %d); Lemma 7 for n < 700, 2^k for k < 40; failures: %d"%(cnt,m1,bad))
print("W up to 130, not 2 mod 3:",[n for n in range(3,131) if W(n) and n%3!=2])
import itertools
def graph(n):
    N=1<<n; T=[0]*N
    for x in range(N):
        y=0
        for i in range(n):
            if f[4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1)]: y|=1<<i
        T[x]=y
    c=[-1]*N; cyc=[]
    for x in range(N):
        path=[];y=x;pos={}
        while c[y]<0 and y not in pos: pos[y]=len(path);path.append(y);y=T[y]
        if c[y]<0:
            k=len(cyc);cyc.append(path[pos[y]:])
        else: k=c[y]
        for z in path:c[z]=k
    G=[{c[x^1<<j] for x in C for j in range(n)}-{i} for i,C in enumerate(cyc)]
    return T,c,cyc,G
def reach(G,S):
    seen=set(S);st=list(S)
    while st:
        for w in G[st.pop()]:
            if w not in seen: seen.add(w);st.append(w)
    return seen
def codes(x,n): return {4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1) for i in range(n)}
for n in range(3,17):
    T,c,cyc,G=graph(n); m=len(cyc)
    cod=[set().union(*(codes(x,n) for x in C)) for C in cyc]
    z=c[0]; R=[set() for _ in G]
    for i,g in enumerate(G):
        for w in g:R[w].add(i)
    allin=len(reach(R,{z}))==m; K=reach(G,{z})          # every cycle reaches {0} => K is the unique closed class
    no111={i for i in range(m) if 7 not in cod[i]}
    pow2=n&(n-1)==0
    if not pow2:
        used=set().union(*(cod[i] for i in K)); one=any(7 in codes(x^1<<j,n) for i in K for x in cyc[i] for j in range(n))
        k=0 if len(used)==8 else 1 if used==set(range(7)) and one else None
        ok=allin and no111<=K and used>=set(range(7)) and k==(0 if W(n) else 1)
        ent=any(7 in cod[w] for i in no111 for w in G[i]); ok&=ent==W(n)
        print("n=%d cycles %d in K %d, with 111 %d (in K %d), k*=%s ok=%s"%(n,m,len(K),m-len(no111),len(K-no111),k,ok))
    else:
        # cycles at resistance 2 from 0: two flips, F in between
        ok=allin and K=={z}
        orb={0}
        for j in range(n):
            y=1<<j
            while y not in orb: orb.add(y);y=T[y]
        C1={c[w^1<<j] for w in orb for j in range(n)}-{z}
        Rm=reach(G,C1)-{z}; g=any(7 in cod[i] for i in Rm)
        dom={i for i in no111 if i!=z}; ok&=dom<=Rm and not any(7 in cod[i] for i in C1)
        if n>4: ok&=g==W(n)
        print("n=%d cycles %d, only closed class {0}: %s, C1 cycles %d, gamma=m cycles %d, one contains 111: %s ok=%s"%(n,m,K=={z},len(C1),len(Rm),g,ok))
    if n in(11,16):  # carrier words
        tot=[i for i in range(m) if 7 in cod[i] and all(((s>=0)) for s in[0]) and min(l for _,l in doms([cyc[i][0]>>q&1 for q in range(n)]))==1 and max(l for _,l in doms([cyc[i][0]>>q&1 for q in range(n)]))==3]
        def words(k): 
            if k==0: yield ()
            for b in((1,1,1,0,0),(1,0,0)):
                if len(b)<=k:
                    for w in words(k-len(b)): yield b+w
        car=set()
        for w in words(n):
            if (1,1,1) in zip(w,w[1:],w[2:]):
                for q in range(n): v=w[q:]+w[:q]; car.add(c[sum(b<<i for i,b in enumerate(v))])
        print("   a=0 cycles with 111: %d, through a carrier word: %d"%(len(tot),len(car&set(tot))))
