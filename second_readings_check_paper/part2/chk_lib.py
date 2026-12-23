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
