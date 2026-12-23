# own check: Lemmas 5, 6(b) for n<=66; Prop 7(b) decomposition; the construction of Theorem 12 with real projections
import sys
def F(R,x,n):
    M=(1<<n)-1; l=((x<<1)|(x>>(n-1)))&M; r=((x>>1)|(x<<(n-1)))&M
    if R==90: return l^r
    y=(l^r)&~x&M
    return y|(l&x&r) if R==146 else y
def ones(x,n): return [i for i in range(n) if x>>i&1]
def gaps(x,n):
    p=ones(x,n); return [((p[(i+1)%len(p)]-p[i]-1)%n) for i in range(len(p))]
def kap(x,n): return sum(g%2==0 for g in gaps(x,n))
def has(x,n): return any(all(x>>((i+k)%n)&1 for k in range(3)) for i in range(n))
def can(x,n): return min(((x<<i)|(x>>(n-i)))&((1<<n)-1) for i in range(n))
def Phi(x,n):
    u=0;q=0
    for g in gaps(x,n): u|=1<<q; q+=g+1+(g%2==0)
    return u,(q or n)
def cyc(R,x,n):
    seen={};y=x
    while y not in seen: seen[y]=len(seen); y=F(R,y,n)
    c=[y];w=F(R,y,n)
    while w!=y: c.append(w); w=F(R,w,n)
    return c
bad=0
for n in range(3,67):
    for R in (18,146):
        x=1;N=n+n%2;u=1;a=N//2
        for t in range(3*n):
            if n%2==0: e=u
            else: e=sum((u>>(i%N)&1)<<(i%n) for i in range(-(a-1),a))
            bad+=x!=e; x=F(R,x,n);u=F(90,u,N)
        if n%2==0 and n>=4:
            L=n//2;N=n+2;x=3;u=F(90,1,N)
            for t in range(3*n):
                e=0
                for i in range(1,L+1):
                    if u>>i&1: e|=1<<i|1<<((1-i)%n)
                bad+=x!=e; x=F(R,x,n);u=F(90,u,N)
print("Lemmas 5, 6(b), n<=66: bad",bad)
def pi(w,N):  # projection onto the periodic part, even cells
    H=lambda v:F(90,F(90,v,N),N)
    v=w
    for _ in range(N//2): v=H(v)
    s=v;T=1;v=H(v)
    while v!=s: v=H(v);T+=1
    k=(-(N//2))%T
    for _ in range(k): s=H(s)
    return s
nmax=int(sys.argv[1])
for n in range(4,nmax+1):
    S=set(); reps=[]
    for x in range(1,1<<n):
        if has(x,n) or x&1==0: continue
        c=cyc(18,x,n)
        if c[0]==0 : continue
        k=min(can(v,n) for v in c)
        if k not in S: S.add(k); reps.append(k)
    tried=0;bad=0;lin=0;most=0
    for r in reps:
        k=kap(r,n)
        if k==0: continue
        for R in (18,146):
          for y0 in cyc(R,r,n):
            tried+=1; y=y0; u,N=Phi(y,n); w=u; steps=0
            bad+= pi(u,N)!=u
            js=ones(u,N); acc=0
            for j in js: acc^=pi(1<<j,N)
            lin+= acc!=u
            done=False
            for j in js:
                nx=w^pi(1<<j,N)
                # any flip m of y satisfying Claim A for (w,j)
                tgt=can(w^(1<<j),N); z=None
                for m in range(n):
                    q=y^(1<<m)
                    if has(q,n): continue
                    if q==0 or kap(q,n)!=k: continue
                    if can(Phi(q,n)[0],N)==tgt: z=q;break
                steps+=1
                if z is None:
                    if not any(not has(y^(1<<m),n) and ((y^(1<<m))==0 or kap(y^(1<<m),n)<k) for m in range(n)): bad+=1
                    done=True;break
                D=cyc(R,z,n)
                if D[0]==0 or kap(D[0],n)<k: done=True;break
                c2=can(nx,N); ys=[v for v in D if can(Phi(v,n)[0],N)==c2]
                if not ys: bad+=1;break
                y=ys[0]; w=nx
                # w is only equal to Phi(y) up to rotation, as in the text
            bad+= not done; most=max(most,steps)
    print("n",n,"classes",len(reps),"start states (both rules)",tried,"bad",bad,"linear",lin,"most flips",most,flush=True)
