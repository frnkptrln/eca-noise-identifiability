"""The paths of Lemma 4 and the edges of Section 7, flip by flip, on whole rings; the seeds of Section 8 up to n = 60."""
import re
src=open('/home/claude/nacht/opus/73/lemmas.py').read();exec(src[:src.index('cnt=0')])
def go(x,w,first,pos):
    """advance on the cycle until the word w stands on the cells first.., flip its pos-th cell, go to the cycle"""
    n=len(x);w=tuple(map(int,w));c=[y for y in cyc(x) if tuple(y[(first+k)%n] for k in range(len(w)))==w]
    assert c,(n,w,first);y=min(cyc(flip(c[0],first+pos-1)));return y
def codes(x): return {(x[i-1],x[i],x[(i+1)%len(x)]) for y in cyc(x) for i,x in ((i,y) for i in range(len(y)))}
MV={m[0]:m for m in M[:2]}
def T(n,off):
    q=n//3;L={0:[1]*q,1:[2]+[1]*(q-1),2:[3]+[1]*(q-1)}[n%3];return ring(L,(0,)*len(L),off)[0]
for n in range(10,61):
    q=n//3
    if n%3:
        # one full tour of the wide window, q-1... : n shifts by 3 reach every place
        x=T(n,0);seen=set();p=0;a={1:'0011',2:'00011'}[n%3]
        for _ in range(n):
            seen.add(min(cyc(x)))
            if n%3==1: x=go(x,'00110',p,4);x=go(x,'01110',p,4)
            else: x=go(x,'000110',p,3);x=go(x,'011110',p,4)
            p=(p+3)%n
            assert min(cyc(x))==min(cyc(T(n,p)))
        assert len(seen)==n
        have=set()
        x=T(n,0);have|=codes(x);have|=codes(go(x,'00110',0,4) if n%3==1 else go(x,'000110',0,3))
        assert len(have)==8,(n,have)
    else:
        for r in range(3):
            x=T(n,r)
            x=go(x,'0110110',r,4);x=go(x,'0001000',r,5)
            assert codes(x)>={(0,0,0),(0,1,0),(0,0,1),(1,0,0),(0,1,1),(1,1,0),(1,0,1)}
            e=go(x,'00110',r+5,4);assert (1,1,1) in codes(e)
            p=r+5
            for _ in range(q-3): x=go(x,'00110',p,4);x=go(x,'01110',p,4);p+=3
            assert (p-r)%n==n-4
            x=go(x,'0011000',p,3);x=go(x,'0100010',p,5) if False else go(x,'0100010',p,3)
            assert min(cyc(x))==min(cyc(T(n,(r+2)%3))),(n,r)
print('Lemma 4(b) and Section 7: paths flip by flip, n = 10..60')
