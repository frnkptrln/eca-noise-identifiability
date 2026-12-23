import itertools
def F(x):
    n=len(x); return tuple(94>>(4*x[i-1]+2*x[i]+x[(i+1)%n])&1 for i in range(n))
def occ(x): n=len(x); return {i for i in range(n) if (x[i-1],x[i],x[(i+1)%n])==(1,0,1)}
def fz(x): n=len(x); return {(i+d)%n for i in occ(x) for d in(-1,0,1)}
def orb(x):
    o=[x];y=F(x)
    while y!=x and len(o)<5000:o.append(y);y=F(y)
    return o if y==x else None
def S(s):return tuple(map(int,s))
def flip(x,j):x=list(x);x[j]^=1;return tuple(x)
def blocks(k):
    if k==0:return ['']
    return (['01'+w for w in blocks(k-2)] if k>=2 else [])+(['011'+w for w in blocks(k-3)] if k>=3 else [])
