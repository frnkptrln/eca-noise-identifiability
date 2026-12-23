"""Own checks of Lemma 3, 4, 6, 7, 8 and Section 6 of PROOF_73 (own code)."""
import itertools, re, sys
f=lambda a,b,c:73>>(4*a+2*b+c)&1
def F(x):
    n=len(x);return tuple(f(x[i-1],x[i],x[(i+1)%n]) for i in range(n))
def flip(x,j):
    x=list(x);x[j%len(x)]^=1;return tuple(x)
def cyc(x):
    seen={};
    while x not in seen: seen[x]=len(seen);x=F(x)
    c=[x];y=F(x)
    while y!=x:c.append(y);y=F(y)
    return frozenset(c)
# --- Lemma 3 on whole rings, all tight cycles, all phases, all positions
def ring(L,ph,off):
    n=sum(L)+2*len(L);x=[0]*n;p=off;ends=[]
    for l,h in zip(L,ph):
        ends.append(p%n)
        if l==3 and h:x[(p+1)%n]=1
        x[(p+l)%n]=x[(p+l+1)%n]=1;p+=l+2
    return tuple(x),ends
def decode(c):
    x=min(c);n=len(x);w=[i for i in range(n) if not x[i-1] and x[i] and x[(i+1)%n] and not x[(i+2)%n]]
    return tuple(w)
# moves as (windows before, sequence of (word, position), windows after)
M=[((1,2),[('01100',2),('01110',2)],(2,1)),((3,1),[('000110',3),('011110',4)],(1,3)),((2,2),[('001100',3)],(3,1)),
   ((1,1,1),[('0110110',4),('0001000',5)],(3,2)),((3,2),[('0001100',5),('0100010',3)],(1,1,1)),
   ((3,3),[('00011000',4),('01101000',6)],(1,1,2)),((3,3),[('00011010',4),('01101110',7)],(1,1,2))]
M+=[(a[::-1],[(w[::-1],len(w)+1-j) for w,j in s],b[::-1]) for a,s,b in M]
def comps(n):
    if n==0: yield ();return
    for l in(1,2,3):
        if l+2<=n:
            for r in comps(n-l-2): yield (l,)+r
cnt=0
for n in range(10,18):
    for L in comps(n):
        for a,s,b in M:
            k=len(a)
            if len(L)<k or L[:k]!=a: continue
            rest=L[k:]
            for ph in itertools.product(*[(0,1) if l==3 else (0,) for l in L]):
                if a==(3,3) and (ph[0]==ph[1])!=(s[0][0]=='00011000') and (ph[0]==ph[1])!=(s[0][0]=='00011000'[::-1]): continue
                x,_=ring(L,ph,0);ln=sum(a)+2*(k-1);ok=True
                for w,j in s:
                    w=tuple(map(int,w))
                    # move along the cycle until the word appears on cells 0..ln-1
                    c=cyc(x);cand=[y for y in c if y[:ln]==w]
                    if not cand: ok=False;break
                    for _ in range(0):pass
                    y=cand[0];x=flip(y,j-1)
                    e=cyc(x);x=next(iter(e))
                assert ok,(n,L,a,s,ph)
                t,_=ring(b+rest,(0,)*(len(b)+len(rest)),0)
                assert decode(cyc(x))==decode(cyc(t)) and len(decode(cyc(x)))==len(b+rest);cnt+=1
                # other windows keep length and contents type: decode compares all walls
print('Lemma 3 on rings n=10..17, all tight words and phases:',cnt,'cases')
# --- Lemma 6
H=[(1,0,0),(1,0,1),(0,0,0),(0,1,1)];h=lambda a,r:H[a%4][r%3]
for a in range(4):
    for r in range(3): assert h(a,r+1)==f(h(a-1,r+1),h(a,r),h(a+1,r-1)) 
for r in range(3): assert h(0,r+1)==f(h(1,r-1),h(0,r),h(1,r-1))
for K in range(1,40):
    n=8*K;x=flip((1,)*n,0)
    for t in range(4*K-2):
        for i in range(-4*K+1,4*K+1):
            r=t-abs(i);w=(1-t%2) if r<0 else t%2 if r==0 else 0 if r==1 else h(abs(i),r)
            assert x[i%n]==w,(n,t,i)
        y=x;x=F(x)
    assert F(F(F(y)))==y and F(y)!=y and any(y) and not all(y)
