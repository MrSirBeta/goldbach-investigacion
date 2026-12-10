"""Exact rational tests for the finite Ramanujan model. No GRH/asymptotic tests."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd, isqrt, lcm, prod
from random import Random

@lru_cache(None)
def divisors(n):
    return tuple(sorted({v for d in range(1,isqrt(n)+1) if n%d==0 for v in (d,n//d)}))

@lru_cache(None)
def mu(n):
    if n==1: return 1
    p=next(d for d in range(2,n+1) if n%d==0)
    return 0 if n%(p*p)==0 else -mu(n//p)

@lru_cache(None)
def phi(n):
    out=n
    for p in divisors(n):
        if p>1 and mu(p)==-1 and len(divisors(p))==2: out=out//p*(p-1)
    return out

@lru_cache(None)
def c(r,m):
    return sum(h*mu(r//h) for h in divisors(gcd(r,m)))


def model(N,u,t,R):
    return sum((F(mu(r)*c(r,u*t-N),phi(r)) for r in range(1,R+1) if mu(r) and gcd(r,N*u)==1),F(0))


def local(N,u,v,R):
    return sum((F(c(r,u-v),phi(r)**2) for r in range(1,R+1) if mu(r) and gcd(r,N*u*v)==1),F(0))


def isprime(n):
    return n>1 and divisors(n)==(1,n)


def main():
    rng=Random(20261209)
    counts={"Euler product vs divisor expansion":0,"Finite CRT means":0,"Finite CRT Gram entries":0,"Mixed AP coefficients":0,"Finite Gram quadratic forms":0}
    for _ in range(1500):
        N=2*rng.randint(2,100)
        units=[i for i in range(1,70) if gcd(i,N)==1]
        u,v=rng.choices(units,k=2)
        ps=[p for p in [2,3,5,7,11,13] if gcd(p,N*u*v)==1]
        Q=prod(ps)
        factor=prod(1+F(c(p,u-v),(p-1)**2) for p in ps)
        expansion=sum((F(c(r,u-v),phi(r)**2) for r in divisors(Q)),F(0))
        assert factor==expansion
        counts["Euler product vs divisor expansion"]+=1
    for N in [12,18,30,42,60,70,90,110,126,150]:
        units=[u for u in range(1,25) if gcd(u,N)==1][:6]
        for R in [3,5,7]:
            Q=lcm(N,*range(1,R+1))
            ts=[t for t in range(Q) if gcd(t,N)==1]
            vals={u:[model(N,u,t,R) for t in ts] for u in units}
            for u in units:
                assert sum(vals[u],F(0))==len(ts)
                counts["Finite CRT means"]+=1
            for u,v in combinations_with_replacement(units,2):
                val=sum((a*b for a,b in zip(vals[u],vals[v])),F(0))/len(ts)
                assert val==local(N,u,v,R)
                counts["Finite CRT Gram entries"]+=1
            for _ in range(4):
                coeff={u:rng.randint(-3,3) for u in units}
                energy=sum((sum((coeff[u]*(vals[u][i]-1) for u in units),F(0))**2 for i in range(len(ts))),F(0))/len(ts)
                gram=sum((coeff[u]*coeff[v]*(local(N,u,v,R)-1) for u in units for v in units),F(0))
                assert energy==gram and gram>=0
                counts["Finite Gram quadratic forms"]+=1
    for _ in range(5000):
        N=2*rng.randint(2,120)
        units=[u for u in range(1,65) if gcd(u,N)==1]
        u,v=rng.choices(units,k=2)
        r=prod(p for p in [2,3,5,7,11] if gcd(p,N*v)==1 and rng.randrange(2))
        lhs=F(0)
        for h in divisors(r):
            a=0 if h==1 else N*pow(v,-1,h)%h
            if gcd(N-u*a,u*h)==1:
                lhs+=h*mu(r//h)*F(u,phi(u*h))
        rhs=F(u,phi(u))*F(mu(r)*c(r,u-v),phi(r)) if gcd(r,u)==1 else F(0)
        assert lhs==rhs,(N,u,v,r,lhs,rhs)
        counts["Mixed AP coefficients"]+=1
    for name,count in counts.items(): print(f"{name}: {count}")
    print("Total exact checks:",sum(counts.values()))
    print("All assertions passed. No tests of GRH, asymptotic bounds, prime-pair deviations or Goldbach proof.")

if __name__=='__main__': main()
