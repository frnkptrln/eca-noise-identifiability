# Lemma 3.42 (witnesses for 000), Lemma 3.37 per cycle, Theorem 3.43 (i) step 6, reachability from block words
import itertools
def F(x):
    n=len(x); return tuple(94>>(4*x[i-1]+2*x[i]+x[(i+1)%n])&1 for i in range(n))
def occ(x): n=len(x); return {i for i in range(n) if (x[i-1],x[i],x[(i+1)%n])==(1,0,1)}
def fz(x): n=len(x); return {(i+d)%n for i in occ(x) for d in(-1,0,1)}
def orb(x):
    o=[x];y=F(x)
    while y!=x and len(o)<5000:o.append(y);y=F(y)
    return o if y==x else None
def S(s):return tuple(map(int,s))
def flip(x,j):x=list(x);x[j]^=1;return tuple(x)
def blocks(k):
    if k==0:return ['']
    return (['01'+w for w in blocks(k-2)] if k>=2 else [])+(['011'+w for w in blocks(k-3)] if k>=3 else [])
for n in [7]+list(range(10,24)):
    ws=blocks(n-7);assert ws
    for w in ws:
        z=S('0100001'+w);o=orb(z);assert o and len(o)==3 and set(range(n))-fz(z)=={2,3,4,5} and z[2:5]==(0,0,0)==z[3:6]
print('witness z: ok for n=7,10..23, every appended block word')
y=S('01111');assert orb(y) and occ(y)=={0} and F(flip(y,0))==(0,)*5
y=S('01111010');assert orb(y) and occ(y)=={5}
q=flip(y,5);seq=[]
for _ in range(5):seq.append(''.join(map(str,q)));q=F(q)
print('n=8 orbit',seq)
for n in range(3,16):
    per=set();cy=[]
    seen=set()
    for x in itertools.product((0,1),repeat=n):
        p=[]
        while x not in seen:seen.add(x);p.append(x);x=F(x)
        if x in p:c=p[p.index(x):];cy.append(c);per|=set(c)
    c=0
    for C in cy:
        f=fz(C[0])
        if f and len(f)<n:
            c+=1;assert any(flip(y,j) in per and fz(flip(y,j))>f for y in C for j in range(n))
    print(n,'cycles with a window:',c,'each has a freezing flip to a periodic state')
