# Own check of the words of Sections 5-7 of PROOF_37.md. States are strings; no code of the author.
import itertools,random,re
def F(x):
    n=len(x); return ''.join('1' if x[i-1]+x[i]+x[(i+1)%n] in('000','010','101') else '0' for i in range(n))
def Fk(x,k):
    for _ in range(k): x=F(x)
    return x
def runs(x):
    if len(set(x))==1: return [(x[0],len(x))]
    n=len(x); s=next(i for i in range(n) if x[i]!=x[i-1]); y=x[s:]+x[:s]
    return [(c,len(list(g))) for c,g in itertools.groupby(y)]
def r1(x): return 0 if len(set(x))==1 else sum(c=='1' for c,_ in runs(x))
def quiet(x): return len(set(x))==1 or all(l>=(4 if c=='0' else 2) for c,l in runs(x))
def rots(x): return {x[i:]+x[:i] for i in range(len(x))}
def comps(T,k):
    if k==1: yield (T,); return
    for a in range(T+1):
        for r in comps(T-a,k-1): yield (a,)+r
# Lemma 6, all states
for n in range(4,19):
    c=0
    for w in range(1,2**n-1):
        x=format(w,'0%db'%n)
        if x[0]!='1' or x[-1]!='0': continue
        R=runs(x);k=len(R)
        if any(a=='0' and l<3 for a,l in R): continue
        tri=[(R[i-1][1],R[(i+1)%k][1]) for i in range(k) if R[i]==('0',3)]
        if any(a>1 and b>1 for a,b in tri): continue
        if k<4 or not any(a==b==1 for a,b in tri): continue
        c+=1;y=Fk(x,2);assert len(set(y))==1 or r1(y)<r1(x),x
    print('Lemma 6 n',n,'states',c)
# table: flipped run -> s, word for the window [neighbour run a][flipped run][neighbour run a'], widened by one cell each side if E=1
Z=lambda k:'0'*k
O=lambda k:'1'*k
T={ 'Z12':(1,lambda a,b:Z(a+1)+'11'+Z(b+3),1,'m'),'Z13':(3,lambda a,b:Z(a+1)+'10001'+Z(b+1),1,'L6'),'Z22':(1,lambda a,b:Z(a+3)+'1'+Z(b+3),1,'m'),
'Z14':(2,lambda a,b:O(a-1)+'0001000'+O(b),0,{2:'L6',3:'S7',4:'S7'}),'Z23':(3,lambda a,b:Z(a+2)+'10001'+Z(b+1),1,'L6'),
'Z15':(2,lambda a,b:O(a-1)+'00010000'+O(b),0,{2:'L6',3:'S8'}),'Z24':(3,lambda a,b:Z(a+2)+'10001'+Z(b+2),1,'L6'),'Z33':(0,lambda a,b:O(a)+'0001000'+O(b),0,'S7'),
'Z16':(2,lambda a,b:O(a-1)+'000100000'+O(b),0,{2:'L6'}),'Z25':(3,lambda a,b:Z(a+2)+'100011'+Z(b+2),1,{2:'S8'}),'Z34':(0,lambda a,b:O(a)+'00010000'+O(b),0,'S8'),
'O11':(2,lambda a,b:Z(a-1)+'10001'+Z(b-1),0,'L6'),'O12':(2,lambda a,b:Z(a-1)+'10001'+Z(b),0,'L6'),'O13':(2,lambda a,b:Z(a-1)+'100011'+Z(b),0,{4:'S7',5:'S8'}),
'O22':(1,lambda a,b:O(a-2)+'0001000'+O(b-2),-1,'S7'),'O14':(2,lambda a,b:Z(a-1)+'1000111'+Z(b),0,{4:'S7'}),'O23':(1,lambda a,b:O(a-2)+'00010000'+O(b-2),-1,'S8')}
def kindS(z,m,r):  # which of S7,S8 hold
    out=set();n=len(z)
    for j in range(n):
        if z[j]=='1':
            q=z[:j]+'0'+z[j+1:]
            if quiet(q) and r1(q)==m:
                # position in its run
                l=1
                while q[(j-l)%n]=='0': l+=1
                k=1
                while q[(j+k)%n]=='0': k+=1
                L=l+k-1; ex=sorted([a-(4 if c=='0' else 2) for c,a in runs(q)],reverse=True)
                if (l,L)==(4,7) and ex[0]==3 and sum(ex[1:])==r-3 : out.add('S7')
                if L==8 and l in(4,5) and r==4 and sum(ex[1:])==0: out.add('S8')
    return out
