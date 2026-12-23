# (1) flips of free cells of domain states that stay on the same cycle; (2) Definitions 5.1 and 5.10 agree for even n;
# (3) number of unordered / ordered cyclic pairs for states with two ones; (4) the word y of Prop. exist (a=0,p=2) is the carrier word of Prop. indices (c)
def run(n):
    M=(1<<n)-1
    f=[(26>>i)&1 for i in range(8)]
    def F(x): return sum(f[4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1)]<<i for i in range(n))
    same=diff=0; ex=None; bad=0
    for x in range(1,1<<n):
        p=[i for i in range(n) if x>>i&1]
        k=len(p)
        s1=[p[i] for i in range(k) if (p[i]-p[i-1])%2] if k>1 else []
        s2=[p[i] for i in range(k) if (((p[i]-p[i-1]-1)%n)+1)%2]
        bad+=s1!=s2
        if not s2: continue
        d=[((s2[(i+1)%len(s2)]-s2[i]-1)%n)+1 for i in range(len(s2))]
        bad+=(min(d)>=3)!=(1 not in d)
        if min(d)<3: continue
        orb={x}; y=F(x)
        while y!=x: orb.add(y); y=F(y)
        for s,l in zip(s2,d):
            for q in range(2,l,2):
                y=x^(1<<((s+q)%n))
                if y in orb:
                    same+=1
                    if ex is None:
                        t=0;z=x
                        while z!=y: z=F(z);t+=1
                        ex=(format(x,'0%db'%n)[::-1],(s+q)%n,t,len(orb))
                else: diff+=1
    print(f"n={n}: free flips on the same cycle {same}, to another cycle {diff}; first example (cells 0..n-1, flipped cell, t with F^t x = x+e_j, period) {ex}; definitions disagree: {bad}")
for n in (4,6,8,10,12): run(n)
for k in (3,5,7,9):
    n=2**k; q=(n-5)//3; l=q+1
    y={0,1}|{2+3*i for i in range(l)}
    assert y=={0,1,2}|set(range(5,n,3)) and n==2+3*l
    # free cell of X_i carries binom((l-i)*2,1)=0 mod 2
print("Prop. exist with a=0, p=2 gives the word of Prop. indices (c), k=3,5,7,9")