print('Lemma 6, period exactly 3: n=8..312')
for n in range(5,300,2):
    x=flip(((0 if n%4==1 else 1),)*n,0)
    for t in range((n-5)//2+1):x=F(x)
    assert any(not x[i-1] and x[i] and x[(i+1)%n] and not x[(i+2)%n] for i in range(n))
print('6.1: odd n=5..299')
# --- odd states: (7),(8), Lemma 7
def odd(x):
    n=len(x)
    if len(set(x))==1:return False
    i=next(i for i in range(n) if x[i]!=x[i-1]);y=x[i:]+x[:i]
    return all(len(list(g))%2 for _,g in itertools.groupby(y))
def marks(u): return [j for j in range(len(u)) if u[j]]
def gaps(u,v):
    N=len(u);m=marks(u);out=[]
    for a,b in zip(m,m[1:]+[m[0]+N]): out.append((a,b-a,b-a==1 and v[a]==1))
    return out
def pre(u,v):
    """all odd preimages by Lemma 7, as (u,v,s)"""
    N=len(u);G=gaps(u,v);k=len(G);res=[]
    def ok(s):
        for i in range(k):
            a,b,c=s[i-1],s[i],s[(i+1)%k]
            if b and c: return False
            if G[i][2] and (a or b or c):return False
            if G[i][1]==1 and not G[i][2] and not(a or b or c):return False
        return True
    def rec(s):
        i=len(s)
        if i==k:
            if ok(s):res.append(tuple(s))
            return
        for b in(0,1):
            if b and (G[i][2] or G[i-1][2] or G[(i+1)%k][2] or (i and s[-1])):continue
            if i>=2 and G[i-1][1]==1 and not G[i-1][2] and not(s[-2] or s[-1] or b):continue
            rec(s+[b])
    rec([])
    out=[]
    for s in res:
        U=[1]*N;V=[0]*N
        for i,(a,l,J) in enumerate(G):
            for d in range(l):V[(a+d)%N]=s[i]
            if not s[i] and not s[i-1]:U[a]=0
        out.append((tuple(U),tuple(V),s))
    return out
join=lambda u,v:tuple(z for p in zip(u,v) for z in p)
for N in range(2,10):
    n=2*N;st={};
    for x in itertools.product((0,1),repeat=n):
        if len(set(x))==1:continue
        c=all(not x[2*j+1] or(x[2*j] and x[(2*j+2)%n]) for j in range(N))
        o=odd(x); firsts=[i for i in range(n) if x[i] and not x[i-1]]
        assert c==(o and firsts[0]%2==0)
        if c: st.setdefault(F(x),set()).add(x)
    for x in itertools.product((0,1),repeat=n):
        if len(set(x))==1 or not all(not x[2*j+1] or(x[2*j] and x[(2*j+2)%n]) for j in range(N)):continue
        p=pre(x[0::2],x[1::2]);S={join(a,b) for a,b,_ in p}
        assert len(S)==len(p) and S==st.get(x,set())
    assert st[(0,)*n]=={(1,0)*N}
print('(7), Lemma 7, D_1: all odd states n=4..18')
def word(u,v): return ''.join('J' if g[2] else str(g[1]) for g in gaps(u,v))
def rots(w): return {w[i:]+w[:i] for i in range(len(w))}
for N in range(2,28):
    lev=[((1,)*N,(0,)*N)];sz=[1];words={}
    for d in range(2,7):
        lev=[(a,b) for u,v in lev for a,b,_ in pre(u,v)];sz.append(len(lev))
        words[d]={word(u,v) for u,v in lev}
        if not lev:break
    if N%3:assert sz[2]==0
    else:
        MM=N//3;assert words[3]=={'3'*MM}
        if MM%2:assert sz[-1]==0 and len(sz)<=6
        else:assert words[6]==rots('24'*(MM//2))|rots('1113'*(MM//2)),words[6]
print('Lemma 8, words of D_3, D_6: N=2..27 (n=4..54)')
# --- the local steps of 6.6 without the symmetry: all chains z6<-z7<-z8 with z8 having a preimage
stat=dict(two=0,A=0,B=0,Bs=0)
for MM in (4,6,8,10,12):
    N=3*MM
    u=[0]*N
    for i in range(0,N,6):u[(i-1)%N]=1;u[(i+1)%N]=1   # gap 2 centred at i, gap 4 centred at i+3
    v=[0]*N
    for u7,v7,s in pre(tuple(u),tuple(v)):
        G6=gaps(u,v);S={(a,l):q for (a,l,_),q in zip(G6,s)}
        P=pre(u7,v7)
        if P:
            q=list(s);on=[i for i in range(len(q)) if q[i]]
            for i,j in zip(on,on[1:]+[on[0]+len(q)] if on else []): assert j-i>=3;stat['two']+=1
        G7=gaps(u7,v7)
        for u8,v8,s1 in P:
            if not pre(u8,v8):continue
            sp={}
            for (a,l,J),q in zip(G7,s1):
                for d in range(l):sp[(a+d)%N]=(q,a,l)
            def sm(m): return 0 if u7[m%N] else sp[m%N][0]   # m empty iff not a mark of z7
            G8={ (a+l)%N:(a,l,J) for a,l,J in gaps(u8,v8)}
            for sg in (1,-1):       # both directions
              for c in range(0,N,6):
                b=S[((c-1)%N,2)];a4=S[((c+1)%N,4)] if sg==1 else S[((c-5)%N,4)];bn=S[((c+sg*6-1)%N,2)]
                mi=(c+sg)%N;mp=(c+5*sg)%N
                def before(m): # gap of z8 that ends at m in direction sg, preceded by J ?
                    gg=gaps(u8,v8);k=len(gg)
                    if sg==1:
                        i=[(a+l)%N for a,l,_ in gg].index(m);return gg[i-1][2]
                    i=[a for a,_,_ in gg].index(m);return gg[(i+1)%k][2]
                if a4==0 and sm(mi)==0:
                    assert sm(mp)==0; stat['A']+=1
                    if not u7[mp]: assert u8[mp] and before(mp)
                # B: from m' of the previous a to m_i
                pa=S[((c-5)%N,4)] if sg==1 else S[((c+1)%N,4)];pm=(c-sg)%N
                if pa==0 and sm(pm)==0 and (u7[pm] or before(pm)):
                    assert a4==0 and sm(mi)==0; stat['B']+=1; stat['Bs']+=b
print('6.6, local steps on all chains z6..z9, M=4..12:',stat)
# --- symmetric states, n = 12 mod 24
for n in range(12,85,24):
    N=n//2;lev=[((1,)*N,(0,)*N)];sz=[]
    while lev:
        sz.append(len(lev))
        lev=[(a,b) for u,v in lev for a,b,_ in pre(u,v) if all(a[j]==a[-j%N] for j in range(N)) and all(b[j]==b[-j-1] for j in range(N))]
        if len(sz)>60:break
    print('symmetric, n=%d: depths'%n,sz)
