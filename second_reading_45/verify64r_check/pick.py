S=[];X=[];ns=nl=0
for l in open('/home/claude/wt/r73/proofs_45/out/n64/log.txt'):
    p=l.split()
    if p[1]!='1': continue
    if p[0]=='s': S.append(0);X.append(p[2]);ns+=1
    elif p[0]=='m': S.append(int(p[2]));X.append(p[3])
    elif p[0]=='l': S.append(int(p[2]));X.append(p[3]);nl+=1
import sys
print(ns,nl,len(S)-1,file=sys.stderr)
d=sorted((S[i+1]-S[i],i) for i in range(len(S)-1)); t=0
for a,i in d:
    if t+a>1.97e9: break
    t+=a; print(i,S[i],S[i+1],X[i],X[i+1])
