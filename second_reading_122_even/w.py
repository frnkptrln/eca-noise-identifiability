import re,glob,sys
P='/home/claude/eca-noise-identifiability/proofs_122_even/'
def F(x,n):
    M=(1<<n)-1;l=((x<<1)|(x>>(n-1)))&M;r=((x>>1)|((x&1)<<(n-1)))&M
    return (~x&(l|r)|x&(l^r))&M
# witnesses of basinz: b reaches 0; b+e_j periodic
for n in range(4,64,2):
    s=open(P+f'out/basinz122_{n}.txt').read(); d=dict(l.split('=') for l in s.split() if '=' in l)
    if 'witness_b' in d:
        b=int(d['witness_b'],16);j=int(d['witness_j']);x=b^(1<<j);c=0
        while b and c<10**5:b=F(b,n);c+=1
        y=F(x,n);p=1
        while y!=x and p<10**6:y=F(y,n);p+=1
        cb=sum(1<<i for i in range(0,n,2))
        print(n,"ok" if b==0 and y==x and x not in(0,cb,cb<<1) else "BAD",c,p,end='; ')
    else: print(n,"nowit",d['no_edge_into_zero'],end='; ')
print()
# doc table 7.2 vs q122 outputs
doc=open(P+'PROOF_122_even.md').read()
for l in doc.splitlines():
    c=[a.strip() for a in l.strip('|').split('|')]
    if len(c)==13 and c[0].isdigit():
        n=int(c[0]); s=open(P+f'out/q122_{n}.txt').read()
        g=lambda k:re.search(rf'^{k}=(\d+)',s,re.M).group(1)
        sz,co=re.search(r'closed_class_0: size=(\d+) codes=(\d+)',s).groups()
        z=re.search(r'special_zero.*closed=(\d)',s).group(1);cb=re.search(r'special_cb.*closed=(\d)',s).group(1)
        miss=[format(v,'03b') for v in range(8) if str(v) not in co]
        ok=[c[1]==g('cycles'),c[2]==g('closed_classes')=='1',c[3]==sz,(c[4]=='yes')==(z=='1'),(c[5]=='yes')==(cb=='1'),c[6]==g('in_degree_of_zero'),c[7]==g('cycles_with_path_to_zero'),c[8]==g('in_degree_of_cb'),c[9]==(', '.join(miss) or 'none'),c[10]==('1' if miss else '0'),(c[12]=='yes')==(bin(n//2)[2:]==bin(n//2)[:1:-1])]
        print(n,all(ok),end='; ')
    if len(c)==6 and c[0].isdigit() and c[2].isdigit():
        n=int(c[0]);d=dict(a.split('=') for a in open(P+f'out/basinz122_{n}.txt').read().split() if '=' in a)
        if not(c[2]==d['rotation_classes_in_basin_of_zero'] and c[3]==d['states_in_basin_of_zero'] and (c[4]=='yes')==(d['stopped_at_first_hit']=='1')): print("BAD73",n)
print()
# kappa=2 states reaching 0 at n=10,18
for n in (10,18):
    M=(1<<n)-1; dead=0;direct=0
    for x in range(1,M):
        l=((x<<1)|(x>>(n-1)))&M;r=((x>>1)|((x&1)<<(n-1)))&M
        if ~l&x&~r: continue
        b=x^r;W=[i for i in range(n) if b>>i&1]
        k=sum((W[(i+1)%len(W)]-W[i])%n&1 for i in range(len(W)))
        if k!=2: continue
        y=x
        for _ in range(200): y=F(y,n)
        if y==0: dead+=1; direct+=F(x,n)==M
    print(n,dead,direct)
