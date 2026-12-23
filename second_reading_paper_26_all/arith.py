# W against the parameters (a, l, p); the short form for even n; n=2^k; Proposition 5.13 and proof steps by simulation
import sys,csv,re,os
NM=20000
W=lambda n:(n%3==2 and n>=5) or any((n>2 and n%B==2%B) or n%B==(1+B//2)%B for B in [2**b*(2**b+1) for b in range(2,16)])
par={}
for a in range(0,14):
  d=2**(a+1)+1
  for p in (1,2):
    l=1
    while p+l*d<=NM:
      if (a==0 and p==2) or (a>=1 and l%2**a==0 and (l//2**a-p)%2==0): par.setdefault(p+l*d,[]).append((a,l,p))
      l+=1
print('W = parameter set for 3..%d:'%NM, all((n in par)==bool(W(n)) for n in range(3,NM+1)))
fe=[f*(f-1) for f in (3,5,17,257)]
print('short form, even n:', all(bool(W(n))==any(n>2 and (n-2)%g==0 for g in fe) for n in range(4,NM+1,2)), fe)
print('2^k in W, k=2..14:',[k for k in range(2,15) if W(2**k)])
print('W, not 2 mod 3, <=130:',[n for n in range(3,131) if W(n) and n%3!=2])
for b in (2,3,4): print('B',2**b*(2**b+1),'residues 2 and',1+2**b*(2**b+1)//2)
def U(x):
  n=len(x); return [x[j]^(x[j-2]&(1^(x[j-1]&(1^x[j])))) for j in range(n)]
def src(x):
  o=[i for i,v in enumerate(x) if v]; n=len(x); s=[]
  for i,q in enumerate(o):
    g=(q-o[i-1])%n or n
    if g%2: s.append(q)
  return s
def p(x):
  s=src(x); n=len(x); return sum(1 for i in range(len(s)) if len(s)>1 and (s[(i+1)%len(s)]-s[i])%n==1)
cnt=0;bad=0
for n in range(5,601):
  for a,l,q in par.get(n,[]):
    r=2**a;d=2*r+1;y=[0]*n
    y[0]=1
    if q==2:y[1]=1
    for i in range(1,l+1):
      b=q+(i-1)*d; y[b]^=1
      for k in range(1,r+1):
        N=(l-i)*(r+1); y[b+2*k]=1 if (N&k)==k else 0
    ok=p(y)==q and len(src(y))==q+l
    x=list(y);seen=False
    for t in range(r+1):
      seen|=any(x[i]&x[i-1]&x[i-2] for i in range(n)); x=U(x)
    ok&= x==[y[(i-d)%n] for i in range(n)] and seen
    z=list(y);z[q-1]^=1; ok&= p(z)==0 and len(src(z))>=1
    # domain lengths claimed in the proof
    s=src(z);L=sorted((s[(i+1)%len(s)]-s[i])%n or n for i in range(len(s)))
    ok&= L==sorted([d]*(l-1)+[2+d] if q==2 else [d]*(l-2)+[2*d+1])
    cnt+=1;bad+=not ok
print('Proposition 5.13: cases n<=600:',cnt,'failures',bad,'largest a',max(a for n in range(5,601) for a,_,_ in par.get(n,[])))
R='/home/claude/wt/r73/'
rows=list(csv.DictReader(open(R+'data/fw_sweep.csv')))
def ks(n): return 2 if (n&(n-1))==0 and n.bit_length()%2==1 else (0 if W(n) and n&(n-1) else 1)
rr=[r for r in rows if r['rule']=='26']
print('fw_sweep rule 26:',[(int(r['n']),int(r['kstar']),r['k_c']) for r in rr]); print('agree:',all(int(r['kstar'])==ks(int(r['n'])) for r in rr))
res=[]
for n in range(8,31):
  t=open(R+f'proofs_open_c/out/g1/g1_26_{n}.txt').read()
  c=int(re.search(r'closed_classes=(\d+)',t)[1]); codes=re.search(r'closed_class_0:.*codes=(\d+)',t)[1]
  res.append((n,c,codes, (codes=='01234567')==(ks(n)==0) and c==1))
print('g1 files n=8..30 agree:',all(q[3] for q in res),res)
