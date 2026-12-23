# algebra of Steps 2,4,5 with own polynomial arithmetic (ints as GF(2) polys), n=6k+2<=300 not powers of two
def mul(a,b,m,d):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a>>d&1:a^=m
    return r
def pw(a,e,m,d):
    r=1
    while e:
        if e&1:r=mul(r,a,m,d)
        a=mul(a,a,m,d);e>>=1
    return r
def gcd(a,b):
    while b:
        while a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
        a,b=b,a
    return a
from math import lcm
c=0
for n in range(8,301,6):
    h=n//2;e=0;q=h
    while q%2==0:q//=2;e+=1
    if q==1:continue
    P=sum(1<<(i<<e) for i in range(q));d=P.bit_length()-1   # Phi^(2^e)
    k=(n-2)//6;v=int(''.join(reversed('1110'+'110'*(k-1))),2)
    assert gcd(v,P)==1 and gcd(3,P)==1
    X=2
    ord_ok=pw(X,h,P,d)==1 and all(pw(X,h//p,P,d)!=1 for p in range(2,h+1) if h%p==0 and all(p%r for r in range(2,p)))
    T=1
    for D in range(3,q+1):
        if q%D==0:
            o=1
            while pow(2,o,D)!=1:o+=1
            T=lcm(T,2**o-1)
    if e==0: ok=pw(3,T,P,d)==1 and (-T)%n==h
    else:
        s=(1<<e)*T;b=(s//2+h//2);ok=pw(3,s,P,d)==pw(X,b%h,P,d) and (2*b-s)%n==h
    c+=1
    assert ord_ok and ok,n
print('all',c,'ring sizes pass')
