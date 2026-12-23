import csv,glob,re,math
code=lambda v:format(v,'03b')
sw={}
for r in csv.DictReader(open('/home/claude/wt/r73/data/fw_sweep.csv')): sw[int(r['rule']),int(r['n'])]=r
def step(R,n,x):
    y=0
    for i in range(n):
        a=x>>((i-1)%n)&1;b=x>>i&1;c=x>>((i+1)%n)&1
        y|=(R>>(4*a+2*b+c)&1)<<i
    return y
def load(f):
    L=open(f).read().split('\n');h=dict(re.findall(r'(\w+)=(\S+)',L[0]));C=[]
    for l in L[1:]:
        if l.startswith('C'):
            p=l.split();C.append(dict(rep=int(p[1]),len=int(p[2]),cd=int(p[3]),K=int(p[4])>=0,sel=int(p[5]),id=int(p[6])))
    return h,C
def bits(n,x): return [x>>i&1 for i in range(n)]
def runs(n,x):  # cyclic runs (symbol,length); constant -> []
    b=bits(n,x)
    if len(set(b))==1:return []
    s=next(i for i in range(n) if b[i]!=b[i-1]);out=[]
    for k in range(n):
        v=b[(s+k)%n]
        if out and out[-1][0]==v: out[-1][1]+=1
        else: out.append([v,1])
    return out
def has(cd,s): return cd>>int(s,2)&1
def period(n,x):
    b=bits(n,x);return next(p for p in range(1,n+1) if n%p==0 and all(b[i]==b[(i+p)%n] for i in range(n)))
def word(w): return sum(int(c)<<i for i,c in enumerate(w))
def rot(n,x,k): k%=n;return ((x<<k)|(x>>(n-k)))&((1<<n)-1)
bad=[]
def T(name,n,ok):
    if not ok: bad.append((name,n))
    cnt.setdefault(name,[]).append(n)
cnt={}
F={}
for f in glob.glob('out/*.txt'):
    m=re.match(r'out/(def|g1)_(\d+)_(\d+)',f); h,C=load(f)
    if C: F[m[1],int(m[2]),int(m[3])]=(h,C)
# definitions vs sweep; Sel=K vs definitions
MIR=lambda R:sum((R>>v&1)<<((v&1)<<2|v&2|v>>2) for v in range(8)); CPL=lambda R:sum((1-(R>>v&1))<<(7-v) for v in range(8))
for (k,R,n),(h,C) in F.items():
    if k!='def':continue
    if h['closed']=='1': T('thmA def',(R,n),all(c['K']==bool(c['sel']) for c in C) and int(h['gmin'])==len(C)-1)
    if (R,n) in sw: T('sweep kv',(R,n),sw[R,n]['k_c']==h['k'] and sw[R,n]['kstar']==h['kstar'])
E35=lambda n:{'kst':int(n%3==0)}
def KV(R,n):
    if ('def',R,n) in F: return [int(z) for z in F['def',R,n][0]['k'].split('-')]
    if (R,n) in sw: return [int(z) for z in sw[R,n]['k_c'].split('-')]
def kvset(kv): return {code(v) for v in range(8) if kv[v]==1},max(kv)
for n in range(3,21):
    for R in (35,49,59,115,22,94,122,73,109,37,91,45,75,89,101,30,86,135,149):
        kv=KV(R,n)
        if kv is None: continue
        one,ks=kvset(kv); pw=(n&(n-1))==0
        if R in(35,49): 
            T(f'{R} kstar',n,ks==(n%3==0))
            if R==35:T('35d',n,one==(set() if n%3 else {'101'} if n>=6 else {'011','101','110'}))
        if R in(59,115): T(f'{R} kstar',n,ks==(n%3==0) and (n%3 or n<6 or one=={'010'}))
        if R==94: T('94 cor3.47',n,ks==(n%3==0 or n==4))
        if R==122: T('122.kst<=1',n,ks<=1 and (n%2==0 or (ks==1 and '010' in one)))
        if R in(73,109) and n>=10:T(f'{R}b',n,ks==0)
        if R in(37,91) and n>=8:T(f'{R}cd',n,(one==set() and ks==0) if n%6 in(0,5) else (one=={'010','101'} and ks==1))
        if R in(45,75,89,101) and n>=4:
            T(f'{R}cd',n,ks==0 if not pw else ks<=1)
        if R in(30,86,135,149) and n>=4:
            ex=any(n==q*2**k for q in(3,5) for k in range(9)); 
            if not ex:T(f'{R}c',n,ks==0)
