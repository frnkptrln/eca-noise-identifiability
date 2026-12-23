# own test: Theorem 2, Cor 3, R3, special cases, Prop 5 states; cells j=0..n-1, lists -> bigints
def F(x,n,M):
    l=((x<<1)|(x>>(n-1)))&M; r=((x>>1)|((x&1)<<(n-1)))&M
    return (l|r)&~(l&x&r)&M           # f=0 on 000,111 ; and 010 has l|r=0
def F2(x,n):  # from rule number, slow, cross-check
    return sum(((122>>(4*((x>>((i-1)%n))&1)+2*((x>>i)&1)+((x>>((i+1)%n))&1)))&1)<<i for i in range(n))
def L(a,N,M): return (((a<<1)|(a>>(N-1)))^((a>>1)|((a&1)<<(N-1))))&M
import random
bad=0;cnt=0
def rot(x,s,n,M): s%=n; return ((x<<s)|(x>>(n-s)))&M if s else x
for n in range(4,201,2):
    m=n//2;M=(1<<n)-1;N=n+2;MN=(1<<N)-1
    for _ in range(5):
        x=random.getrandbits(n); assert F(x,n,M)==F2(x,n)
    T=0b11|(1<<(n-1)); x=T; a=L(1,N,MN)
    ab=[min(j,n-j) for j in range(n)]
    q=N;A=0
    while q%2==0:q//=2;A+=1
    lim=max(3*n,2*(1<<A)+4); orb=[]
    for t in range(lim+1):
        Y=0
        for j in range(n):
            i=ab[j]; 
            if (a>>(i if (i-t-1)%2==0 else i+1))&1: Y|=1<<j
        cnt+=1
        if Y!=x: bad+=1; print("THM2 FAIL",n,t); break
        orb.append(x); x=F(x,n,M); a=L(a,N,MN)
    # Cor 3
    D=sum(1<<j for j in range(1,n,2))|1; d=D
    for t in range(m-1): d=F(d,n,M)
    assert d==orb[m-1],n
    if q==1: assert orb.index(0)==m,n
    else: assert 0 not in orb,n
    t0=(1<<(A-1))-1
    # transient: F^t(T) periodic iff t>=t0. non periodic part: state t0-1 has other preimage; check by return
    if n<=60 and q>1:
        y=orb[t0]; z=F(y,n,M); p=1
        while z!=y and p<400000: z=F(z,n,M);p+=1
        if z==y:
            cyc=set();z=y
            for _ in range(p): cyc.add(z);z=F(z,n,M)
            assert all((o in cyc)==(t>=t0) for t,o in enumerate(orb)),n
        else: print("cycle not closed",n)
    # special cases
    if n&(n-1)==0 : assert orb[m-1]==rot(T,m,n,M),n
    if n>=10 and (n-2)&(n-3)==0: assert orb[m-3]==M^rot(T,m,n,M) and orb[m-2]==rot(orb[1],m,n,M),n; print("2^k+2 special ok",n)
    if n>=8 and q>1 and n%4==2:
        t1=2**A-2; assert orb[t1]==sum(1<<j for j in range(n) if ab[j]<=2**A-1),n
        t2=2**(A+1)-3; o=orb[t2]; assert (o&1)==0 and (o>>1)&1 and (o>>(n-1))&1,n; assert t1>=t0 and t2>=t0
print("checked",cnt,"bad",bad)
