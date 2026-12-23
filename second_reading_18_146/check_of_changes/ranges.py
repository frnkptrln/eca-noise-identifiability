import re,os,csv,hashlib
R='/home/claude/eca-noise-identifiability/'
sp={4,7,8,15,16,31,32}
def rd(p): return open(R+p).read()
# big18
ok=True
for n in range(4,33):
    t=rd(f'proofs_18_146/out/big18/big18_{n}.txt'); ok&=t.count('every_cycle_has_path_to_zero=1')==2
    ok&=t.count('edge_leaves_zero=%d'%(n not in sp))==2; ok&=os.path.getsize(R+f'proofs_18_146/out/big18/classes_{n}.txt')>0
print('big18 n=4..32: path for all, edge leaves zero iff not special:',ok)
cur=None;seen={}
for l in rd('verify_18_146/out/necklace.txt').split('\n'):
    m=re.match(r'n (\d+) ',l)
    if m: cur=int(m[1])
    m=re.match(r'rule (\d+) cycles .*every_cycle_has_path_to_zero (\d) edge_leaves_zero (\d)',l)
    if m: seen[cur,int(m[1])]=(m[2]=='1' and (m[3]=='0')==(cur in sp))
print('necklace:',set(seen)=={(n,r) for n in range(4,33) for r in (18,146)},all(seen.values()))
s={}
for r in(18,146):
    for n in range(4,33):
        p=R+f'proofs_18_146/out/g1ring/g1_{r}_{n}.txt'
        if os.path.exists(p): s[r,n]=open(p).read()
print('g1ring files:',len(s),min(n for r,n in s),max(n for r,n in s)); print(s[18,29]);print(s[18,16])
h=re.findall(r'^rule (\d+) n (\d+)$',rd('verify_18_146/out/direct.txt'),re.M)
print('direct.c:',{r:(min(int(n) for q,n in h if q==r),max(int(n) for q,n in h if q==r),sum(q==r for q,n in h)) for r in('18','146')})
rows=[r for r in csv.DictReader(open(R+'data/fw_sweep.csv')) if r['rule'] in('18','146')]
print('fw_sweep:',len(rows),sorted({int(r['n']) for r in rows}))
print('fw k*=2 at',[ (r['rule'],r['n']) for r in rows if r['kstar']=='2'],{r['k_c'] for r in rows})
print('files in out:',sum(len(f) for _,_,f in os.walk(R+'proofs_18_146/out')))
t=rd('proofs_18_146/scripts/seeds.py')
back=re.sub(r'Lemmas 5 and 6','Lemmas 4 and 5',t)
print('seeds now',hashlib.sha256(t.encode()).hexdigest()[:16])
for name,f in {'Lemma5->4,6->5':lambda m:'Lemma '+str(int(m[1])-1)}.items():
    b=re.sub(r'Lemma (\d)',f,back); print(name,hashlib.sha256(b.encode()).hexdigest()[:16],'old becdee92e9b3e5cf')
print('only Lemmas:',hashlib.sha256(back.encode()).hexdigest()[:16])
print([ (i+1,l) for i,l in enumerate(t.split('\n')) if 'Lemma' in l])
