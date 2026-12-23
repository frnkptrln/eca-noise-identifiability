# is the seed orbit on 4q-2 cells determined injectively? transient and period equal to those on 4q cells (own Brent-free check)
def step(x,n):
    f=(1<<n)-1; l=((x<<1)|(x>>(n-1)))&f; r=((x>>1)|(x<<(n-1)))&f
    return (l^x^r)&~((l&x)|(l&r)|(x&r))&f
def mu_lam(n):
    x=1;seen={}
    while x not in seen:
        seen[x]=len(seen);x=step(x,n)
        if len(seen)>200000:return None
    return seen[x],len(seen)-seen[x]
bad=[];c=0
for q in range(2,41):
    r=[mu_lam(4*q-d) for d in (0,1,2)]
    if None in r: continue
    c+=1
    if len(set(r))>1: bad.append((q,r))
print('q compared',c,'different',bad)
# n=2^k-3: state at time 2^(k-1)
for k in range(4,13):
    n=2**k-3;x=1
    for _ in range(2**(k-1)): x=step(x,n)
    print(k,n,[i for i in range(n) if x>>i&1])
