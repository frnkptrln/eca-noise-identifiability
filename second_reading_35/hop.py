# Lemma 11 with its intermediate claims: pair sequences under (2.1), exact index shift (no "up to rotation").
# A(r;v), B(r;v) at every even/odd step; end tau^(2t+1) v^(j).  Exhaustive for rings n<=14, sampled (seed 1) for kappa<=40.
import itertools, random
def step(P):
    k=len(P); return [(max(P[i][1]-1,1), P[(i+1)%k][0]+(P[(i+1)%k][1]>=2)) for i in range(k)]
def tau(v,s): k=len(v); return [v[(m+s)%k] for m in range(k)]
def check(u,i):
    k=len(u); v=list(u); v[i]=1; r=(i+1)%k
    j=next((i+d)%k for d in range(1,k) if u[(i+d)%k]==1); t=(j-i-1)%k
    P=[(2 if m==r else 1,v[m]) for m in range(k)]
    for h in range(t):
        P=step(P); w=tau(v,2*h+1); q=(r-h-1)%k
        assert w[q]==2 and P==[(1,3 if m==q else w[m]) for m in range(k)]
        P=step(P); w=tau(v,2*h+2)
        assert P==[(2 if m==q else 1,w[m]) for m in range(k)] and w[q]==v[(r+h+1)%k]
    P=step(P); z=list(v); z[j]=2; e=list(u); e[i]=1; e[j]=2
    assert z==e and P==[(1,a) for a in tau(z,2*t+1)]
    return t
c=0; T=0
for k in range(2,8):
    for u in itertools.product((1,2),repeat=k):
        if k+sum(u)<=14 and 1 in u:
            for i in range(k):
                if u[i]==2: T=max(T,check(u,i)); c+=1
print("exhaustive n<=14: cases",c,"max t",T,"all as in the proof")
random.seed(1); c=T=0
for _ in range(3000):
    k=random.randrange(2,41); p=random.random(); u=[1 if random.random()<p else 2 for _ in range(k)]
    if 1 in u and 2 in u:
        i=random.choice([m for m in range(k) if u[m]==2]); T=max(T,check(u,i)); c+=1
print("sampled kappa<=40: cases",c,"max t",T,"all as in the proof")
