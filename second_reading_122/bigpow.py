# R4 and Prop S at n = 2^k - 2 and 2^k - 1 (final states only), and the time at which e_0 first is a checkerboard, even n
from orbits_lib import F
for k in range(2,13):
    n=2**k-1; x=1
    for _ in range(n-1): x=F(x,n)
    a=x==(1<<n)-1 and F(x,n)==0
    b=None
    if k>=3:
        n=2**k-2; x=sum(1<<i for i in range(1,n,2))|1
        for _ in range(n//2-1): x=F(x,n)
        b=x==(1<<n)-1 and F(x,n)==0
    print('k',k,'Prop S',a,'R4',b,flush=True)
ok=True
for n in range(4,302,2):
    cb={sum(1<<i for i in range(a,n,2)) for a in(0,1)}; x=1;t=0
    while x not in cb: x=F(x,n);t+=1
    ok&= t==n//2-1
print('even n=4..300: e_0 first is a checkerboard state at time n/2-1:',ok)
