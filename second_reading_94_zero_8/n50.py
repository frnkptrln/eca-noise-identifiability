"""Length of C_Z at n = 50 and n = 74 (h odd). F^2 Z is taken as start; return time counted directly."""
def step(x,n):
    M=(1<<n)-1; l=((x<<1)|(x>>(n-1)))&M; r=((x>>1)|((x&1)<<(n-1)))&M
    return (x&~(l&r)&M)|(~x&(l^r)&M)
for n in (50,74):
    k=(n-2)//6; Z=sum(1<<i for i,c in enumerate('111111'+'00'+'111100'*(k-1)) if c=='1')
    y=step(step(Z,n),n); S=[y]; x=step(y,n)
    while x!=y and len(S)<3000000: S.append(x); x=step(x,n)
    assert x==y
    C=set(S); rot=lambda s,i:((s<<i)|(s>>(n-i)))&((1<<n)-1)
    print(n,'period',len(S),'stabiliser',[i for i in range(n) if rot(y,i) in C])
