# Single steps of the proofs on larger rings, states as Python integers. Rule 26 from its number.
import random
random.seed(26)
def ops(n):
    M=(1<<n)-1
    L=lambda x:((x<<1)|(x>>(n-1)))&M
    R=lambda x:((x>>1)|(x<<(n-1)))&M
    def F(x):
        a,b,c=L(x),x,R(x); na,nb,nc=a^M,b^M,c^M
        return (na&nb&c)|(na&b&c)|(a&nb&nc)
    def has(x,v):
        a,b,c=L(x),x,R(x)
        return ((a if v&4 else a^M)&(b if v&2 else b^M)&(c if v&1 else c^M))!=0
    return L,F,has
def ones(x): return [i for i in range(x.bit_length()) if x>>i&1]
def sources(x):
    p=ones(x); return [p[i] for i in range(len(p)) if (p[i]-p[i-1])%2] if len(p)>1 else []
def lens(x,n):
    s=sources(x); return [((s[(i+1)%len(s)]-s[i]-1)%n)+1 for i in range(len(s))]
def isdom(x,n): 
    l=lens(x,n); return bool(l) and min(l)>=3
def e(*c): return sum(1<<i for i in c)
def chi(x): return len(sources(x))
def rand_dom(n):
    while True:
        g=random.randrange(1,max(2,n//6)+1)*2
        if 3*g<=n: break
    l=[3]*g; extra=(n-3*g)//2
    for _ in range(extra): l[random.randrange(g)]+=2
    s=random.randrange(n); x=0
    for d in l:
        x|=1<<(s%n)
        for k in range(1,(d-1)//2+1):
            if random.random()<.5: x|=1<<((s+2*k)%n)
        s+=d
    return x
# (1) Prop. even: y=e_a+e_{a+2^{e+1}} periodic, 2^{e+1} <= longer length -1, n even not a power of two
c=0
for n in range(6,131,2):
    if n&(n-1)==0: continue
    t=n&-n; L,F,has=ops(n)
    for d1 in range(3,n-2,2):
        assert t<=max(d1,n-d1)-1
    for a in (0,1):
        y=e(a,a+t); z=y
        # periodic: rule 90 is linear on one class; test return by iterating F with a bound
        for k in range(1,2**19):
            z=F(z)
            if z==y: break
        else: print("no return found within 2^19 steps n",n,"a",a); continue
        c+=1
print("y periodic, cases:",c)
# (2) deleting ones, then sources, of random domain states; adding order of Lemma domaingamma
c=0
for n in list(range(6,64,2))+[64,128,256]:
    L,F,has=ops(n)
    for _ in range(200):
        x=rand_dom(n); assert isdom(x,n) and isdom(F(x),n) and not has(x,7)
        s=sources(x)
        # adding order
        w=e(s[0],s[1]); assert isdom(w,n)
        for q in s[2:]+[i for i in ones(x) if i not in s]:
            w|=1<<q; assert isdom(w,n); c+=1
        assert w==x
        # deleting order of Prop. even
        w=x
        while len(sources(w))>2:
            s=sources(w); i=random.randrange(len(s)); g=[]; j=(s[i]+1)%n
            while j!=s[(i+1)%len(s)]:
                if w>>j&1: g.append(j)
                j=(j+1)%n
            random.shuffle(g)
            for q in g: w^=1<<q; assert isdom(w,n) and sources(w)==s
            w^=1<<s[i]; assert isdom(w,n) and len(sources(w))==len(s)-2 and max(lens(w,n))>=9
print("intermediate states all domain states:",c)
# (3) Prop. indices, n=2^k
for k in range(3,13):
    n=2**k; L,F,has=ops(n)
    assert all(has(e(0),v) for v in (1,2,4)) and has(F(e(0)),5)
    w=F(F(e(0)))^e(1); assert w==e(n-2,1,2)
    assert has(F(w),7) and not any(has(z,7) for z in (e(0),F(e(0)),w))
    x=e(0,3); assert isdom(x,n)
    z=x; got=set()
    for _ in range(8): got|={v for v in range(8) if has(z,v)}; z=F(z)
    assert {3,6}<=got
    if k%2:
        q=(n-5)//3; assert 5+3*q==n and q%2==1
        y=e(0,1,2,*range(5,n,3)); x=y^2
        assert sources(x)==[0]+list(range(5,n,3)) and lens(x,n)==[5]+[3]*q and isdom(x,n)
        assert F(F(y))==L(y) and has(y,7)
print("Prop. indices steps ok, k=3..12")
