import re
S=[];X=[]
for l in open('/home/claude/wt/r73/proofs_45/out/n64/log.txt'):
    p=l.split()
    if p[1]!='1': continue
    if p[0]=='s': S.append(0);X.append(p[2])
    else: S.append(int(p[2]));X.append(p[3])
raw=open('/home/claude/nacht/v64/record3.txt').read(); L=raw.splitlines()
rec={}; odd=0; misfit=0
for l in L:
    m=re.fullmatch(r'ok (\d+) (\d+) (\d+) ([0-9a-f]{16})',l)
    if not m: odd+=1; continue
    q=int(m[1]); rec[q]=rec.get(q,0)+1
    if (S[q],S[q+1],X[q+1])!=(int(m[2]),int(m[3]),m[4]): misfit+=1
own=[l.split() for l in open('own_out.txt') if l[:5]=='same ']
print('record lines',len(L),'different stretches',len(rec),'not of the form ok',odd,'not fitting the log',misfit,'ends with newline',raw.endswith('\n'))
print('shortest recorded stretch',min(S[q+1]-S[q] for q in rec),'steps; stretch 0 recorded:',0 in rec)
print('own stretches',len(own),'of these already in the record',sum(int(o[1]) in rec for o in own))
o=sorted(range(len(S)-1),key=lambda i:S[i]-S[i+1]); print('recorded = the longest ones, up to 2 in work:',set(rec)<=set(o[:len(rec)+2]))
