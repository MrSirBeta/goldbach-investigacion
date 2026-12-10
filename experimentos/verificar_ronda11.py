#!/usr/bin/env python3
"""Verify finite identities in chapters 24–25; no asymptotic or zero tests."""
from math import log, gcd, isclose
from fractions import Fraction
from random import Random
from functools import lru_cache
from collections import Counter

M = 60000
spf = [0]*(M+1)
mu = [0]*(M+1)
phi = [0]*(M+1)
mu[1] = phi[1] = 1
primes = []
for n in range(2,M+1):
    if not spf[n]:
        spf[n]=n; primes.append(n); mu[n]=-1; phi[n]=n-1
    for p in primes:
        if p*n>M: break
        spf[p*n]=p
        if n%p==0:
            mu[p*n]=0; phi[p*n]=phi[n]*p; break
        mu[p*n]=-mu[n]; phi[p*n]=phi[n]*(p-1)

@lru_cache(None)
def divisors(n):
    ds=[1]
    while n>1:
        p=spf[n]; base=ds[:]; q=1
        while n%p==0:
            n//=p; q*=p; ds.extend(q*d for d in base)
    return tuple(sorted(ds))

lam=[0.0]*(M+1); ap=[0.0]*(M+1)
for p in primes:
    ap[p]=log(p); q=p
    while q<=M:
        lam[q]=log(p); q*=p

@lru_cache(None)
def beta(k,v): return sum(lam[b] for b in divisors(k) if b>v)

def close(x,y): return isclose(x,y,abs_tol=2e-8,rel_tol=2e-11)

