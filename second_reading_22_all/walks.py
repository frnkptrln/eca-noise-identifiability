# poor cycles on larger rings, own direct search: depth-first over ring states whose windows of length 2d+3 are allowed
# (F^t has no v for t<=d), then the orbit decides. Independent of the claim that the components are circuits.
import sys
from itertools import product
W=['01','0011','0001011','0001101','00000011','00001001','00111111','00000101','00011011','0000001001','0000111111','00001001111','00001111001']
def F(u):  return ''.join('1' if (u[i]+u[i+1]+u[i+2]).count('1')==1 else '0' for i in range(len(u)-2))
def ok(u,v):
    while len(u)>=3:
        if v in u: return False
        u=F(u)
    return True
def ring(x): return F(x[-1]+x+x[0])
nk=lambda x:min(x[i:]+x[:i] for i in range(len(x)))
for v,d,nmax in (('101',4,30),('111',3,30),('000',1,40)):
    m=2*d+3
    A={u for u in map(''.join,product('01',repeat=m)) if ok(u,v)}
    suc={}
    for u in A: suc.setdefault(u[:-1],[]).append(u[-1])
    # node distances are not used; prune by backward reachability in k steps to the start node
    for n in range(max(12,m),nmax+1):
        found=set(); total=0
        for s in list(suc):
            # layered set of nodes that can return to s
            back=[{s}]
            pre=PRE=globals().get('P'+v)
            if PRE is None:
                PRE={}
                for a in suc:
                    for b in suc[a]: PRE.setdefault((a+b)[1:],[]).append(a)
                globals()['P'+v]=PRE
            for k in range(n): back.append({a for b in back[-1] for a in PRE.get(b,[]) if a>=s})
            if s not in back[n]: continue
            cur=[(s,s)]
            st=[(s,'')]
            while st:
                a,w=st.pop()
                if len(w)==n:
                    total+=1; x=nk(w)
                    if x in found: continue
                    y=w;ok2=True;seen=0
                    # periodic and no v on the orbit
                    S=set();z=w
                    while z not in S and ok2:
                        S.add(z); ok2=v not in z+z[:2]; z=ring(z)
                    if ok2 and z==w: found.add(x)
                    continue
                for b in suc.get(a,[]):
                    c=(a+b)[1:]
                    if c>=s and c in back[n-len(w)-1]: st.append((c,w+b))
        exp={nk(u*(n//len(u))) for u in W if n%len(u)==0}
        # expected: those whose cycle lacks v
        E={'0'*n} if v!='000' else set()
        for x in exp:
            S=set();z=x
            while z not in S: S.add(z);z=ring(z)
            if all(v not in y+y[:2] for y in S): E.add(x)
        print(v,'d',d,'n',n,'walks',total,'found',len(found),'agrees with Theorem 5:',found==E,flush=True)
