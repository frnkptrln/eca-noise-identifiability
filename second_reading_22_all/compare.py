P='/home/claude/eca-noise-identifiability/proofs_22_all/out/'
own={int(a[0]):(a[1],int(a[2])) for a in (l.split() for l in open('seed_own.txt'))}
fam={2**k-2 for k in range(3,10)}|{2**k-1 for k in range(2,10)}|{2**k for k in range(2,10)}
und=[n for n in own if own[n][0]=='undecided']; zero=[n for n in own if own[n][0]=='zero']
print('own seed: zero at',zero,'; undecided',und,'; not rich',[n for n in own if own[n][0]=='POOR'])
print('Theorem 1 deviations',[n for n in own if n%4!=1 and n not in und and (n in fam)!=(n in zero)],'; return time not 2q',[n for n in zero if n%4!=1 and own[n][1]!=(n+2)//4*2])
dev=[]
for l in open(P+'seed22_3_320.txt'):
    if l[0]=='#': continue
    a=l.split(); n=int(a[0])
    if n not in und and a[1]!='-1' and (a[1]=='1')!=(n in zero) or n in zero and a[2]!=str(own[n][1]): dev.append(n)
print('against the stored seed table',dev)
fl={(int(a[0]),a[1]):a[4] for a in (l.split() for l in open('flips_own.txt'))}
b=c=0; no=[]
for n in range(40,257):
    if n in zero: continue
    need=[t for t,p in (('U8a',8),('U8b',8),('U10',10)) if n%p==0]
    if not need: b+=1
    elif all(fl.get((n,t)) in ('zero','rich') for t in need): c+=1
    else: no.append(n)
print('n=40..256: returning',len([n for n in zero if 40<=n<=256]),' by 8(b)',b,' by 8(c)',c,' left',no)
def step(x,n):
    f=(1<<n)-1; l=((x<<1)|(x>>(n-1)))&f; r=((x>>1)|(x<<(n-1)))&f
    return (l^x^r)&~((l&x)|(l&r)|(x&r))&f
for n in (11,22,33):
    st={int((w[i:]+w[:i])*(n//11),2) for w in ('00001001111','00001111001') for i in range(11)}
    s=int('00001001111'[::-1]*(n//11),2); res=[]
    for j in range(11):
        z=s^(1<<j)
        for _ in range(10): z=step(z,n)
        res.append(z in st)
    print('n',n,': F^10(s+e_j) is a state of type U11 or U11\', j=0..10:',res)
