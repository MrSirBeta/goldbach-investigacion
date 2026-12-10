"""Checks of finite identities and constants, not a proof of GRH or Goldbach."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm, log
import random


def diff_count(a):
    return Counter(x-y for x in a for y in a)


def pair_count(a, n):
    a = set(a)
    return sum(n-x in a for x in a)


def sliding_energy(a, h):
    d = Counter(x-j for x in a for j in range(h))
    return sum(v*v for v in d.values())


def w(t):
    return max(F(0), 1-36*(t-F(1, 2))**2)**2


def weight(t):
    if not F(1, 3) <= t <= F(2, 3):
        return F(0)
    s, l = sorted((t, 1-t))
    return w(t)*(s/8-s*s/(24*l))


def sieve(n):
    prime = bytearray(b'\x01')*(n+1)
    prime[:2] = b'\0\0'
    for p in range(2, int(n**0.5)+1):
        if prime[p]:
            prime[p*p:n+1:p] = b'\0'*((n-p*p)//p+1)
    return prime


rng = random.Random(8041)
checks = Counter()
U = [0, 1, 4, 10, 11, 12, 13, 14, 16]
V = [0, 1, 2, 3, 4, 6, 12, 13, 16]
assert diff_count(U) == diff_count(V)
assert pair_count(U, 19) == 0 and pair_count(V, 19) == 4
checks['homometric base'] += 1
for Q in range(1, 7):
    h = lcm(*range(1, Q+1))
    b = 3*h
    n = 116*h
    u = [2*(b*x+j)+1 for x in U for j in range(h)]
    v = [2*(b*x+j)+1 for x in V for j in range(h)]
    assert len(set(u)) == len(set(v)) == 9*h
    assert min(u) == min(v) == 1 and max(u) == max(v) == 98*h-1 < n
    assert diff_count(u) == diff_count(v)
    assert pair_count(u, n) == 0 and pair_count(v, n) == 4*h
    checks['homometric expanded'] += 1
    for q in range(1, Q+1):
        assert Counter(x%q for x in u) == Counter(x%q for x in v)
        checks['modular marginals'] += 1
    for H in [1, 2, 3, 4, 9, h, 2*h+1]:
        assert sliding_energy(u, H) == sliding_energy(v, H)
        checks['sliding interval energy'] += 1

# Rational constants in the transfer of the restricted interval.
d_star = F(256, 18750)
assert d_star == F(16,25)**2 * F(2,5)/12
margin = d_star*F(24,400)
assert margin == F(512,625000) and margin > F(1,2000) > F(31,90720)
assert F(13,10)/8-F(2,100)>F(1,8)
checks['constant inequalities'] += 3
for j in range(1001):
    t = F(2,5)+(F(7,12)-F(2,5))*F(j,1000)
    assert weight(t) >= d_star and weight(t) == weight(1-t)
    checks['rational weights'] += 1

# Identity (17.2) is algebraic for any symmetric nonnegative weights.
for n in range(4, 300, 2):
    a = [rng.randrange(0, 30) for _ in range(n+1)]
    d = [weight(F(m,n)) for m in range(n+1)]
    b = [2*(m%2) for m in range(n+1)]
    r = sum(d[m]*a[m]*a[n-m] for m in range(2,n-1))
    c = sum(d[m]*(a[m]-b[m])*(a[n-m]-b[n-m]) for m in range(2,n-1))
    B = sum(d[m]*a[m] for m in range(2,n-1) if m%2)
    A = sum(d[m] for m in range(2,n-1) if m%2)
    assert r == c+4*B-4*A
    checks['exact covariance identity'] += 1

# Finite checks with actual primes and limiting d, not the exact window d_N.
# These are checks of the restricted-interval transfer, not asymptotic hypotheses.
prime = sieve(11000)
samples = 0
weak = 0
for X in (240, 480, 960, 1920, 3840, 7680, 10000):
    lo = (5*X+11)//12
    hi = (7*X)//12
    for n in range(X, (25*X)//24+1, 2):
        R = 0.0
        weighted = 0.0
        for p in range(lo,hi+1):
            r = n-p
            if lo <= r <= hi and prime[p] and prime[r]:
                v = log(p)*log(r)
                R += v
                weighted += v*float(weight(F(p,n)))
        assert weighted+1e-9 >= float(d_star)*R
        checks['prime interval transfer'] += 1
        samples += 1
        weak += R < X/8

for name, n in checks.items():
    print(f'{name}: {n}')
print('Total independent assertion groups:', sum(checks.values()))
print('Restricted prime samples with R_I < X/8:', weak, 'of', samples)
print('All implemented checks passed. No real zeta zeros were computed.')
print('Finite checks do not prove O7 or GRH.')
