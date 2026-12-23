# Theorem 5.14 beyond the exhaustive range: every cyclic arrangement of p short and l long domains (length 2r+1), every choice of phases
# t-T_S in 0..r, long domains filled as in Step 6; keep those that are consistent (U^{r+1}=sigma^d); compare a<=2 and p>=3.
import itertools,sys,random
sys.path.insert(0,'.')
def U(x):
  n=len(x); return [x[j]^(x[j-2]&(1^(x[j-1]&(1^x[j])))) for j in range(n)]
def src(x):
  o=[i for i,v in enumerate(x) if v]; n=len(x); return [q for i,q in enumerate(o) if ((q-o[i-1])%n or n)%2]
def data(x):
  n=len(x);s=src(x);L=[(s[(i+1)%len(s)]-s[i])%n or n for i in range(len(s))]; return s,L
def odd(N,k): return N>=k and (N&k)==k
random.seed(26)
out={}
def test(a,l,p,trials):
  r=2**a;d=2*r+1;n=p+l*d;good=0
  for _ in range(trials):
    # gaps: number of long domains to the left of each short one
    g=[0]*p
    for _ in range(l): g[random.randrange(p)]+=1
    x=[]
    for q in range(p):
      ph=random.randrange(r+1)
      for m in range(g[q],0,-1):
        D=[0]*d;D[0]=1
        for k in range(1,r+1): D[2*k]=int(odd(ph+(m-1)*(r+1),k))
        x+=D
      x+=[1]
    y=x
    for _ in range(r+1): y=U(y)
    per= y==[x[(i-d)%n] for i in range(n)]
    s,L=data(x)
    if per:
      good+=1
      assert (p%2==0) if a==0 else (l%r==0 and (l//r-p)%2==0), (a,l,p)
      z=x;h=False
      for _ in range(r+1):
        h|=any(z[i]&z[i-1]&z[i-2] for i in range(n)); s,L=data(z); assert sorted(L)==[1]*p+[d]*l; z=U(z)
      assert h
  return good
for a in (0,1,2):
  for l in range(1,17):
    for p in range(1,7):
      g=test(a,l,p,1500)
      if g: out[(a,l,p)]=g
print('sampled 1500 fillings for each a<=2, l<=16, p<=6, seed 26; parameter triples with a periodic filling (all satisfy (a),(b)):',len(out))
print(out)
# random initial states, followed to a cycle
import collections
c=collections.Counter()
for n in (29,31,36,37,39,40,42,46):
  for _ in range(400):
    x=[random.randrange(2) for _ in range(n)]
    # transient: run, then detect
    seen={};t=0
    while tuple(x) not in seen and t<60000: seen[tuple(x)]=t;t+=1;x=U(x)
    if t>=60000: c['unfinished']+=1;continue
    if not src(x): c[(n,'chi 0')]+=1;continue
    s,L=data(x);p=L.count(1)
    if p==0: c[(n,'p 0')]+=1;continue
    d=max(L);l=len(L)-p;r=(d-1)//2;assert set(L)=={1,d} and r&(r-1)==0
    a=r.bit_length()-1;assert (p%2==0) if a==0 else (l%r==0 and (l//r-p)%2==0)
    y=x
    for _ in range(r+1): y=U(y)
    assert y==[x[(i-d)%n] for i in range(n)]
    c[(n,a,l,p)]+=1
print('random states, 400 for each n:',dict(c))
