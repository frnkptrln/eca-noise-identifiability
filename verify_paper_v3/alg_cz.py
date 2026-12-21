# Outline of Theorem 6.6(c), checked in GF(2)[z] with integers as polynomials (bit i = coefficient of z^i). Own code.
# usage: python3 alg_cz.py NMAX
import sys
def mul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def mod(a,m):
    d=m.bit_length()
    while a.bit_length()>=d: a^=m<<(a.bit_length()-d)
    return a
def mm(a,b,m): return mod(mul(a,b),m)
def pw(a,e,m):
    r=mod(1,m)
    while e:
        if e&1: r=mm(r,a,m)
        a=mm(a,a,m); e>>=1
    return r
def gcd(a,b):
    while b: a,b=b,mod(a,b)
    return a
def primes(k):
    p=2; s=set()
    while k>1:
        while k%p==0: s.add(p); k//=p
        p+=1
    return s
def ord2(d):                         # order of 2 modulo the odd number d>1
    k,x=1,2%d
    while x!=1: x=2*x%d; k+=1
    return k
from math import lcm
N=int(sys.argv[1]); cnt=0
for n in range(8,N+1,6):
    if n&(n-1)==0: continue
    h=n//2; e=(h&-h).bit_length()-1; q=h>>e
    Phi=(1<<q)-1; P=Phi
    for _ in range(e): P=mul(P,P)                                   # Phi^(2^e)
    one=(1<<h)|1                                                     # z^h - 1
    T=3
    for _ in range(e): T=mul(T,T)
    assert q>=3 and mul(T,P)==one                                    # z^h-1 = (1+z)^(2^e) Phi^(2^e)
    Z='111111'+'00'+'111100'*((n-8)//6); assert len(Z)==n and all(Z[2*k]==Z[2*k+1] for k in range(h))
    v=sum(1<<k for k in range(h) if Z[2*k]=='1')
    assert mod(mul(v,7),one)==4                                      # v (1+z+z^2) = z^2: v is a unit
    assert gcd(3,P)==1                                               # 1+z is a unit modulo Phi^(2^e); modulo (1+z)^(2^e) it is nilpotent
    z=2
    assert pw(z,h,P)==1 and all(pw(z,h//p,P)!=1 for p in primes(h))  # exact order h
    M=lcm(*[2**ord2(d)-1 for d in range(3,q+1) if q%d==0])           # odd exponent of the units modulo Phi
    s=(1<<e)*M
    assert pw(3,s,P)==1                                              # (1+z)^s = z^0
    assert (2*0-s)%n==h                                              # so 2b-s = h (mod n) with b = 0
    cnt+=1
print('n = 2 (mod 6), not a power of two, n <=',N,':',cnt,'ring sizes, every identity of the outline holds')
