# Theorem 6, list of flips (lines 256-259), checked with own code
def F(x):
    n=len(x); return ''.join('1' if (x[i-1]+x[i]+x[(i+1)%n]).count('1')==1 else '0' for i in range(n))
def cyc(x):
    s=[x]; y=F(x)
    while y!=x: s.append(y); y=F(y); assert len(s)<100
    return s
def codes(x): n=len(x); return {x[i-1]+x[i]+x[(i+1)%n] for i in range(n)}
A={'000','001','010','011','100','101','110','111'}
L=[(['01'],'000 001 100 011 110 111',[('01010','01110','011 111 110'),('10101','10001','100 000 001')]),
 (['0011'],'000 010 101 111',[('0011','0010','010'),('1001','0001','000'),('1001','1101','101'),('0011','0111','111')]),
 (['0001011','0001101','00000101'],'111',[('101','111','111')]),
 (['00001001','0000001001','00001001111','00001111001'],'101',[('1001','1011','101')])]
for words,lack,fl in L:
  for w in words:
    for a,b,c in fl:
        assert sum(p!=q for p,q in zip(a,b))==1 and all(v in b for v in c.split())
    for k in range(1,6):
        n=k*len(w)
        if n<7: continue
        C=cyc(w*k); miss=A-set().union(*map(codes,C)); assert miss==set(lack.split()),(w,miss)
        got=set()
        for a,b,c in fl:
            hit=0
            for y in C:
                for i in range(n):
                    if all(y[(i+r)%n]==a[r] for r in range(len(a))):
                        z=list(y); 
                        for r in range(len(a)): z[(i+r)%n]=b[r]
                        assert sum(p!=q for p,q in zip(z,y))==1
                        assert set(c.split())<=codes(''.join(z)); hit+=1
            assert hit,(w,a)
            # the word must occur in the very word named
            assert a in w*4
            got|=set(c.split())
        assert got==miss
        print(w,n,'missing',sorted(miss),'ok')
# Prop 7(b): thirteen words
W='01 0011 0001011 0001101 00000011 00001001 00111111 00000101 00011011 0000001001 0000111111 00001001111 00001111001'.split()
print(len(W),{w:min((j-i) for i in range(40) for j in range(i+1,60) if (w*40)[i]=='1'==(w*40)[j]) for w in W})
# Lemma II consequence: eleven flips, n=88 and 44
for n in (22,33,44,88):
    s='00001001111'*(n//11); a=s
    for _ in range(10): a=F(a)
    rot={(u*(n//11))[r:]+(u*(n//11))[:r] for u in ('00001001111','00001111001') for r in range(11)}
    out=[]
    for j in range(11):
        z=s[:j]+('1' if s[j]=='0' else '0')+s[j+1:]
        for _ in range(10): z=F(z)
        d=[i for i in range(n) if z[i]!=a[i]]; out.append((len(d),z in rot,all(min((i-j)%n,(j-i)%n)<=10 for i in d)))
    print(n,out)
