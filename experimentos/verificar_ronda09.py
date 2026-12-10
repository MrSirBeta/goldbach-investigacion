"""Tests auxiliares de la ronda 09: no verifican GRH ni cotas asintoticas."""
import itertools
import math
from fractions import Fraction

import numpy as np
from sympy import factorint, primitive_root, totient, mobius

rng = np.random.default_rng(20261209)


def local_exponents(r, p, k):
    n = p**k
    r %= n
    if p == 2 and k == 1:
        return (), ()
    if p == 2 and k >= 3:
        sign = 0 if r % 4 == 1 else 1
        target = r if sign == 0 else (-r) % n
        powers = {pow(5, j, n): j for j in range(2**(k-2))}
        return (sign, powers[target]), (2, 2**(k-2))
    g = int(primitive_root(n))
    order = int(totient(n))
    powers = {pow(g, j, n): j for j in range(order)}
    return (powers[r],), (order,)


def chars(q):
    units = np.array([r for r in range(q) if math.gcd(r, q) == 1], dtype=int)
    coords = []
    orders = []
    for p, k in factorint(q).items():
        data = [local_exponents(int(r), int(p), int(k)) for r in units]
        coords.extend(np.array([x[0][i] for x in data]) for i in range(len(data[0][1])))
        orders.extend(data[0][1])
    rows = []
    for exps in itertools.product(*(range(d) for d in orders)):
        phase = np.zeros(len(units))
        for h, v, order in zip(exps, coords, orders):
            phase += h * v / order
        rows.append(np.exp(2j*np.pi*phase))
    return units, np.array(rows)


nq = 0
for q in range(1, 81):
    units, C = chars(q)
    phi = len(units)
    assert C.shape == (phi, phi)
    np.testing.assert_allclose(C @ C.conj().T, phi*np.eye(phi), atol=1e-9)
    c = np.exp(2j*np.pi*np.outer(np.arange(q), units)/q) @ C.conj().T
    c1 = c[1 % q]
    np.testing.assert_allclose(c[units], C.T*c1, atol=1e-8)
    np.testing.assert_allclose(np.sum(abs(c)**2, axis=0), q*phi, atol=1e-7)
    assert np.max(abs(c1)**2) <= q + 1e-7
    assert abs(c1[0] - int(mobius(q))) < 1e-8
    for _ in range(3):
        r = rng.normal(size=phi) + 1j*rng.normal(size=phi)
        lhs = np.sum(abs(c[units] @ r / phi)**2)
        rhs = np.sum(abs(c1*r)**2)/phi
        np.testing.assert_allclose(lhs, rhs, atol=1e-8, rtol=1e-10)
    nq += 1
print(f"Caracteres: {nq} modulos, incluidas potencias primas e inducidos; 240 vectores complejos para (20.5). OK")

for _ in range(300):
    n = int(rng.integers(3, 70))
    h = float(rng.uniform(0.01, 25))
    r = rng.uniform(0, 3, n)
    idx = np.arange(n)
    overlap = np.maximum(h - abs(idx[:, None] - idx[None, :]), 0)
    integral = float(r @ overlap @ r)
    # Integral independiente por barrido de puntos de inicio/fin.
    events = sorted([(float(i-h), float(v)) for i, v in enumerate(r)] +
                    [(float(i), -float(v)) for i, v in enumerate(r)])
    current = 0.0
    last = events[0][0]
    sweep = 0.0
    for pos, jump in events:
        sweep += (pos-last)*current**2
        current += jump
        last = pos
    np.testing.assert_allclose(integral, sweep, rtol=1e-10, atol=1e-7)
    assert integral <= h*float(sum(r))**2+1e-6
print("300 ventanas: identidad de solapamiento y cota de masa (20.3). OK")

plateau = Fraction(23,20)-Fraction(25,24)
assert plateau == Fraction(13,120)
assert plateau-Fraction(1,200) > Fraction(1,10)
d_star = Fraction(256,18750)
margin = d_star/20 * Fraction(24,25)
assert margin == Fraction(2048,3125000)
assert margin > Fraction(1,2000)
print(f"Constantes exactas: meseta {plateau}; margen R_c/N >= {float(margin):.8f} antes del error asintotico. OK")

# Instancia finita del modelo, pesos constantes log X. Para poder comprobar
# TODOS los objetivos se usa el conteo sin peso, no la ventana d_N.
Q = 210
X = 2*Q*1000
L = math.log(X)
b = Q/int(totient(Q))
prob = b/L
assert 2*prob <= 1
eligible = np.gcd(np.arange(1, X//2, dtype=np.int64), Q) == 1
left = np.arange(1, X//2, dtype=np.int64)[eligible]
u = rng.random(len(left))
selected = np.zeros(X, dtype=np.int64)
selected[left[u < prob]] = 1
selected[X-left[(u >= prob) & (u < 2*prob)]] = 1
assert not np.any(selected[1:] * selected[:0:-1])
assert not np.any(selected[np.gcd(np.arange(X), Q) != 1])
# FFT para todos los conteos; se verifica el error de redondeo y muestras directas.
fft_n = 1 << (2*X-2).bit_length()
raw = np.fft.irfft(np.fft.rfft(selected, n=fft_n)**2, n=fft_n)
assert np.max(abs(raw-np.rint(raw))) < 1e-5
counts = np.rint(raw).astype(np.int64)
assert counts[X] == 0
for n in [X, X-2, X+2, 3*X//4, 5*X//4]:
    i = np.arange(max(0,n-X+1), min(X,n+1))
    assert counts[n] == np.dot(selected[i], selected[n-i])
targets = np.arange(3*X//4, 5*X//4+1, 2)
zeros = targets[counts[targets] == 0]
assert np.array_equal(zeros, [X])
print(f"Modelo artificial: Q={Q}, X={X}, seleccionados={selected.sum()}, objetivos pares={len(targets)}.")
print(f"  Unico cero del conteo sin peso en el intervalo: {int(zeros[0])}; minimo de los otros conteos: {counts[targets[targets!=X]].min()}.")
print("  Modelo sintetico; NO son primos ni una verificacion de Goldbach. Se usa FFT redondeada y 5 contrastes directos.")
print("Todas las aserciones ejecutadas pasaron.")
