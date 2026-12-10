#!/usr/bin/env python3
"""Finite algebra checks for chapters 22-23, not tests of RH/GRH or O8."""
from math import log, gcd, isclose, prod, isqrt
from fractions import Fraction
from functools import lru_cache
from random import Random

LIMIT = 240_000
spf = [0] * (LIMIT + 1)
mu = [0] * (LIMIT + 1)
phi = [0] * (LIMIT + 1)
mu[1] = phi[1] = 1
primes = []
for n in range(2, LIMIT + 1):
    if spf[n] == 0:
        spf[n] = n
        primes.append(n)
        mu[n] = -1
        phi[n] = n - 1
    for p in primes:
        if n * p > LIMIT:
            break
        spf[n * p] = p
        if n % p == 0:
            mu[n * p] = 0
            phi[n * p] = phi[n] * p
            break
        mu[n * p] = -mu[n]
        phi[n * p] = phi[n] * (p - 1)

@lru_cache(None)
def divisors(n):
    ans = [1]
    while n > 1:
        p = spf[n]
        base = ans.copy()
        factor = 1
        while n % p == 0:
            n //= p
            factor *= p
            ans.extend(d * factor for d in base)
    return tuple(sorted(ans))

def mangoldt(n):
    if n < 2:
        return 0.0
    p = spf[n]
    while n % p == 0:
        n //= p
    return log(p) if n == 1 else 0.0

def prime_weight(n):
    return log(n) if n >= 2 and spf[n] == n else 0.0

def weight(t):
    # Limiting weight d(t), NOT the exact N-dependent window w_N.
    if not 1/3 < t < 2/3:
        return 0.0
    a, b = sorted((t, 1-t))
    return (1 - 36*(t-0.5)**2)**2 * (a/8 - a*a/(24*b))

# 1. Exact coefficient check of F_N = H_N / zeta(1+s).
def h(n, N):
    ans = Fraction(1)
    while n > 1:
        p = spf[n]
        power = 1
        while n % p == 0:
            n //= p
            power *= p
        ans *= Fraction(1, power) if N % p == 0 else Fraction(-1, power*(p-1))
    return ans

num_euler = 0
for N in (4, 6, 30, 42, 210, 2310, 22222, 30030, 99998, 200006):
    for n in range(1, 301):
        direct = Fraction(mu[n], phi[n]) if gcd(N, n) == 1 else Fraction(0)
        convolution = sum((h(r, N) * Fraction(mu[n//r], n//r) for r in divisors(n)), Fraction(0))
        assert direct == convolution, (N, n)
        num_euler += 1

# 2. Exact divisor identity, checked in floating point.
for n in range(2, 12001):
    test = sum(mu[d]*log(n//d) for d in divisors(n))
    assert isclose(test, mangoldt(n), abs_tol=2e-11), n

# 3. Check the three distinct summation orders, the centered tail, and
#    the exact modular identity of chapter 17 for the limiting weight.
rng = Random(20261209)
Ns = sorted(set([100, 210, 420, 2310, 30030, 99998, 180180, 220000] + [2*rng.randrange(2500, 110001) for _ in range(16)]))
C_tw = prod(1 - 1/(p-1)**2 for p in primes if p > 2)
D = 0.00720795926951407
print('Euler coefficient checks (exact rational):', num_euler)
print('Mangoldt divisor identities (float):', 11999)
print('N       Y       R_star       P_Y          T_Y       Z_Y      P_Y/main*')
checks = 0
min_ratio = float('inf')
max_ratio = float('-inf')
for N in Ns:
    weights = [weight(m/N) for m in range(N)]
    mlist = [p for p in primes if N/3 < p < 2*N/3]
    direct = sum(log(m)*mangoldt(N-m)*weights[m] for m in mlist)
    prime_only = sum(log(m)*prime_weight(N-m)*weights[m] for m in mlist)
    rc = sum(mangoldt(m)*mangoldt(N-m)*weights[m] for m in range(2,N-1))
    A = sum(weights[m] for m in range(3,N-1,2))
    B = sum(mangoldt(m)*weights[m] for m in range(3,N-1,2))
    cov = sum((mangoldt(m)-(2 if m%2 else 0))*(mangoldt(N-m)-(2 if m%2 else 0))*weights[m] for m in range(2,N-1))
    assert isclose(rc, cov + 4*B - 4*A, rel_tol=2e-10, abs_tol=1e-9)
    assert prime_only <= direct + 1e-8 and direct <= rc + 1e-8
    ss = 2*C_tw*prod((p-1)/(p-2) for p in primes if p>2 and N%p==0)
    for Y in sorted(set([max(2,int(N**(1/3))), max(2,isqrt(N)//2)])):
        assert Y < N/4
        small = tail = 0.0
        for m in mlist:
            n = N-m
            for d in divisors(n):
                val = mu[d]*log(n//d)*log(m)*weights[m]
                if d <= Y:
                    if gcd(d,N)>1:
                        assert abs(val)<1e-12
                    small += val
                else:
                    tail += val
        small_ap = 0.0
        for d in range(1,Y+1):
            if mu[d] == 0 or gcd(d,N)!=1:
                continue
            for m in range(N%d or d,N,d):
                if weights[m] and spf[m]==m and m>=2:
                    small_ap += mu[d]*log((N-m)//d)*log(m)*weights[m]
        assert isclose(small,small_ap,rel_tol=2e-10,abs_tol=1e-8)
        tail_k = centered = baseline = 0.0
        for k in range(2,N//Y+1):
            coprime = gcd(k,N)==1
            density = k/phi[k]
            # Restrict exactly to the support of the limiting weight.
            for d in range(max(Y+1,N//(3*k)),min((N-1)//k,2*N//(3*k)+1)+1):
                m = N-k*d
                if not weights[m] or mu[d]==0:
                    continue
                factor = log(k)*mu[d]*weights[m]
                pw = prime_weight(m)
                if not coprime:
                    assert pw==0.0, (N,k,d)
                    continue
                tail_k += factor*pw
                centered += factor*(pw-density)
                baseline += factor*density
        assert isclose(tail,tail_k,rel_tol=2e-10,abs_tol=1e-8)
        assert isclose(tail,centered+baseline,rel_tol=2e-10,abs_tol=1e-8)
        assert isclose(direct,small+tail,rel_tol=2e-10,abs_tol=1e-8)
        ratio = small/(D*N*ss)
        min_ratio=min(min_ratio,ratio); max_ratio=max(max_ratio,ratio)
        print(f'{N:7d} {Y:6d} {direct:12.5f} {small:12.5f} {tail:12.5f} {centered:12.5f} {ratio:10.5f}')
        checks += 1
print('Distinct even targets:', len(Ns))
print('Pairs (N,Y) with all decomposition checks passed:', checks)
print('Ratio P_Y / (D*N*S(N)), min/max:', min_ratio,max_ratio)
print('* S(N) approximated by product over primes <=', LIMIT, '; D is the limiting weight integral.')
print('Ratios are diagnostics, not checks of asymptotic constants or signs of O8.')
print('No zeta zeros computed. No universal Goldbach claim. All finite assertions passed.')
