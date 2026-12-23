exec(open('check.py').read().split('bad=[]')[0].split("def load")[0])
import re
def word(w): return sum(int(c)<<i for i,c in enumerate(w))
def rot(n,x,k): k%=n;return ((x<<k)|(x>>(n-k)))&((1<<n)-1)
def h101(n,x): return any((x>>i&1) and not(x>>((i+1)%n)&1) and (x>>((i+2)%n)&1) for i in range(n))
for n in range(8,18):
    N=1<<n;f=[step(94,n,x) for x in range(N)]
    P=set(range(N))
    while True:
        Q={f[x] for x in P}
        if Q==P:break
        P=Q
    def end101(x):
        s=set()
        while x not in s:s.add(x);x=f[x]
        # x is on the cycle
        y=x
        while True:
            if h101(n,y):return True
            y=f[y]
            if y==x:return False
    Z=set()
    if n%6==2:
        z=word('11111100'+'111100'*((n-8)//6));Z={rot(n,w,i) for w in(z,f[z]) for i in range(n)}
    p=[(y,j) for y in P if y for j in range(n) if not end101(y^(1<<j))]
    print(n,n%6,'pairs',len(p),'4n =',4*n,'all flipped states in rotations of Z, FZ:',all(y^(1<<j) in Z for y,j in p),'flips of 0 ending without 101:',sum(not end101(1<<j) for j in range(n)))
