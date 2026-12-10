#!/usr/bin/env python3
"""Pruebas finitas de reflexión, paridad de caracteres y perturbación L4.
Python 3 + numpy. No constituye verificación de la conjetura universal.
"""
import argparse
import math
import random
import numpy as np


def prime_weights(n):
    prime = bytearray(b'\1') * n
    prime[0:2] = b'\0\0'
    for p in range(2, math.isqrt(n - 1) + 1):
        if prime[p]:
            prime[p*p:n:p] = b'\0' * ((n - 1 - p*p)//p + 1)
    a = np.zeros(n, dtype=float)
    for p in range(2, n):
        if prime[p]:
            a[p] = math.log(p)
    return a


def reflect(a):
    return np.roll(a[::-1], 1)


def correlation(a):
    return float(np.dot(a, reflect(a)))


def projections(a):
    ar = reflect(a)
    return float(np.dot((a+ar)/2, (a+ar)/2)), float(np.dot((a-ar)/2, (a-ar)/2))


def perturb(a, rng):
    n = len(a)
    assert n % 2 == 0 and a[n//2] == 0
    c = a.copy()
    for m in range(1, n//2):
        j = n-m
        if a[m] > 0 and a[j] > 0:
            s = a[m] + a[j]
            c[m], c[j] = (s, 0.) if rng.random() < a[m]/s else (0., s)
    return c


def character_energies_power2(a):
    # (Z/2^k)^* = {+/- 5^j: j=0,...,2^(k-2)-1}, k>=3.
    n = len(a)
    assert n >= 8 and n & (n-1) == 0 and np.all(a[::2] == 0)
    size = n//4
    p = 1
    pos, neg = np.empty(size), np.empty(size)
    for j in range(size):
        pos[j], neg[j] = a[p], a[n-p]
        p = p*5 % n
    even = np.sum(np.abs(np.fft.fft(pos+neg))**2)/(n//2)
    odd = np.sum(np.abs(np.fft.fft(pos-neg))**2)/(n//2)
    return float(even), float(odd)


def check_prefixes(a, c, qmax):
    # Family: all prefixes of every residue class for q<=qmax.
    # Each prefix has exactly one entering element; a crossing pair contributes
    # variance a[m]*a[n-m], removed if its partner has already entered.
    n = len(a)
    M = qmax*(n-1)
    L, t = math.log(n), math.log(4*M)
    max_ratio, max_abs, violations = 0., 0., 0
    delta = c-a
    for q in range(1, qmax+1):
        for r in range(q):
            start = r or q
            d = V = 0.
            for m in range(start, n, q):
                j = n-m
                v = a[m]*a[j]
                V += -v if j < m and j % q == r else (v if j != m else 0.)
                d += delta[m]
                bound = math.sqrt(2*max(0., V)*t)+2*L*t/3
                max_abs = max(max_abs, abs(d))
                max_ratio = max(max_ratio, abs(d)/bound)
                violations += abs(d) > bound + 1e-8
    return M, max_abs, max_ratio, violations


def run(n, qmax, seed):
    a = prime_weights(n)
    if a[n//2] != 0:
        raise ValueError('N/2 es primo: el lema L4 supone centro nulo')
    c = perturb(a, random.Random(seed))
    g = correlation(a)
    gp, gm = projections(a)
    cp, cm = projections(c)
    assert np.allclose(a+reflect(a), c+reflect(c))
    assert np.all(c*reflect(c) == 0)
    assert np.all(c[a == 0] == 0)
    assert math.isclose(g, gp-gm, abs_tol=1e-7)
    assert math.isclose(g, cm-gm, abs_tol=1e-7)
    assert math.isclose(cp, gp, abs_tol=1e-7)
    print(f'N={n:,}; G(N)={g:.6f}; G_perturbado={correlation(c):.6f}')
    print(f'  energia simetrica={gp:.6f}; incremento antisimetrico={cm-gm:.6f}')
    if n & (n-1) == 0:
        au, cu = a.copy(), c.copy()
        au[::2] = 0.; cu[::2] = 0.
        even, odd = character_energies_power2(au)
        even_c, odd_c = character_energies_power2(cu)
        assert math.isclose(even-odd, correlation(au), abs_tol=1e-7)
        assert math.isclose(even_c-odd_c, 0., abs_tol=1e-7)
        print(f'  contraste caracteres pares-impares={even-odd:.6f}; perturbado={even_c-odd_c:.6f}')
    M, dev, ratio, violations = check_prefixes(a,c,qmax)
    print(f'  pruebas={M:,}; discrepancia maxima={dev:.6f}; max discrepancia/cota={ratio:.6f}; violaciones={violations}')
    return violations


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', nargs='+', type=int, default=[10000, 65536, 100000])
    parser.add_argument('--qmax', type=int, default=30)
    parser.add_argument('--seed', type=int, default=20261209)
    args = parser.parse_args()
    assert args.qmax >= 1
    for n in args.n:
        assert n >= 8 and n % 2 == 0
        assert run(n, args.qmax, args.seed) == 0
    print('OK: identidades y cotas de las realizaciones examinadas. No es una prueba universal.')