def cyc(R,n,x):
    o=[x];y=step(R,n,x)
    while y!=x:o.append(y);y=step(R,n,y)
    return o
for (k,R,n),(h,C) in sorted(F.items()):
    if False:continue
    K=[c for c in C if c['K']]
    if R not in(35,22,94,122,73,37,45,30):continue
    u=0
    for c in K:u|=c['cd']
    if R==35:
        T('35 one closed',n,h['closed']=='1')
        kap=lambda x:len(runs(n,x))//2
        a0=3*math.ceil(n/3)-n
        for c in C:
            r=runs(n,c['rep']);W=bool(r) and all((s and l==1) or (not s and l in(1,2)) for s,l in r)
            S=bool(r) and not has(c['cd'],'101')
            T('35b types',n,(not r) or S or W); T('35b 101',n,has(c['cd'],'101')==(3*kap(c['rep'])>n))
            T('35c K',n,c['K']==(kap(c['rep'])<=math.ceil(n/3)))
            T('35c nonsel',n,(not c['K'])==(W and sum(1 for s,l in r if not s and l==1)>=a0+3))
            if S:T('35b F2=s',n,step(R,n,step(R,n,c['rep']))==rot(n,c['rep'],1))
            if W:T('35b F=s-1',n,step(R,n,c['rep'])==rot(n,c['rep'],-1))
    if R==22:
        x=1;t=0;seen=set()
        while x and x not in seen: seen.add(x);x=step(22,n,x);t+=1
        ret=x==0; z=[c for c in C if c['rep']==0][0]; alone=len(K)==1 and z['K']
        T('22 R(n)=> K one,0 in K',n,h['closed']=='1' and z['K']); T('22 alone iff returns',n,alone==ret)
        for q in range(2,8):
            if n in(2**q-1,2**q) or (q>=3 and n==2**q-2):T('22b time',n,ret and t==2**(q-1))
        if n%4==0:
            T('22c',n,ret==(n&(n-1)==0))
            if not ret:
                o=set(cyc(22,n,x)); c=[c for c in C if c['rep'] in o][0]; T('22c codes',n,c['cd']==255 and not alone)
    if R==94 and n>=5 and n%3:
        E=[c for c in C if not has(c['cd'],'101')];EK=[c for c in E if c['K']];pw=n&(n-1)==0
        T('94 K>=E',n,h['closed']=='1' and all(c['K'] for c in C if has(c['cd'],'101')) and u==255)
        if n>=8:
            T('94 emptyK d',n,len(EK)==(1 if pw and n%6==2 else n//2 if n%6==2 else 0))
            T('94 zero b',n,any(c['rep']==0 for c in EK)==(pw and n%6==2))
            if n%6==2:
                x=word('11111100'+'111100'*((n-8)//6))
                for _ in range(5000):x=step(94,n,x)
                CZ=set(cyc(94,n,x)); T('94 emptyK b',n,{c['rep'] for c in EK}=={min(cyc(94,n,rot(n,x,i))) for i in range(n)})
                if not pw:T('94 emptyK c',n,[i for i in range(n) if rot(n,x,i) in CZ]==[0,n//2])
    if R==122:
        cb=word(('01'*n)[:n]) if n%2==0 else None
        for c in C:T('122 checker',n,has(c['cd'],'010')==(n%2==0 and c['rep']==min(cb,step(122,n,cb))))
        T('122 one closed',n,h['closed']=='1')
        if n%2==0: T('122 kst iff',n,KV(122,n) is None or (max(KV(122,n))==0)==(u==255)); print('122',n,'CB in K',[c['K'] for c in C if has(c['cd'],'010')],'K* =',KV(122,n) and max(KV(122,n)))
        elif bin(n+1).count('1')==1: print('122 odd',n,'K={0}?',len(K)==1 and K[0]['rep']==0,'m',len(C))
    if R==73:
        if n>=10:T('73b',n,h['closed']=='1' and u==255)
    if R==37:
        q=lambda x:(not runs(n,x)) or all(l>=(2 if s else 4) for s,l in runs(n,x))
        if n>=11:
            T('37b',n,h['closed']=='1')
            for c in C:
                Q=q(c['rep'])
                if Q:
                    r1=len(runs(n,c['rep']))//2;T('37a',n,c['len']==2 and all(q(y) for y in cyc(37,n,c['rep'])) and 6*r1<=n)
                    if r1==n//6:T('37b quiet max in K',n,c['K'])
                if c['K'] and n%6 not in(0,5):T('37c',n,Q)
            T('37d',n,(u==255)==(n%6 in(0,5)))
    if R in(45,30):
        ex={}
        if R==45:
            ex[0]=2
            if n%3==0:
                for i in range(3):ex[rot(n,word('001'*(n//3)),i)]=1
                ex[min(rot(n,word('011'*(n//3)),i) for i in range(3))]=3
        else:
            ex[0]=1
            if n%2==0:ex[word('01'*(n//2))]=1;ex[word('10'*(n//2))]=1
            if n%5==0:ex[min(rot(n,word('11100'*(n//5)),i) for i in range(5))]=5
            if n%12==0:
                for i in range(12):
                    o=cyc(30,n,rot(n,word('111110000100'*(n//12)),i));ex[min(o)]=3
                T('30 four w-cycles',n,len(ex)==1+2+4)
        T(f'{R}b exceptions',n,{c['rep']:c['len'] for c in C if c['cd']!=255}==ex)
# all-state checks
for n in range(3,15):
    N=1<<n
    for R in(45,30,73,35):
        im=[step(R,n,x) for x in range(N)]
        if R in(45,30) and n>=4:
            P=[period(n,x) for x in range(N)]
            for x in range(N):
                y=im[x]
                if R==45: 
                    if not(P[x]==P[y] or P[x]==2*P[y]):T('45a',n,False)
                else:
                    if y==0: ok=x in(0,N-1)
                    elif y==N-1: ok=n%3==0 and x in {rot(n,word('001'*(n//3)),i) for i in range(3)}
                    else: ok=P[x] in(P[y],2*P[y])
                    if not ok:T('30a',n,False)
            T(f'{R}a',n,True)
            if R==45 and n%3==0:
                S={rot(n,word(w*(n//3)),i) for w in('001','011') for i in range(3)};T('45b no other preimage',n,all(x in S for x in range(N) if im[x] in S))
            if R==30 and n%2==0:
                S={word('01'*(n//2)),word('10'*(n//2))};T('30b cb preimage',n,all((im[x]==y)==(x==y) for y in S for x in range(N)))
        if R==73:
            def walls(x):
                b=bits(n,x);return {i for i in range(n) if b[i] and b[(i+1)%n] and not b[i-1] and not b[(i+2)%n]}
            T('73a',n,all(walls(x)<=walls(im[x]) for x in range(1,N-1)))
        if R==35:T('35a',n,all(len(runs(n,x))==len(runs(n,im[x]))>0 for x in range(1,N-1)))
for n in(3,7,15,31,63):
    x=1
    for t in range(1,n+1):
        x=step(122,n,x)
        if t==n-1:ok=x==(1<<n)-1
    T('122 seed',n,ok and x==0)
for k,v in cnt.items():
    s=sorted(set(v));print(k,':',len(v),'checks, n =',(s if len(s)<25 else f'{len(s)} pairs'))
print('BAD',bad[:40],len(bad))