def parts(n,u,v):
    ds=divisors(n)
    p=sum(mu[a]*log(n/a) for a in ds if a<=u)
    j=sum(mu[a]*lam[b] for a in ds if a<=u for b in divisors(n//a) if b<=v)
    b=sum(mu[d]*beta(n//d,v) for d in ds if d>u)
    return p,j,b

rng=Random(20261209)
counts=Counter()
for u,v in [(7,11),(19,23),(1,1),(80,17),(11,80)]:
    for n in range(1,5001):
        p,j,b=parts(n,u,v)
        assert close(lam[n], (lam[n] if n<=v else 0)+p-j+b), (n,u,v)
        counts['Vaughan identities']+=1

# Rational identity (24.5), including prime powers and p>U.
def A(n,u):
    return sum((Fraction(mu[a],phi[a]) for a in range(1,u+1) if gcd(a,n)==1),Fraction(0))
for i in range(1000):
    n=2*rng.randint(2,1500); u=rng.randint(2,65)
    p=rng.choice([p for p in primes[:20] if gcd(p,n)==1]); j=1
    if u*p*p<=M and rng.random()<.5: j=2
    b=p**j
    lhs=sum((Fraction(mu[a],phi[a*b]) for a in range(1,u+1) if gcd(a,n)==1),Fraction(0))
    rhs=(A(n,u)+A(n*p,u//p)/ (p*(p-1)))/phi[b]
    assert lhs==rhs,(n,u,p,j)
    counts['rational totient corrections']+=1

# Restricted Mertens convolution (L48).
prefix=[0]*(M+1)
for i in range(1,M+1): prefix[i]=prefix[i-1]+mu[i]
for i in range(200):
    n=2*rng.randint(2,1500); x=rng.randint(1,800)
    lhs=sum(mu[d] for d in range(1,x+1) if gcd(d,n)==1)
    rhs=sum(prefix[x//r] for r in range(1,x+1) if all(n%p==0 for p in divisors(r) if spf[p]==p and p>1))
    assert lhs==rhs,(n,x)
    counts['restricted Mertens identities']+=1

# Conditional local ratios (25.4).
for i in range(2500):
    n=2*rng.randint(2,500); k=rng.randrange(3,200,2); l=rng.randrange(3,200,2)
    if gcd(k*l,n)>1 or k==l: continue
    p=rng.choice(primes[:18]); rs=[d for d in range(p) if n%p or d!=0]
    c1=sum((n-k*d)%p!=0 for d in rs); c2=sum((n-l*d)%p!=0 for d in rs)
    c12=sum((n-k*d)%p!=0 and (n-l*d)%p!=0 for d in rs)
    lhs=Fraction(c12*len(rs),c1*c2)
    if n*k*l%p==0: rhs=Fraction(1)
    elif (k-l)%p==0: rhs=Fraction(p,p-1)
    else: rhs=1-Fraction(1,(p-1)**2)
    assert lhs==rhs,(n,k,l,p)
    counts['local pair factors']+=1

# Unbalanced branch: regroup all divisors of n=pk.
for i in range(2000):
    y=rng.randint(15,60); p=rng.choice([p for p in primes if y<p<=250]); k=rng.randint(1,y); n=p*k
    ty=sum(mu[d]*log(n/d) for d in divisors(n) if d>y)
    rhs=0 if k==1 else -lam[k]
    assert close(ty,rhs),(p,k,y,ty,rhs)
    counts['large-prime branch identities']+=1

# Weighted identities for real primes. Triangular test weight, not w_N.
def weight(n,N): return max(0.,1.-4.*abs(n/N-.5))
for N in [2000,2002,3000,4096,5000,7770,10000,12000,20000,30000,42000,60000]:
    u=v=15; y=25; L=12
    rp=P=J=B=centered=background=branch=branch_direct=0.
    for n in range(N//4,3*N//4+1):
        w=weight(n,N); f=ap[N-n]*w
        if not f: continue
        p,j,b=parts(n,u,v)
        rp+=lam[n]*f; P+=p*f; J+=j*f; B+=b*f
        for d in divisors(n):
            k=n//d
            if d>u and k>v:
                assert gcd(d*k,N)==1, (N,n,d,k)
        # n=large prime * small cofactor; unique p since p>Y>L.
        for k in divisors(n):
            if k<=L and n//k>y and ap[n//k]>0:
                branch+=f*(0 if k==1 else -lam[k])
                branch_direct+=f*sum(mu[d]*log(n/d) for d in divisors(n) if d>y)
    for k in range(v+1, N//u+1):
        if gcd(k,N)!=1: continue
        bk=beta(k,v)
        if not bk: continue
        bn=(k/phi[k])*(N/phi[N])
        for d in range(u+1,(N-1)//k+1):
            if gcd(d,N)!=1: continue
            w=weight(d*k,N)
            if not w: continue
            z=mu[d]*bk*w
            centered+=z*(ap[N-d*k]-bn); background+=z*bn
    assert close(rp,P-J+B),(N,rp,P-J+B)
    assert close(B,centered+background),(N,B,centered+background)
    assert close(branch,branch_direct),(N,branch,branch_direct)
    counts['weighted cases (3 identities each)']+=1

# Gram diagonal + signed cross term, finite numerical identity with real primes.
for N in [2000,3000,5000,7770,10000,12000]:
    D=int((N/4)**.5); I=list(range(D,2*D)); J=[k for k in range(D,2*D) if gcd(k,N)==1]
    V=7
    mat=[[beta(k,V)*weight(d*k,N)*(ap[N-d*k]-(k/phi[k])*(N/phi[N])) if gcd(d,N)==1 and d*k<N else 0. for d in I] for k in J]
    # Weight is zero outside support. N-d*k is nonnegative by condition.
    diag=sum(x*x for row in mat for x in row)
    off=sum(2*sum(a*b for a,b in zip(mat[i],mat[j])) for i in range(len(mat)) for j in range(i))
    total=sum(sum(col)**2 for col in zip(*mat))
    assert close(diag+off,total),(N,diag,off,total)
    counts['Gram identities']+=1

for key,value in counts.items(): print(f'{key}: {value}')
print('All implemented assertions passed.')
print('Triangular test weight only; no Riemann zeros, asymptotic estimates, or universal positivity tested.')