def L6hyp(z):
    R=runs(z);k=len(R);tri=[(R[i-1][1],R[(i+1)%k][1]) for i in range(k) if R[i]==('0',3)]
    return all(l>=3 for a,l in R if a=='0') and not any(a>1 and b>1 for a,b in tri) and any(a==b==1 for a,b in tri)
seen={};lem5=0
for m in range(2,6):
  for r in range(1,5):
    for ex in comps(r,2*m):
      for start in '01':   # first run is the flipped one
        lens=[e+((4 if (i%2==0)==(start=='0') else 2)) for i,e in enumerate(ex)]
        sym=[start if i%2==0 else ('1' if start=='0' else '0') for i in range(2*m)]
        b=lens[0]
        for p in range(1,(b-1)//2+1):
            q=b-1-p
            a,a2=lens[-1],lens[1]
            flipped=start*p+sym[1]+start*q
            y=sym[-1]*a+flipped+''.join(s*l for s,l in zip(sym[1:-1],lens[1:-1]))   # starts at cell of run a
            n=len(y);name=('Z' if start=='0' else 'O')+'%d%d'%(p,q);s,fn,e,last=T[name];z=Fk(y,s)
            lem5+=1
            lens_=seen.setdefault(name,set());lens_.add(a)
            if name=='Z13' and a==2:
                assert r1(Fk(y,5))==m
                xx=sym[-1]*a+start*b+''.join(s_*l for s_,l in zip(sym[1:-1],lens[1:-1]))
                exp=list(xx)
                part='1111'+'01010'+O(a2-1)
                for i,c in enumerate(part): exp[(i-1)%n]=c
                assert ''.join(exp)==Fk(y,4),(y,Fk(y,4),exp); continue
            w=fn(a,a2);z2=z[-e:]+z[:-e] if e>0 else (z[1:]+z[:1] if e<0 else z)
            assert z2.startswith(w) and len(w)==a+b+a2+2*e,(name,y,z2,w)
            k=last if isinstance(last,str) else last[a]
            if k=='m': assert r1(z)==m
            if k=='L6': assert L6hyp(z) and r1(z)==m+1,(name,y,z)
            if k in('S7','S8'): assert k in kindS(z,m,r),(name,y,z)
print('table: flips checked',lem5,{k:sorted(v) for k,v in seen.items()})
# Lemma 7
I=lambda i:'0111110' if i==0 else '01111000'+'111000'*(i-1)+'11110'
J=lambda i:'01111000'+'111000'*i
Js=lambda i:J(i)[::-1]
c=0;rnd=random.Random(1)
def Em(R): return ''.join(('1'*(l-2) if s=='0' else '0'*(l+2)) for s,l in R[1:-1])
for h in (1,2,3,4):  # number of zero runs
    for inner in itertools.product(range(3),repeat=2*h-1):
        if h==4 and rnd.random()>.1: continue
        for fl in ((2,2),(2,3),(3,2)):
            R=[('1',fl[0])]+[('0',4+e) if i%2==0 else ('1',2+e) for i,e in enumerate(inner)]+[('1',fl[1])]
            E=''.join(s*l for s,l in R)
            for i in range(5):
                prs=[(I,I),(J,J),(Js,Js)] if fl==(2,2) else [(I,Js)] if fl==(2,3) else [(I,J)]
                for A,B in prs:
                    c+=1; assert Fk(E+A(i),3) in rots(Em(R)+B(i+1)),(E,i)
print('Lemma 7 cases',c)
# Lemma 8
c=0
for m in range(2,16):
    for pos in range(-1,2*m-1):
        E=[('1',2) if i%2==0 else ('0',4) for i in range(2*m-1)]
        if pos>=0: E[pos]=(E[pos][0],E[pos][1]+1)
        E=''.join(s*l for s,l in E)
        for zr,rr in ([('0001000','I')] + ([('00010000','J'),('00001000','J*')] if pos<0 else [])):
            y=E+zr;z=Fk(y,3*m-1)
            want=(['11'+I(m-1)] if rr=='I' and pos<0 else ['11'+J(m-1),'11'+Js(m-1)] if rr!='I' or pos!=m-1 else ['111'+I(m-1)])
            assert any(z in rots(w) for w in want),(m,pos,zr)
            u=F(z);assert all(l==1 for s,l in runs(u) if s=='1') and r1(u)==m+1
            g=sorted(l for s,l in runs(u) if s=='0');assert g==[2 if len(y)==6*m+3 else 3]+[5]*m
            if g[0]==2:
                assert F(u) in rots('1001'+'011101'*(m-1)+'01110') and Fk(u,2) in rots('110011000'+'111000'*(m-1))
                v=Fk(u,3);assert r1(v)==m and v.count('1')==m
            else: assert r1(Fk(u,2))<=m
            c+=1
print('Lemma 8 cases',c)
# Section 6
for n in range(11,121):
    if n%6 not in(0,5): continue
    k=n//6
    if n%6==0: w='0000100000'+'11'+'000011'*(k-2);a='0110101110'+'00'+'011000'*(k-2);b='000111000011'+'000011'*(k-2)
    else: w='00010000011'+'000011'*(k-1);a='01010111000'+'011000'*(k-1);b='01111000011'+'000011'*(k-1)
    assert len(w)==len(a)==len(b)==n and F(w)==a and F(a)==b and F(b)==w[3:]+w[:3],n
    S=set()
    x=w
    for _ in range(3*n):
        S|={x[i-1]+x[i]+x[(i+1)%n] for i in range(n)};x=F(x)
    assert len(S)==8 and x==w
print('w: n=11..120 ok')
for n in range(8,90):
    assert Fk('010'+'0'*(n-3),1)=='010'+'1'*(n-3) and Fk('010'+'0'*(n-3),2)=='111'+'0'*(n-3)
    for k in range(1,n//6+1):
        T_=n-6*k; x='0'*(T_+4)+'11'+'000011'*(k-1); assert len(x)==n and quiet(x)
        if T_>=7:
            y='00000'+'1'+'0'*(T_-2)+x[T_+4:]; assert Fk(y,2)=='0000111'+'0'*(T_-3)+x[T_+4:] and quiet(Fk(y,2)) and r1(Fk(y,2))==k+1
        if T_>=1:   # round trip
            R=[l for _,l in runs(x)];z=x;pos=T_+4-1
            for i in range(2*k):
                z=z[:pos]+('1' if z[pos]=='0' else '0')+z[pos+1:]; assert quiet(z)
                pos=(pos+R[(i+1)%(2*k)])%n
            assert z==x[1:]+x[:1],(n,k)
print('ways up and round trip: n=8..89 ok')
# Proposition 5 for all quiet states with m runs, larger n, both kinds of flips, all cells
tot=0
for n in range(13,41):
    m,r=divmod(n,6)
    if r in(0,5):continue
    for ex in comps(r,2*m):
        x=''.join(('0'*(4+e) if i%2==0 else '1'*(2+e)) for i,e in enumerate(ex))
        for j in range(n):
            y=x[:j]+('1' if x[j]=='0' else '0')+x[j+1:]
            t=0
            while r1(y)>m: y=F(y);t+=1;assert t<4*n
            tot+=1
print('Prop 5 flips n=13..40',tot)
