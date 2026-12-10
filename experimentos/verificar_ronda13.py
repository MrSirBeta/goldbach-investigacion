"""Comprobaciones exactas de identidades auxiliares, sin evaluar ceros ni GRH."""
from fractions import Fraction as Q
from math import gcd, lcm
from random import Random

rng = Random(1313)

def mob(n):
    sign = 1
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign

def phi(n):
    return sum(gcd(a,n)==1 for a in range(n))

def ram(r,n):
    return sum(h*mob(r//h) for h in range(1,r+1) if r%h==0 and n%h==0)

period_tests = parseval_tests = 0
for _ in range(150):
    N = 2*rng.randrange(12,150)
    R = rng.randrange(2,10)
    us = [u for u in range(2,rng.randrange(12,50)) if gcd(u,N)==1]
    # Rational weights include the arithmetic sign and b_N(u).
    a = {u: Q(mob(u)*u*N*rng.randrange(0,8),phi(u*N)*7) for u in us}
    rs = [r for r in range(1,R+1) if gcd(r,N)==1 and mob(r)]
    period = lcm(*rs)
    den = lcm(*(x.denominator for x in a.values()),*(phi(r) for r in rs))
    # Use an integer denominator for every mode and coefficient simultaneously.
    den_a = lcm(*(x.denominator for x in a.values()))
    den_r = lcm(*(phi(r) for r in rs))
    vals = []
    for t in range(period):
        vals.append(sum(int(a[u]*den_a)*sum(mob(r)*ram(r,u*t-N)*(den_r//phi(r)) for r in rs if gcd(u,r)==1) for u in us))
    direct = Q(sum(v*v for v in vals),period*(den_a*den_r)**2)
    gram = Q(0)
    for r in rs:
        ar = [sum((a[u] for u in us if u%r==j and gcd(u,r)==1),Q(0)) for j in range(r)]
        mode = sum((ar[j]*ar[k]*ram(r,j-k) for j in range(r) for k in range(r)),Q(0))
        expanded = sum((a[u]*a[v]*ram(r,u-v) for u in us for v in us if gcd(u*v,r)==1),Q(0))
        assert mode == expanded
        assert 0 <= mode <= r*sum(x*x for x in ar)
        parseval_tests += 1
        gram += mode / phi(r)**2
    assert direct == gram
    period_tests += 1

window_tests = disjoint_tests = 0
for _ in range(1000):
    N = 2*rng.randrange(40,500)
    u = rng.randrange(2,N//8)
    t = rng.randrange(1,N//u)
    m = N-u*t
    # Check every integer within a slightly larger interval; window radius u/2.
    vals = [n for n in range(m-u,m+u+1) if 2*abs(n-m)<u and (n-N)%u==0]
    assert vals == [m]
    window_tests += 1
    # Consecutive centers differ by exactly u; the two strict windows cannot overlap.
    m2 = m-u
    assert all(not (2*abs(n-m)<u and 2*abs(n-m2)<u) for n in range(m2-u,m+u+1))
    disjoint_tests += 1

power_tests = 0
for N in range(50,400,2):
    primes = [p for p in range(2,N) if all(p%j for j in range(2,int(p**.5)+1))]
    powers = set()
    for p in primes:
        a = p*p
        while a < N:
            powers.add(a)
            a *= p
    for a in powers:
        m = N-a
        pairs = [(u,t) for u in range(2,m) if m%u==0 for t in [m//u] if t>1]
        tau = sum(m%d==0 for d in range(1,m+1))
        assert len(pairs) <= tau
        power_tests += 1

print('Ronda 13: comprobaciones exactas (aritmetica racional o entera)')
print('Gram firmado frente al promedio periodico:',period_tests)
print('Agrupacion y desigualdad de Parseval por modo:',parseval_tests)
print('Seleccion de un entero por ventana:',window_tests)
print('Ventanas consecutivas disjuntas:',disjoint_tests)
print('Pares de factores asociados a potencias primas:',power_tests)
print('Todas las aserciones implementadas pasaron.')
print('No se comprobaron GRH, cotas asintoticas, ceros reales ni O11/O12.')
