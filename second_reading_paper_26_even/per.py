# y=e_a+e_{a+2^{e+1}} is periodic under rule 90: L^T y=y with T=2^(e+1)(2^s-1), 2^s=+-1 mod q, so 2^(e+1+s)=+-2^(e+1) mod n; L^(2^j)=sigma^(2^j)+sigma^(-2^j)
c=0
for n in range(6,3001,2):
    if n&(n-1)==0: continue
    t=n&-n; q=n//t; M=(1<<n)-1
    rot=lambda x,k:((x<<(k%n))|(x>>(n-k%n)))&M if k%n else x
    s=1
    while pow(2,s,q) not in (1,q-1): s+=1
    T=t*(2**s-1); y=1|1<<t; z=y; j=0
    while T>>j:
        if T>>j&1: k=pow(2,j,n); z=rot(z,k)^rot(z,-k)
        j+=1
    assert z==y,n
    c+=1
print("periodic for all",c,"even n<=3000 that are not powers of two")
