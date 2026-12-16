import os, math, random
random.seed(11)
SMALL=[2,3,5,7,11,13,17,19,23,29,31,37]
BASES=[2,325,9375,28178,450775,9780504,1795265022]
def is_prime(n):
    if n<2: return False
    for p in SMALL:
        if n%p==0: return n==p
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in BASES:
        if a%n==0: continue
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        y=random.randrange(n); c=random.randrange(1,n); m=128
        g=1; r=1; q=1
        while g==1:
            x=y
            for _ in range(r): y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n; q=q*(x-y)%n
                g=math.gcd(q,n); k+=m
            r*=2
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n; g=math.gcd(x-ys,n)
        if g!=n: return g
def factor(n,out):
    if n==1: return
    if is_prime(n): out.append(n); return
    d=rho(n); factor(d,out); factor(n//d,out)
def sigma(n):
    if n==1: return 1
    fs=[]
    for p in SMALL:
        while n%p==0: fs.append(p); n//=p
    if n>1: factor(n,fs)
    fs.sort(); total=1; i=0
    while i<len(fs):
        j=i
        while j<len(fs) and fs[j]==fs[i]: j+=1
        total*=(fs[i]**(j-i+1)-1)//(fs[i]-1); i=j
    return total
def main():
    inp=os.getenv('MAKEFUN_INPUT_DIR','/input')
    out=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
    for name in os.listdir(inp):
        data=open(os.path.join(inp,name)).read().split()
        if not data: continue
        nums=list(map(int,data)); t=nums[0]; vals=nums[1:1+t]
        ans=[str(sigma(v)) for v in vals]
        open(os.path.join(out,name[:-3]+'.out'),'w').write('\n'.join(ans))
main()
