"""Pruebas finitas de la ronda 15; no certifican GRH ni O14.
Python 3, biblioteca estándar. Semilla fija. Caracteres y fases sintéticos,
excepto las comprobaciones aritméticas de primalidad y coeficientes de Vaughan.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, sqrt, log, isclose
import cmath
import random

rng = random.Random(20261210)
checks = Counter()
MAX = 200000
mu = [1] * (MAX+1)
mu[0] = 0
prime = [True] * (MAX+1)
prime[0] = prime[1] = False
for p in range(2, MAX+1):
    if prime[p]:
        for n in range(2*p, MAX+1, p):
            prime[n] = False
        for n in range(p, MAX+1, p):
            mu[n] *= -1
        for n in range(p*p, MAX+1, p*p):
            mu[n] = 0

def divs(n):
    a=[]
    for i in range(1, int(sqrt(n))+1):
        if n%i == 0:
            a.append(i)
            if i*i!=n: a.append(n//i)
    return a

def phi(n):
    return sum(mu[d]*(n//d) for d in divs(n))

def ram(n,k):
    return sum(d*mu[n//d] for d in divs(gcd(n,k)))

def norm2(v): return sum(abs(x)**2 for x in v)
def dot(a,b): return sum(x*y.conjugate() for x,y in zip(a,b)).real
def add(vectors,dim): return tuple(sum(v[i] for v in vectors) for i in range(dim))

# L68: Parseval multiplicativo para modulos squarefree y Gram aditivo exacto.
# Se construyen caracteres como productos de caracteres de grupos ciclicos mod p.
def chars_squarefree(r):
    ps=[p for p in divs(r) if prime[p]]
    residues=[a for a in range(r) if gcd(a,r)==1]
    logs={}
    for p in ps:
        gen=next(g for g in range(1,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
        logs[p]={pow(gen,j,p): j for j in range(p-1)}
    for ks in product(*(range(p-1) for p in ps)):
        yield [cmath.exp(2j*pi*sum(k*logs[p][a%p]/(p-1) for p,k in zip(ps,ks))) for a in residues]

max_parseval_error=0.0
for trial in range(240):
    r=rng.choice([1,2,3,5,6,7,10,11,14,15,21,22,30,33,35,42,55,66,70,77,105])
    a=[k for k in range(r) if gcd(k,r)==1]
    weights=[rng.randint(-15,15) for _ in a]
    d=sum(x*x for x in weights)
    spectrum=sum(abs(sum(x*c.conjugate() for x,c in zip(weights,chi)))**2 for chi in chars_squarefree(r))/phi(r)
    err=abs(spectrum-d)
    max_parseval_error=max(err,max_parseval_error)
    assert isclose(spectrum,d,abs_tol=1e-7,rel_tol=1e-12)
    q=sum(x*y*ram(r,aa-bb) for aa,x in zip(a,weights) for bb,y in zip(a,weights))
    assert 0<=q<=r*d
    checks['Parseval multiplicativo y Gram local (grupos)']+=1

# L69: pesos primos cero en las clases prohibidas, en muestras centrales.
invalid=0
for trial in range(4000):
    n=2*rng.randint(200,50000)
    u=rng.randint(2,max(2,int(sqrt(n)*1.3)))
    t=rng.randint(max(2,(n//4+u-1)//u),max(2,3*n//(4*u)))
    m=n-u*t
    if not (n/4<=m<=3*n/4 and u<n/4 and t<n/4): continue
    if gcd(t,n)>1:
        invalid+=1
        assert not prime[m]
    if gcd(u,n)>1: assert not prime[m]
    checks['Mascara de coprimalidad con primos reales']+=1

# L71: conteo de caracteres por divisor y cota de cuadrados con max/suma.
phis=[0]+[phi(n) for n in range(1,1001)]
phistar=[0]+[sum(mu[n//d]*phis[d] for d in divs(n)) for n in range(1,1001)]
for u in range(1,1001):
    assert sum(phistar[q] for q in divs(u))==phis[u]
    assert phistar[u]>=0
    Q=rng.randint(1,u)
    a=sum(phistar[q] for q in divs(u) if q<=Q)
    assert a<=Q*len(divs(u)) and a<=phis[u]
    checks['Conteo de inductores y maximo por modulo']+=1

# P30 y L73: Gram con vectores complejos gaussianos enteros, intersecciones y vecinos.
# La representacion es sintetica; no usa valores L ni ceros.
for trial in range(600):
    U=rng.randint(3,12); O=rng.randint(2,7); dim=rng.randint(2,5)
    D=rng.randint(1,U-1)
    V={(u,o):tuple(complex(rng.randint(-3,3),rng.randint(-3,3)) for _ in range(dim))
       for u in range(U) for o in range(O) if rng.random()<0.65}
    zero=(0j,)*dim
    V={(u,o):V.get((u,o),zero) for u in range(U) for o in range(O)}
    by_u=[add([V[u,o] for o in range(O)],dim) for u in range(U)]
    by_o=[add([V[u,o] for u in range(U)],dim) for o in range(O)]
    total=norm2(add(by_u,dim))
    same_u=sum(norm2(x) for x in by_u)
    same_o=sum(norm2(x) for x in by_o)
    inter=sum(norm2(x) for x in V.values())
    far=0; near_cross=0; cross=0; far_same=0
    for u in range(U):
        for v in range(U):
            if u==v: continue
            for o in range(O):
                for p in range(O):
                    if o==p:
                        if abs(u-v)>D: far_same+=dot(V[u,o],V[v,p])
                    else:
                        val=dot(V[u,o],V[v,p]); cross+=val
                        if abs(u-v)>D: far+=val
                        else: near_cross+=val
    assert isclose(total,same_u+same_o-inter+cross,abs_tol=1e-7)
    assert isclose(cross,far+near_cross,abs_tol=1e-7)
    close_abs=sum(abs(dot(by_u[u],by_u[v])) for u in range(U) for v in range(U) if abs(u-v)<=D)
    assert close_abs <= (2*D+1)*same_u+1e-7
    close_all=sum(dot(by_u[u],by_u[v]) for u in range(U) for v in range(U) if abs(u-v)<=D)
    assert isclose(total,close_all+far_same+far,abs_tol=1e-7)
    same_orbit_bound=sum(sum(sqrt(norm2(V[u,o])) for u in range(U))**2 for o in range(O))
    assert abs(total-far) <= close_abs+same_orbit_bound+1e-7
    checks['Gram: inclusion-exclusion, modulos cercanos y orbitas (grupos)']+=1

# L74: identidades de derivadas con aritmetica racional exacta.
for trial in range(1600):
    n=rng.randint(10000,200000)
    u=rng.randint(20,150); v=rng.randint(20,150); t=rng.randint(5,30)
    z=F(rng.randint(-2,2),8); zp=F(rng.randint(-2,2),8)
    x=n-u*(t-z); y=n-v*(t-zp)
    assert x>0 and y>0
    a=F(u,x); b=F(v,y); ga=rng.randint(-1000,1000); et=rng.randint(-1000,1000)
    f2=-ga*a*a+et*b*b; f3=-2*ga*a**3+2*et*b**3
    assert a-b==F(n*(u-v)+u*v*(zp-z),x*y)
    assert f3-2*b*f2==-2*ga*a*a*(a-b)
    assert f3-2*a*f2==2*et*b*b*(b-a)
    checks['Identidades racionales de fase y desplazamientos (grupos)']+=1

# P28: comprobacion numerica de presupuestos de corte para bloques teoricos.
# No verifica constantes de los O grandes; comprueba la aritmetica de exponentes.
for k in [10,20,30,40,60,100]:
    n=10.0**k
    for a in [0.2,0.25,0.3,0.4,0.5,0.6,0.75,0.8]:
        S=n**a; L=n/S
        for b in [0,0.025,0.1,0.125,0.2,0.3,0.4,0.5,0.6,0.8]:
            H=n**b
            if H>L*log(n)**2: continue
            q0=n**0.4/sqrt(H)*(1+H/L)**2
            Q=min(2*S,max(1,q0)) # sin piso, mayorante del corte entero
            signed=Q*sqrt(n*H)*(1+H/L)**(-2)
            diag=Q**2*H*(1+H/L)**(-4)
            assert signed <= max(n**0.9,n/sqrt(S))*(1+1e-12)
            assert diag <= max(n**0.8,L)*(1+1e-12)
            checks['Presupuestos de corte por altura y conductor']+=1

# L77: coeficientes exactos de Vaughan en semiprimos reales.
primes=[i for i in range(11,500) if prime[i]]
for trial in range(1500):
    p,r=rng.sample(primes,2); n=p*r
    U=V=rng.randint(2,min(p,r)-1)
    d=[d for d in divs(n) if d>U and n//d>V]
    assert sorted(d)==sorted([p,r])
    # beta_V(t)=log(t) para t primo >V
    b=sum(mu[d]*log(n//d) for d in [p,r])
    assert isclose(b,-log(n),abs_tol=1e-12)
    checks['Coeficientes de Vaughan en semiprimos reales']+=1

print('Ronda 15: comprobaciones auxiliares reproducibles')
for k,v in checks.items(): print(f'{k}: {v}')
print(f'TOTAL DE GRUPOS: {sum(checks.values())}')
print(f'Clases exteriores prohibidas examinadas: {invalid}')
print(f'Error maximo absoluto de Parseval (coma flotante): {max_parseval_error:.3e}')
print('Todas las aserciones pasaron. Sin evaluacion de ceros reales de funciones L.')
print('No certifica estimaciones asintoticas, GRH, O14 ni Goldbach.')
