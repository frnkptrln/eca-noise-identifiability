import csv
rows=[[c.strip() for c in l.strip().strip('|').split('|')] for l in open('/home/claude/wt/r73/proofs_open_c/out/summary_g1.md') if l.startswith('| ') and l[2].isdigit()]
bad=[];cnt={}
for r in rows:
    R,n,m,cl,K,miss,z,ks=int(r[0]),int(r[1]),int(r[2]),int(r[3]),r[4],r[5],r[6],r[7]
    pw=n&(n-1)==0;z0=ks=='0';ok=True
    if R==22: ok=(not z0)==(n in(3,4,5,6,7,8,14,15,16,30)) and cl==1 and ((K=='1' and z=='yes')==(not z0))
    elif R==37: ok=cl==1 and (miss=='none' if n%6 in(0,5) else miss=='010,101')
    elif R==45: ok=cl==1 and (z0 or n==8)
    elif R==73: ok=cl==1 and (z0 or n==9)
    elif R==94: ok=(cl==3 if n%3==0 else cl==1 and miss=='none') and (n%3==0 or (z=='yes')==(pw and n%6==2))
    elif R==122:
        ok=cl==1 and (n%2==0 or '010' in miss) 
        if n%2==0: ok&=(z0==(n in(8,12,16,20,22,24,26,28))) and (('010' in miss)==(n in(10,18)))
    else: continue
    cnt.setdefault(R,[]).append(n)
    if not ok:bad.append((R,n))
print({R:(min(v),max(v),len(v)) for R,v in cnt.items()},'BAD',bad)
m={}
for r in csv.DictReader(open('/home/claude/wt/r73/data/ring_size/mechanisms.csv')): m[int(float(r['rule'])),int(r['n'])]=int(float(r['kstar'])) if r['kstar'] not in('','None') else None
for R in (35,60,90,73): print(R,'kstar>=1 at',[n for n in range(8,23) if m.get((R,n))],'missing',[n for n in range(8,23) if (R,n) not in m],{m[R,n] for n in range(8,23) if m.get((R,n))})
