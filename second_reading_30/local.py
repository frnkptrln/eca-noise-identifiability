"""Own check of (2), of the displays (5) and (6) under the hypotheses the proof has at that point, of the case v=000, of (7), of the distances
between rotations of w, and of Lemma 2 for all n by a finite graph.  Rule 30 by its number."""
import itertools
f=[30>>v&1 for v in range(8)]
def F(x):
    n=len(x); return tuple(f[4*x[i-1]+2*x[i]+x[(i+1)%n]] for i in range(n))
def blocks(x):                       # list of (a,b), starting at first block start; also start cell
    n=len(x); s=next(i for i in range(n) if x[i] and not x[i-1]); y=x[s:]+x[:s]; out=[];i=0
    while i<n:
        a=0
        while i<n and y[i]: a+=1;i+=1
        b=0
        while i<n and not y[i]: b+=1;i+=1
        out.append((a,b))
    return s,out
def build(bl): return tuple(c for a,b in bl for c in (1,)*a+(0,)*b)
def seqs(n,ok):
    def rec(r):
        if r==0: yield (); return
        for a in range(1,r):
            for b in range(1,r-a+1):
                if ok(a,b):
                    for t in rec(r-a-b): yield ((a,b),)+t
    return rec(n)
# (2)
def img(a,b): return (1,)+(0,)*(a-1)+((0,) if b==1 else (1,1) if b==2 else (1,)+(0,)*(b-2)+(1,))
for n in range(3,15):
    for x in itertools.product((0,1),repeat=n):
        if 0<sum(x)<n:
            s,bl=blocks(x); y=F(x); y=y[s:]+y[:s]; assert y==tuple(c for a,b in bl for c in img(a,b))
print('(2): all non-constant states n=3..14')
kind=lambda a,b:('P' if b==2 else 'U') if a==1 else ('R' if b==2 else 'S')
odd=lambda bl: all(a%2==1 and b%2==0 for a,b in bl)
nc=lambda x:0<sum(x)<len(x)
def five(bl): return all(kind(*bl[i-1]) in 'RS' for i in range(len(bl)) if kind(*bl[i]) in 'PU')
c5=c6=viol=0
for n in range(3,31):
    for bl in seqs(n,lambda a,b:a%2==1 and b%2==0):
        x=build(bl); y=F(x)
        if not nc(y): continue
        s,by=blocks(y)
        if not odd(by): continue
        c5+=1; assert five(by),(bl,by)                      # (5) for F x, from (4) for x and F x alone
        if not five(bl): continue
        c6+=1; k=[kind(*b) for b in bl]; m=len(k)            # bullets and (6), from (4),(5) for x and (4) for F x
        pos=0
        for i in range(m):
            assert k[i]!='U'
            if k[i]=='R': assert k[(i+1)%m] in 'RS'
            if k[i]=='S': assert k[(i+1)%m]=='P' and k[(i+2)%m] in 'RS'
            if k[i] in 'RS':
                r=0
                while y[(pos-r)%n]: r+=1
                assert y[(pos+1)%n]==0 and k[i-1] in 'RP' and r==(3 if k[i-1]=='R' else 5)
            pos+=sum(bl[i])
print('(5): %d states x with (4) for x and F x, n=3..30; bullets and (6): %d of them, with (5) for x'%(c5,c6))
# rest of case 101: hypotheses (4),(5) along x,Fx,..: which block sequences survive 4 steps?
surv=set()
for n in range(3,31):
    for bl in seqs(n,lambda a,b:a%2==1 and b%2==0):
        x=build(bl); ok=True; z=x
        for _ in range(6):
            z=F(z)
            if not nc(z) or not odd(blocks(z)[1]): ok=False;break
        if ok: surv.add((n,bl))
print('case 101, survivors of 6 steps, n<=30:',sorted({(n,tuple(sorted(set(b)))) for n,b in surv}))
# case 000: claim "block after a two-zero block is 110 or 11100, no block 100" needs (3) for x and F x; second step needs it for F x, F F x
three=lambda bl: all((b==1 and a<=2) or (b==2 and a<=3) for a,b in bl)
cnt=0
for n in range(3,23):
    for bl in seqs(n,lambda a,b:(b==1 and a<=2) or (b==2 and a<=3)):
        x=build(bl); y=F(x)
        if not nc(y) or not three(blocks(y)[1]) or all(b==1 for a,b in bl): continue
        assert (1,2) not in bl and all(bl[(i+1)%len(bl)] in ((2,1),(3,2)) for i in range(len(bl)) if bl[i][1]==2)
        z=F(y)
        if nc(z) and three(blocks(z)[1]):
            cnt+=1; assert all(b==(3,2) for b in bl)
print('case 000: states with (3) for x, Fx, FFx and a two-zero block, n=3..22: %d, all of them in Q'%cnt)
w=tuple(map(int,'111110000100')); print('distances of rotations of w:',sorted({sum(p!=q for p,q in zip(w,w[k:]+w[:k])) for k in range(1,12)}))
# finite graph
def im(t): return tuple(f[4*a+2*b+c] for a,b,c in zip(t,t[1:],t[2:]))
for v in range(8):
    vv=(v>>2,v>>1&1,v&1)
    for L in range(5,16):
        E=set()
        for t in itertools.product((0,1),repeat=L):
            u=t;good=True
            while len(u)>=3 and good:
                good=vv not in zip(u,u[1:],u[2:]); u=im(u)
            if good:E.add(t)
        while True:
            st={t[:-1] for t in E};en={t[1:] for t in E};E2={t for t in E if t[:-1] in en and t[1:] in st}
            if E2==E:break
            E=E2
        G={}
        for t in E:G.setdefault(t[:-1],[]).append(t[1:])
        def reach(a):
            S=set();T=[a]
            while T:
                for b in G.get(T.pop(),[]):
                    if b not in S:S.add(b);T.append(b)
            return S
        R={a:reach(a) for a in G};circ=set()
        scc={a:[b for b in G[a] if a in R[b] or b==a] for a in G if a in R[a]}   # out-edges inside the strong component of a
        simple=all(len(t)==1 for t in scc.values())
        if simple:
            for a in scc:
                s='';b=a
                while True:
                    s+=str(b[0]);b=scc[b][0]
                    if b==a:break
                circ.add(min(s[i:]+s[:i] for i in range(len(s))))
        if simple:print('code',''.join(map(str,vv)),'L=%d'%L,sorted(circ,key=lambda s:(len(s),s)));break
    else: print('code',vv,'not simple up to 15')
for s in ('1','01','001','00001','00111','000010011111'):
    x=tuple(map(int,s*(1 if len(s)>2 else 6)));seq=[''.join(map(str,x))]
    for _ in range(5):x=F(x);seq.append(''.join(map(str,x)))
    print(s,seq)
