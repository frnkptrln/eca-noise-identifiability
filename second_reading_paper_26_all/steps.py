# Steps 1, 3, 4, 5 of the proof of Theorem 5.14, followed domain by domain; and the C_1 step in the proof of Theorem 5.16 for n = 8..128.
import random
from waves_lib import U,src,data,odd
def follow(x,T):
  n=len(x);s,L=data(x);ids=list(range(len(s)));dom=dict((s[i],(i,L[i])) for i in range(len(s)))
  d=max(L);r=(d-1)//2;p=L.count(1);l=len(L)-p
  js={i:[] for i in ids if L[i]==1};jx={i:[] for i in ids if L[i]>1}
  for t in range(1,T+1):
    y=U(x);nd={};done=set()
    for q in list(dom):
      i,ln=dom[q]
      if ln==1:
        k=(q+1)%n
        if y[k]==0:                                   # the next source is killed: jump
          j,e=dom[k];assert e>1 and k not in done
          assert all(y[(q+o)%n]==0 for o in range(1,e)) and y[(q+e)%n]==1
          nd[q]=(j,e);nd[(q+e)%n]=(i,1);done|={q,k};js[i].append((t,j));jx[j].append((t,i))
    for q in dom:
      if q not in done: nd[q]=dom[q]
    s2,L2=data(y);assert {a:b for a,b in zip(s2,L2)}=={q:nd[q][1] for q in nd}
    x=y;dom=nd
  for i in js:
    a=[t for t,_ in js[i]];assert len(a)>2 and all(v-u==r+1 for u,v in zip(a,a[1:]))   # Step 3
    b=[j for _,j in js[i]];assert all(b[k]==b[k+l] for k in range(len(b)-l))             # the l long domains in turn
  Ls={}
  for j in jx:
    a=jx[j]
    for (t,i),(t2,i2) in zip(a,a[1:]):
      L=t2-t;assert L%r==0 and (L//r)%2==1;assert Ls.setdefault(i,L)==L                  # Step 4, L depends on S only
    for k in range(len(a)-p): assert a[k][1]==a[k+p][1] and a[k+p][0]-a[k][0]==l*(r+1)   # Step 5
  assert sum(Ls.values())==l*(r+1)
  return r,l,p
cnt={}
for n in range(5,16):
  for v in range(1<<n):
    x=[v>>i&1 for i in range(n)];s,L=data(x) if v else ([],[])
    if 1 not in L or len(set(L))!=2: continue
    d=max(L);r=(d-1)//2;y=x
    if r&(r-1): continue
    for _ in range(r+1): y=U(y)
    if y!=[x[(i-d)%n] for i in range(n)]: continue
    k=follow(x,3*len(L)*(r+1)+5);cnt[(n,)+k]=cnt.get((n,)+k,0)+1
print('states of cycles with 111, n=5..15, (n,r,l,p): number of states followed',cnt)
random.seed(1);c2={}
for a,l,p in [(0,7,4),(0,9,6),(1,4,2),(1,6,3),(1,6,5),(1,4,4),(2,4,1),(2,4,3),(2,8,2),(2,12,3)]:
  r=2**a;d=2*r+1;n=p+l*d
  for _ in range(3000):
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
    if y==[x[(i-d)%n] for i in range(n)]: k=follow(x,3*(l+p)*(r+1)+5);c2[(n,)+k]=c2.get((n,)+k,0)+1
print('constructed states followed:',c2)
for n in (8,16,32,64,128):
  z=[1]+[0]*(n-1);mx=0;m2=0;N=0;orb=[[0]*n]
  while any(z): orb.append(z);z=U(z)
  for w in orb:
    for j in range(n):
      y=list(w);y[j]^=1;q=data(y)[1].count(1) if any(y) else 0;mx=max(mx,q);t=0
      while q and t<100*n: y=U(y);q=data(y)[1].count(1) if any(y) else 0;t+=1
      m2=max(m2,q);N+=1
  print(f'n={n}: flips of 0 and of the orbit of e_0: {N}, largest p after the flip {mx}, p at the end {m2}')
# Theorem 5.16, k_111<=1: the states x of the proof
ok=True
for n in range(3,300):
  if n%2==0 and n<6: continue
  x=[0]*n;x[0]=x[2]=1
  if n%2==0:x[3]=1
  s,L=data(x);y=list(x);y[1]=1;ok&= len(s)>0 and 1 not in L and sum(L)==n and any(y[i]&y[i-1]&y[i-2] for i in range(n))
print('states x of the proof of k_111<=1, n<300:',ok)
# remark after Theorem 5.14: triples allowed by (a),(b) at n=12, and by p 2^a <= l(2^a+1)
print('n=12:',[(a,l,p,p*2**a<=l*(2**a+1)) for a in range(4) for l in range(1,12) for p in range(1,13) if p+l*(2**(a+1)+1)==12 and ((a==0 and p%2==0) or (a and l%2**a==0 and (l//2**a-p)%2==0))])
