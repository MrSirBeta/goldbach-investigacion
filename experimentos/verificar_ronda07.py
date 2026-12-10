"""Ronda 07: verificaciones auxiliares, no una prueba sobre ceros de zeta.
Dependencias: numpy, scipy, sympy. Ejecutar con Python 3.
"""
import math
import numpy as np
from scipy.integrate import quad
import sympy as sp

D = 9989 / 6480 - 32 / 3 * math.log(2) + 16 / 3 * math.log(3)
J = 124 / 2835

def d(t):
    t = np.asarray(t, dtype=float)
    a = np.minimum(t, 1-t) / 8
    b = np.maximum(t, 1-t) / 8
    w = np.maximum(0, 1 - 36*(t-.5)**2)**2
    return w * (a - a*a/(3*b))

# 1. Integral simbolica y contraste con cuadratura.
t = sp.symbols('t')
w = (1-36*(t-sp.Rational(1,2))**2)**2
expr = 2*sp.integrate(w*(t/8-t**2/(24*(1-t))), (t, sp.Rational(1,3), sp.Rational(1,2)))
expected = sp.Rational(9989,6480)-sp.Rational(32,3)*sp.log(2)+sp.Rational(16,3)*sp.log(3)
assert sp.simplify(expr-expected)==0
assert abs(quad(lambda x: float(d(x)), 0,1,points=[1/3,.5,2/3])[0]-D)<1e-12
print('D =', format(D,'.15g'), '; 2D-J/64 =', format(2*D-J/64,'.15g'))

# 2. Producto de triangulos, simetria, positividad.
checks=0
for t0 in np.linspace(1/3,2/3,201):
    a,b=sorted([t0/8,(1-t0)/8])
    val=quad(lambda y: (1-y/a)*(1-y/b),0,a)[0]*2
    assert abs(val-(a-a*a/(3*b)))<1e-13
    assert abs(float(d(t0))-float(d(1-t0)))<1e-13
    assert d(t0)>=-1e-14
    checks+=1
print('Productos de triangulos y simetria:',checks)

# 3. Identidad de Fourier del peso de Montgomery.
rng=np.random.default_rng(712)
checks=0
for delta in rng.uniform(-20,20,40):
    # Integral simetrica y truncacion a 30 (cola <= e^-60).
    val=2*quad(lambda v: math.exp(-2*v)*math.cos(delta*v),0,30,epsabs=1e-11,limit=300)[0]
    assert abs(val-4/(4+delta**2))<1e-9
    checks+=1
print('Transformadas del peso de Montgomery:',checks)

# 4. Comprobacion algebraica de la descomposicion reflejada, con pesos
# sinteticos, y del recuento CRT para q fijo. No se supone distribucion prima.
checks=0
for n in range(20,302,2):
    m=np.arange(2,n-1)
    weights=d(m/n)
    p=rng.integers(0,20,len(m)).astype(float)
    for q in (2,6,30,210):
        phi=sum(math.gcd(a,q)==1 for a in range(q))
        b=q/phi
        Q=b*(np.gcd(m,q)==1)
        E=p-Q
        rc=np.dot(weights,p*p[::-1])
        cross=np.dot(weights,p*Q[::-1])
        bg=np.dot(weights,Q*Q[::-1])
        cov=np.dot(weights,E*E[::-1])
        assert abs(rc-(cov+2*cross-bg))<1e-9
        admissible=sum(math.gcd(a,q)==math.gcd(n-a,q)==1 for a in range(q))
        formula=math.prod(l-(1 if n%l==0 else 2) for l in (2,3,5,7) if q%l==0)
        assert admissible==formula
        checks+=1
print('Identidades reflejadas y CRT:',checks)

# 5. Promedio discreto con el peso LIMITE d, no con la ventana finita
# ni con ceros de Riemann. Solo ilustracion numerica de L24.
max_x=16000
limit=2*max_x
is_prime=np.ones(limit+1,dtype=bool)
is_prime[:2]=False
for p0 in range(2,math.isqrt(limit)+1):
    if is_prime[p0]: is_prime[p0*p0::p0]=False
lam=np.zeros(limit+1)
for p0 in np.flatnonzero(is_prime):
    m0=int(p0)
    while m0<=limit:
        lam[m0]=math.log(int(p0))
        m0*=int(p0)
print('Promedio discreto de R_d(N)/N ponderado por N (limite teorico 2D = %.10f):'%(2*D))
for X in (1000,4000,16000):
    vals=np.flatnonzero(lam[:2*X+1])
    rc=0.0
    for m0 in vals:
        # n/m entre 1/2 y 2 debido al soporte de d.
        lo=max(X-m0,(m0+1)//2)
        hi=min(2*X-m0,2*m0)
        if hi<lo: continue
        rs=vals[np.searchsorted(vals,lo):np.searchsorted(vals,hi,side='right')]
        rs=rs[(rs+m0)%2==0]
        rc+=lam[m0]*np.dot(lam[rs],d(m0/(m0+rs)))
    denom=np.arange(X+(X%2),2*X+1,2,dtype=np.int64).sum()
    print('X=%5d: %.10f ; diferencia con limite: %+.10f'%(X,rc/denom,rc/denom-2*D))
print('Todas las aserciones auxiliares superadas. No se prueban O5 ni O6.')
