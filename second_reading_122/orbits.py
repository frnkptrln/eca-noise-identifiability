# own code: rule 122 on ring states as Python ints (bit i = cell i)
import sys
def F(x,n):
    m=(1<<n)-1
    l=((x<<1)|(x>>(n-1)))&m   # x_(i-1)
    r=((x>>1)|((x&1)<<(n-1)))&m
    return (l|r)&~(l&x&r)&m
def st(cells,n):
    x=0
    for c in cells: x|=1<<(c%n)
    return x
def binom_row(s):
    b=1
    for _ in range(s): b^=b<<1
    return b
N=int(sys.argv[1]); bad=[]
kill=[];omega0=[]
for n in range(3,N+1):
    x=1
    if n%2:
        t0=(n-1)//2;p=t0
        for t in range(n):
            if t<=t0 and x!=st(range(-t,t+1,2),n): bad.append(('S1',n,t))
            if t>=t0:
                s=t-t0; b=binom_row(s); y={}
                def put(c,v):
                    c%=n
                    if c in y and y[c]!=v: bad.append(('conflict',n,s))
                    y[c]=v
                for i in range(s+1):
                    put(p-s+2*i,b>>i&1); put(p-s+2*i+1,b>>i&1)
                for u in range(0,n-2*s-2): put(p-s-1-u,u&1)
                if len(y)!=n: bad.append(('cover',n,s))
                if sum(v<<c for c,v in y.items())!=x: bad.append(('S2',n,s))
            if t==n-1 and x==(1<<n)-1:
                kill.append(n)
                if F(x,n): bad.append(('S3',n))
            x=F(x,n)
    else:
        h=n//2
        for t in range(h):
            if x!=st(range(-t,t+1,2),n): bad.append(('R1',n,t))
            x=F(x,n)
        if x!=st(range(h%2,n,2),n): bad.append(('R1end',n))
        codd=st(range(1,n,2),n)
        for c in (codd,codd<<1 if False else st(range(0,n,2),n)):
            for q in range(n):
                if c>>q&1 and F(c^(1<<q),n)!=F(c,n): bad.append(('R2',n,q))
        x=codd|1
        R=lambda s,i: 0 if abs(i)>s or (i+s)%2 else (binom_row_s>>((s+i)//2))&1
        for t in range(h):
            binom_row_s=binom_row(t+1); w=0
            for j in range(-h+1,h+1):
                a=abs(j)
                if (a-t-1)%2==0: v=R(t+1,a) if a<=t+1 else 1
                else: v=R(t+1,a+1)
                w|=v<<(j%n)
            if w!=x: bad.append(('R3',n,t))
            if t==h-1 and x==(1<<n)-1: omega0.append(n)
            x=F(x,n)
print('range n=3..',N,'violations',bad[:10],len(bad))
print('odd n with F^(n-1)(e_0)=1^n:',kill)
print('even n with F^(n/2-1)(D_n)=1^n:',omega0)
