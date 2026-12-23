def U(x):
  n=len(x); return [x[j]^(x[j-2]&(1^(x[j-1]&(1^x[j])))) for j in range(n)]
def src(x):
  o=[i for i,v in enumerate(x) if v]; n=len(x); return [q for i,q in enumerate(o) if ((q-o[i-1])%n or n)%2]
def data(x):
  n=len(x);s=src(x);L=[(s[(i+1)%len(s)]-s[i])%n or n for i in range(len(s))]; return s,L
def odd(N,k): return N>=k and (N&k)==k
