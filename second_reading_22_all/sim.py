# Theorem 1 (a),(b),(c), Lemma 3 (state z, codes), Prop 7 (H),(a),(b), Lemma II consequence: own simulation with integers
def step(x,n):
    f=(1<<n)-1; l=((x<<1)|(x>>(n-1)))&f; r=((x>>1)|(x<<(n-1)))&f
    return (l^x^r)&~((l&x)|(l&r)|(x&r))&f
def sh(cells,n):
    x=0
    for i in cells: x^=1<<(i%n)
    return x
bit=lambda x,i,n:(x>>(i%n))&1
bad=0; ret=[]
for q in range(1,101):
    N=4*q; y=a=1; b=1
    for t in range(0,1500):
        for i in ([] if t%7 and t>3*q else range(-(2*q-1),2*q)):
            if bit(a,i,N-1)!=bit(y,i,N): bad+=1
            if q>1 and i>-(2*q-1) and bit(b,i,N-2)!=(0 if i==2*q-1 else bit(y,i,N)): bad+=1
        if (y==0)!=(a==0) or (q>1 and (y==0)!=(b==0)): bad+=1
        if y==0: ret.append((N,t)); break
        y=step(y,N); a=step(a,N-1); b=step(b,N-2) if q>1 else b
print('Theorem 1: q<=100, t<1500, mismatches',bad,'returns (4q,time)',ret)
bad=0
for n in range(6,301,2):
    h=n//2; c=sh(range(0,n,2),n); x=c^1; line=1; M=4*n
    L=lambda s:lineS[s]
    lineS=[1<<n]; 
    for s in range(h+2): lineS.append(step(lineS[-1],2*n+8))
    seed=[1]
    for s in range(3*h+60): seed.append(step(seed[-1],n))
    for t in range(0,h-1):
        for i in range(-(h-1),h+1):
            w=(lineS[t+2]>>(n+i))&1 if abs(i)<=t+1 else (i%2==0)
            if bit(x,i,n)!=w: bad+=1
        if t==h-2: break
        x=step(x,n)
    if n%4==2: bad+= x!=seed[h]
    else:
        rot=lambda v:((v<<h)|(v>>(n-h)))&((1<<n)-1)
        for s in range(0,2*h+50):
            if x!=seed[h+s]^rot(seed[s]): bad+=1
            x=step(x,n)
print('Prop 7: even n 6..300, mismatches',bad)
w='00001001111'
for n in (44,55,99):
    S=int((w*(n//11))[::-1],2); out=[]
    r=S
    for _ in range(10): r=step(r,n)
    for j in range(11):
        z=S^(1<<j)
        for _ in range(10): z=step(z,n)
        d=[i for i in range(n) if (z^r)>>i&1]
        out.append(len(d)); assert all(min((i-j)%n,(j-i)%n)<=10 for i in d)
    print('Lemma II flips n',n,'cells that differ after 10 steps',out)
