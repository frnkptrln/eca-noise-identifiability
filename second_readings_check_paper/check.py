# own check; from the definitions of the paper
def F(rule,x,n):
    y=0
    for i in range(n):
        c=((x>>((i-1)%n))&1)<<2|((x>>i)&1)<<1|(x>>((i+1)%n))&1
        y|=((rule>>c)&1)<<i
    return y
def analyse(rule,n):
    N=1<<n; f=[F(rule,x,n) for x in range(N)]
    end=[-1]*N; cyc=[]
    for s in range(N):
        path=[];x=s;pos={}
        while end[x]<0 and x not in pos: pos[x]=len(path);path.append(x);x=f[x]
        if end[x]<0:
            c=len(cyc);cyc.append(path[pos[x]:])
        else:c=end[x]
        for y in path:end[y]=c
    per=[False]*N
    for c in cyc:
        for x in c:per[x]=True
    return f,end,cyc,per
b=lambda x,i,n:(x>>(i%n))&1
def chi_new(x,n):
    o=[i for i in range(n) if x>>i&1]
    if len(o)<2:return 0
    return sum((o[k]-o[(k+1)%len(o)])%2 for k in range(len(o)))
def chi_old(x,n): # ordered pairs (one, next one)
    o=[i for i in range(n) if x>>i&1]
    if len(o)<2:return 0
    return len([1 for p,q in zip(o,o[1:]+o[:1]) if p%2!=q%2])
def chi_gap(x,n):
    o=[i for i in range(n) if x>>i&1]
    return sum((((o[k]-o[k-1]-1)%n)+1)%2 for k in range(len(o)))
def walls(x,n):return sum(b(x,i,n)!=b(x,i+1,n) for i in range(n))
def frozen(x,n):
    s=0
    for i in range(n):
        if b(x,i-1,n) and not b(x,i,n) and b(x,i+1,n):
            for j in(i-1,i,i+1): s|=1<<(j%n)
    return s
bad=0
for n in range(4,15,2):
    E=sum(1<<i for i in range(0,n,2));O=E<<1
    for x in range(1<<n):
        a,o,g=chi_new(x,n),chi_old(x,n),chi_gap(x,n)
        bad+= not(a==o==g and a%2==0 and (a==0)==(x&~E==0 or x&~O==0))
        ones=[i for i in range(n) if x>>i&1]
        if len(ones)==2 and (ones[0]-ones[1])%2: bad+= a!=2
print("chi: n=4..14 even, violations",bad)
# moves, quantity constant on cycles, flips which change the end cycle's quantity never stay (trivial consequence, tested)
for rule,q,ns in((43,walls,range(3,13)),(142,walls,range(3,13)),(26,chi_gap,range(3,13)),(94,frozen,range(3,13)),
   (154,lambda x,n:int(x&sum(1<<i for i in range(0,n,2))!=0 and x&sum(1<<i for i in range(1,n,2))!=0),range(4,13,2))):
    for n in ns:
        f,end,cyc,per=analyse(rule,n)
        const=all(len({q(x,n) for x in c})==1 for c in cyc)
        stay=chg_stay=per_other=0; stayM=0
        for k,c in enumerate(cyc):
            for x in c:
                for j in range(n):
                    y=x^(1<<j)
                    if end[y]==k:
                        stay+=1
                        if per[y]:
                            per_other+=1
                            if q(y,n)!=q(x,n):chg_stay+=1
        print(rule,n,"const",const,"flips that return to their cycle",stay,"of these to a periodic state",per_other,"with changed quantity",chg_stay)
# rule 94
def block(x,n):  # cyclic word over 01,011 with >=1 zero: no 00, no 111, at least one 0, 
    if x==(1<<n)-1:return None
    z=[i for i in range(n) if not b(x,i,n)]
    L=[((z[(k+1)%len(z)]-z[k]-1)%n)+1 for k in range(len(z))]
    return L.count(2) if all(l in(2,3) for l in L) else None
for n in range(3,15):
    full=(1<<n)-1
    f,end,cyc,per=analyse(94,n)
    B={x for x in range(1<<n) if block(x,n) is not None}
    Z={x for x in range(1<<n) if frozen(x,n)==full}
    out={}
    for k,c in enumerate(cyc): out[k]={end[x^(1<<j)] for x in c for j in range(n)}-{k}
    a0={end[x] for x in B if block(x,n)==0}
    leaves=[k for k in a0 if out[k]]
    # every cycle path to a block word
    BW={end[x] for x in B}; R=set(BW);ch=True
    while ch:
        ch=False
        for k in out:
            if k not in R and out[k]&R:R.add(k);ch=True
    # direct edges for swap and split
    sw=swd=sp=spd=0
    for x in B:
        for p in range(n):
            w=lambda m:[b(x,p+i,n) for i in range(m)]
            if n>=5 and w(5)==[0,1,0,1,1] and b(x,p+5,n)==0:
                xp=x^(1<<(p+2)%n)^(1<<(p+3)%n); sw+=1; swd+= end[xp] in out[end[x]]
            if n>=8 and w(8)==[0,1,0,1,1,0,1,1] and b(x,p+8,n)==0:
                t=[0,1]*4; xp=x
                for i in range(8):
                    if b(xp,p+i,n)!=t[i]:xp^=1<<((p+i)%n)
                sp+=1; spd+= end[xp] in out[end[x]]
    print("94 n",n,"block=fully frozen",B==Z,"allones in Z",full in Z,"a0 cycles",len(a0),"with leaving edge",len(leaves),"all reach block word",len(R)==len(cyc),
      "swaps",sw,"single-edge",swd,"splits",sp,"single-edge",spd)
# 4
n=10;x=1|8;y=x;t=0
orb=[x]
while True:
    y=F(26,y,n);t+=1
    if t==10:print("F^10 x = x+e_7:",y==x^(1<<7))
    if y==x:break
print("period",t)
