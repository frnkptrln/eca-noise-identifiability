"""Second reading, rule 94: own brute-force checks (all 2^n states, n <= 14) and word checks. No code of the repository is used."""
import sys
from math import gcd
def step(x,n):
    M=(1<<n)-1
    l=((x<<1)|(x>>(n-1)))&M   # bit i of l = x_(i-1)
    r=((x>>1)|((x&1)<<(n-1)))&M
    return (x&~(l&r)&M)|(~x&(l^r)&M)   # 1 stays unless both nbrs 1; 0 becomes 1 iff nbrs differ
def occ(x,n):
    M=(1<<n)-1
    l=((x<<1)|(x>>(n-1)))&M; r=((x>>1)|((x&1)<<(n-1)))&M
    return l&~x&r&M
def runs(x,n):
    b=[(x>>i)&1 for i in range(n)]
    st=[i for i in range(n) if b[i]!=b[i-1]]
    if not st: return []
    return [(b[s],s,((st[(k+1)%len(st)]-s-1)%n)+1) for k,s in enumerate(st)]
def bits(w): return sum(1<<i for i,c in enumerate(w) if c=='1')
def rot(x,s,n):
    s%=n; return ((x<<s)|(x>>(n-s)))&((1<<n)-1)
def words(k):  # n=6k+2
    return bits('111111'+'00'+'111100'*(k-1)), bits('0000'+'1111'+'001111'*(k-1))
def yab(n,c):
    a='111100'*n; b='100111'*n
    return rot(bits('0'+a[:n-1]),c,n), rot(bits('0'+b[:n-1]),c,n)

fails=0
def chk(name,ok):
    global fails
    if not ok: fails+=1; print("FAIL",name)
# rule table check
tab={0b000:0,0b001:1,0b010:1,0b011:1,0b100:1,0b101:0,0b110:1,0b111:0}
for n in range(3,9):
    for x in range(1<<n):
        y=step(x,n)
        for i in range(n):
            v=((x>>((i-1)%n))&1)*4+((x>>i)&1)*2+((x>>((i+1)%n))&1)
            assert ((y>>i)&1)==tab[v]

