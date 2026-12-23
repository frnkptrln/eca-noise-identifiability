import re,sys
from check import analyse
for n in (4,6,8,10,12):
    f,end,cyc,per=analyse(154,n); E=sum(1<<i for i in range(0,n,2));O=E<<1
    M=lambda x:x&E and x&O
    tot=st=0;ex=None
    for x in range(1<<n):
        if M(x):
            for j in range(n):
                y=x^(1<<j)
                if M(y):
                    tot+=1
                    if end[x]==end[y]:
                        st+=1; ex=ex or (''.join(str(x>>i&1) for i in range(n)),j)
    print("rule 154 n",n,"flips inside M",tot,"stay on their cycle",st,"example (cells 0..n-1), flipped cell",ex)
for n in (6,8,10,12):   # free cells of domain states, rule 26
    f,end,cyc,per=analyse(26,n);tot=st=0
    for x in range(1<<n):
        o=[i for i in range(n) if x>>i&1]
        s=[o[k] for k in range(len(o)) if len(o)>1 and (o[k]-o[k-1])%2]
        if not s:continue
        d=[(s[(k+1)%len(s)]-s[k]-1)%n+1 for k in range(len(s))]
        if min(d)<3:continue
        for a,l in zip(s,d):
            for c in range(2,l,2):
                y=x^(1<<((a+c)%n));tot+=1;st+=end[y]==end[x]
    print("rule 26 n",n,"pairs (domain state, free cell)",tot,"stay",st)
R="/home/claude/wt/r73/paper/"
src=open(R+"test_paper.py").read()
i=src.index("def test_sentences_changed_after_the_second_readings");body=src[i:]
import csv
ns={"re":re,"_read":lambda p:open(R+p).read(),"_csv":lambda p:list(csv.DictReader(open(R+"../"+p)))}
exec(body,ns);ns["test_sentences_changed_after_the_second_readings"]();print("test body passes")
