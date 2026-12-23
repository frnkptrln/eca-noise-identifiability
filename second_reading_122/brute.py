# own code: exhaustive checks on small rings, rule 122
import sys
from collections import deque
def F(x,n):
    m=(1<<n)-1
    l=((x<<1)|(x>>(n-1)))&m; r=((x>>1)|((x&1)<<(n-1)))&m
    return (l|r)&~(l&x&r)&m
def codes(x,n):
    s=0
    for i in range(n):
        s|=1<<(4*(x>>((i-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1))
    return s
def rot(x,k,n):
    k%=n; return ((x<<k)|(x>>(n-k)))&((1<<n)-1)
def iso(x,n): return {i for i in range(n) if x>>i&1 and not x>>((i+1)%n)&1 and not x>>((i-1)%n)&1}
def chains(x,n):
    I=iso(x,n); out=[]
    for j in I:
        if (j-2)%n not in I:
            m=1
            while (j+2*m)%n in I: m+=1
            out.append((j,m))
    return I,out
allc=255
for n in range(3,int(sys.argv[1])+1):
    N=1<<n; f=[F(x,n) for x in range(N)]; C=[codes(x,n) for x in range(N)]
    cyc=[-1]*N; cycles=[]; per=[]
    for x in range(N):
        if cyc[x]>=0: continue
        path=[];pos={};y=x
        while cyc[y]<0 and y not in pos: pos[y]=len(path);path.append(y);y=f[y]
        if cyc[y]<0:
            cl=path[pos[y]:]; k=len(cycles); cycles.append(cl)
        else: k=cyc[y]
        for z in path: cyc[z]=k
    cb=set()
    if n%2==0: cb={sum(1<<i for i in range(a,n,2)) for a in (0,1)}
    err=[]
    for k,cl in enumerate(cycles):
        for x in cl:
            if C[x]>>2&1 and x not in cb: err.append(('ThmC',x))
        W=set()
        if n%4==0:
            w=sum(1<<i for i in range(n) if i%4!=3); W={rot(w,s,n) for s in range(4)}
        special=cl==[0] or cl[0] in cb or cl[0] in W
        both=any(C[x]>>3&1 and C[x]>>4&1 for x in cl)
        if special==both: err.append(('L1',cl))
        if cl[0] in W and (len(cl)!=2 or any(C[x]!=0b11101000 for x in cl)): err.append(('W',cl))
    for x in range(N):
        fl=C[x]
        for j in range(n): fl|=C[x^(1<<j)]
        if any(C[x]>>u&1 and C[x]>>(7-u)&1 for u in range(4)) and fl!=255: err.append(('L2',x))
        if x!=N-1 and not (fl>>2&1): err.append(('C4',x))
    if n<=12 or n<=14:
        for y in range(N):
            if y in cb: continue
            x=f[y]
            I,ch=chains(y,n); Ix=iso(x,n); tot=set();sz=0;kids=[]
            for j0,m in ch:
                j1=j0+2*(m-1); l=1-(y>>((j0-3)%n)&1); r=1-(y>>((j1+3)%n)&1)
                k={(j0+2*i+d)%n for i in range(m) for d in(-1,1)}&Ix
                if len(k)!=m-1+l+r: err.append(('size',y))
                if tot&k: err.append(('disj',y))
                tot|=k; kids.append((k,l,r,j0,j1))
            if tot!=Ix: err.append(('C2a',y))
            if x in cb: continue
            I2,ch2=chains(x,n)
            sets={frozenset((a+2*i)%n for i in range(m)):(a,a+2*m-2) for a,m in ch2}
            if len(ch2)>len(ch): err.append(('C2c',y))
            for k,l,r,j0,j1 in kids:
                if len(ch2)==len(ch) and frozenset(k) not in sets: err.append(('C2c2',y))
                if k and frozenset(k) in sets:
                    a,b=sets[frozenset(k)]
                    if l==0 and not x>>((a-3)%n)&1: err.append(('C3l',y))
                    if r==0 and not x>>((b+3)%n)&1: err.append(('C3r',y))
    # G1, V, gamma unnecessary if one closed class
    m=len(cycles); E=[set() for _ in range(m)]
    for k,cl in enumerate(cycles):
        for x in cl:
            for j in range(n):
                d=cyc[x^(1<<j)]
                if d!=k: E[k].add(d)
    def reach(a):
        s={a};q=[a]
        while q:
            for b in E[q.pop()]:
                if b not in s: s.add(b);q.append(b)
        return s
    Rr=[reach(a) for a in range(m)]
    closed={frozenset(Rr[a]) for a in range(m) if all(a in Rr[b] for b in Rr[a])}
    z=cyc[0]; info=''
    if n%2==0:
        c=cyc[min(cb)]
        if E[z]!={c}: err.append(('R1edge',E[z]))
        D=sum(1<<i for i in range(1,n,2))|1
        om={cyc[rot(D,s,n)] for s in range(n)}-{c}
        if E[c]!=om: err.append(('R2edge',n))
        if (n in(6,14))!=(frozenset({z,c}) in closed): err.append(('R4',n))
        info=f'CB in K {all(c in K for K in closed)}'
    elif (n in (3,7,15,31))!=(not E[z]): err.append(('PropS',n))
    ks=None
    if len(closed)==1:
        K=next(iter(closed))
        # k_v from (1): gamma(C)=m-1 on K; other gamma >= m; k_v=0/1 test by one-flip closure from K
        un=0
        for k in K:
            for x in cycles[k]: un|=C[x]
        one=0   # states reachable from K at resistance <=1
        seen=set()
        for k in K:
            for x in cycles[k]:
                for j in range(n):
                    y=x^(1<<j)
                    while y not in seen: seen.add(y); one|=C[y]; y=f[y]
        ks=0 if un==255 else (1 if un|one==255 else '>1?')
        info+=f' codes K {[v for v in range(8) if un>>v&1]}'
        if ks not in(0,1): err.append(('T3',n))
        if n%2 and (ks!=1 or un>>2&1): err.append(('T3b',n))
    print(n,'cycles',m,'closed',len(closed),sorted(map(len,closed)),'{0} in K',[z in K for K in closed],info,'k*',ks,'violations',err[:4],len(err),flush=True)