for n in range(3,15):
    N=1<<n; F=[step(x,n) for x in range(N)]; O=[occ(x,n) for x in range(N)]
    # cycle labels
    lab=[-1]*N; per=[False]*N; cyc=[]; colour=[0]*N
    for s in range(N):
        p=[]; x=s
        while colour[x]==0: colour[x]=1; p.append(x); x=F[x]
        if colour[x]==1:
            i=p.index(x); cyc.append(p[i:]); 
            for z in p[i:]: per[z]=True
            for z in p[i:]: lab[z]=len(cyc)-1
            L=len(cyc)-1
        else: L=lab[x]
        for z in p: lab[z]=L; colour[z]=2
    e101=[O[c[0]]!=0 for c in cyc]            # cycle contains 101
    # Lemma 1 (all states), Lemma 2 (even), Lemma 3
    for x in range(1,N-1):
        R=runs(x,n)
        for (b,s,Ln) in R:
            if Ln%2 and (b==0 or Ln>=3):
                z=x
                for _ in range((Ln-1)//2): z=F[z]
                chk(f"L1 n={n} x={x}", (O[z]>>((s+(Ln-1)//2)%n))&1); chk("L1 last",e101[lab[x]])
        if all(Ln%2==0 for _,_,Ln in R):
            for j in range(n):
                chk("L2",any(b==0 and Ln%2 for b,_,Ln in runs(x^(1<<j),n)) and e101[lab[x^(1<<j)]])
    if n>=5:
        for y in range(N):
            for j in range(n):
                if O[y^(1<<j)]==0:
                    J=1<<j; a=1<<((j-1)%n); c=1<<((j+1)%n)
                    chk("L3",O[y] in (0,J,a,c,a|c))
    # Lemma 5
    if n%2==0:
        h=n//2; e=0
        while h%(2<<e)==0: e+=1
        H=(1<<h)-1
        def D(p,v):
            x=0
            for k in range(h):
                if (v>>k)&1: x|=(1<<((2*k+p)%n))|(1<<((2*k+p+1)%n))
            return x
        tau=lambda v,s=1: ((v>>(s%h))|(v<<(h-(s%h))))&H if s%h else v
        for v in range(H+1):
            w=v^tau(v)
            chk("L5a0",F[D(0,v)]==D(1,w)); chk("L5a1",F[D(1,v)]==D(0,tau(w,h-1)))
            for p in(0,1): chk("L5b",(lab[D(p,v)]==lab[0])==(tau(v,1<<e)==v))
    if n<8: 
        if n in (5,6,7):
            ed={lab[y] for y in range(N) if per[y] and y for j in range(n) if lab[y^(1<<j)]==lab[0]}
            print(f"n={n}: cycles with an edge into {{0}}: {len(ed)}")
        continue
    # Lemma 4: entry pairs
    ent={(y,j) for y in range(N) if per[y] and O[y] for j in range(n) if not e101[lab[y^(1<<j)]]}
    exp=set()
    if n%6==2:
        k=(n-2)//6; Z,Zp=words(k)
        for c in range(n):
            ya,yb=yab(n,c)
            for (y,j,W) in ((ya,c,Z),(yb,c,Z),(yb,(c+1)%n,Zp),(ya,(c-1)%n,Zp)):
                exp.add((y,j)); chk("L4 rot", (y^(1<<j)) in {rot(W,s,n) for s in range(n)})
        chk("L4 count",len(exp)==4*n and len({y for y,_ in exp})==2*n)
        chk("L6 F(Z)=sigma Z'",F[Z]==rot(Zp,1,n))
    chk(f"L4 n={n}",ent==exp)
    # Theorem Z
    pairs={(y,j) for y in range(N) if per[y] and y for j in range(n) if lab[y^(1<<j)]==lab[0]}
    isp=(n&(n-1))==0 and (n.bit_length()-1)%2==1
    chk("Z",pairs==(exp if isp else set()))
    # G1 and closed classes
    m=len(cyc); adj=[set() for _ in range(m)]
    for i,c in enumerate(cyc):
        for x in c:
            for j in range(n):
                t=lab[x^(1<<j)]
                if t!=i: adj[i].add(t)
    def reach(s):
        S={s}; st=[s]
        while st:
            for t in adj[st.pop()]:
                if t not in S: S.add(t); st.append(t)
        return S
    if n%3:
        bw=next(lab[x] for x in range(N) if per[x] and O[x] and all(((O[x]>>i)|(O[x]>>((i-1)%n))|(O[x]>>((i+1)%n)))&1 for i in range(n)))
        K=reach(bw)
        chk("K contains every 101 cycle", all(i in K for i in range(m) if e101[i]))
        chk("K strongly connected", all(bw in reach(i) for i in K))
        E=[i for i in range(m) if not e101[i]]; inK={i for i in E if i in K}
        pred={lab[rot(Z,s,n)] for s in range(n)} if n%6==2 else set()
        chk("D",inK==pred)
        chk("C_Z zero iff", n%6!=2 or ((lab[Z]==lab[0])==((n&(n-1))==0)))
        cnt=(1 if isp else n//2) if n%6==2 else 0
        chk("count",len(inK)==cnt)
        print(f"n={n}: cycles {m}, without 101 {len(E)}, of these in K {len(inK)}, entry pairs {len(ent)}, pairs into 0 {len(pairs)}, 0 in K {lab[0] in K}")
    else:
        chk("Zc",not pairs)
        print(f"n={n}: cycles {m}, without 101 {len(cyc)-sum(e101)}, entry pairs {len(ent)}, pairs into 0 {len(pairs)}")
    # live words lemma for window n-3 via periodic states with one occurrence at 0
    one=sorted(y for y in range(N) if per[y] and O[y]==1)
    chk("single occurrence states",one==(sorted(yab(n,0)) if n%3==2 else []))
print("brute force part: failures",fails)

# word part: the twelve rows with the CELL POSITIONS named in Lemma 4, both residues
def isrun(x,n,b,first,last):
    L=(last-first)%n+1
    return all(((x>>((first+i)%n))&1)==b for i in range(L)) and ((x>>((first-1)%n))&1)!=b and ((x>>((last+1)%n))&1)!=b and L
for k in range(1,41):
    n=6*k+5; ya,yb=yab(n,0)
    f=lambda y,j:y^(1<<(j%n))
    chk("w1",f(ya,0)==bits('1'+'111100'*k+'1111') and isrun(f(ya,0),n,1,n-4,4)==9)
    chk("w2",f(yb,0)==bits('1'+'100111'*k+'1001') and isrun(f(yb,0),n,1,n-1,1)==3)
    chk("w3",f(ya,1)==bits('00'+'11100'+'111100'*(k-1)+'1111') and isrun(f(ya,1),n,1,2,4)==3)
    chk("w4",f(ya,-1)==bits('0'+'111100'*k+'1110') and isrun(f(ya,-1),n,1,n-4,n-2)==3)
    chk("w5",f(yb,1)==bits('00'+'001111'*k+'001') and isrun(step(f(yb,1),n),n,1,n-4,0)==5)
    chk("w6",f(yb,-1)==bits('0'+'100111'*k+'1000') and isrun(step(f(yb,-1),n),n,1,0,4)==5)
    n=6*k+2; ya,yb=yab(n,0); Z,Zp=words(k)
    chk("v1",f(ya,0)==bits('1'+'111100'*k+'1') and f(ya,0)==rot(Z,-1,n) and isrun(f(ya,0),n,1,n-1,4)==6)
    chk("v2",f(yb,0)==bits('1'+'100111'*k+'1') and f(yb,0)==rot(Z,-4,n) and isrun(f(yb,0),n,1,n-4,1)==6)
    chk("v3",f(yb,1)==Zp)
    chk("v4",f(ya,-1)==bits('0'+'111100'*k+'0') and f(ya,-1)==rot(Zp,-3,n) and isrun(f(ya,-1),n,0,n-3,0)==4)
    chk("v5",f(ya,1)==bits('00'+'11100'+'111100'*(k-1)+'1') and isrun(f(ya,1),n,1,2,4)==3)
    chk("v6",f(yb,-1)==bits('0'+'100111'*k+'0') and isrun(f(yb,-1),n,1,n-4,n-2)==3)
    # Lemma 6
    h=n//2; v1=bits('1110'+'110'*(k-1)); v2=bits('0011'+'011'*(k-1)); H=(1<<h)-1
    chk("v1->v2",v1^((v1>>1)|((v1&1)<<(h-1)))==v2)
    chk("primitive",all(rot(v1,s,h)!=v1 and rot(v2,s,h)!=v2 for s in range(1,h)))
print("n=64 is 4 mod 6:",64%6)
for m in range(3,14):
    n=2**m
    if n%6==2:
        Z,_=words((n-2)//6); t=0
        while Z: Z=step(Z,n); t+=1
        chk("pow2",t==n//2); print(f"n={n}: orbit of Z reaches 0 after {t} steps")
# rotations of C_Z where the cycle is short
for k in range(1,12):
    n=6*k+2; Z,_=words(k); seen={}; x=Z; t=0
    while x not in seen and t<300000: seen[x]=t; x=step(x,n); t+=1
    if x not in seen: print(f"n={n}: not followed"); continue
    C={z for z,s in seen.items() if s>=seen[x]}
    st=[i for i in range(n) if rot(x,i,n) in C]
    chk("stab",st==(list(range(n)) if (n&(n-1))==0 else [0,n//2]))
    print(f"n={n}: transient {seen[x]}, period {len(C)}, stabiliser size {len(st)}")
print("ALL OK" if not fails else f"FAILURES {fails}")
