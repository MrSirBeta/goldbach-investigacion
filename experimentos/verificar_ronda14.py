"""Tests de identidades y cambios de variable. No evalua ceros reales ni GRH."""
from fractions import Fraction as F
from math import exp, expm1, log, log1p, gcd, pi
from random import Random
from scipy.integrate import quad
import cmath

rng=Random(1401)
# Verificar la cuenta de conductores mediante inversion de Mobius.
M=1000
phi=[0]+[sum(gcd(a,q)==1 for a in range(q)) for q in range(1,M+1)]
primitive=phi.copy()
for q in range(1,M+1):
    for k in range(2*q,M+1,q):
        primitive[k]-=primitive[q]
for q in range(1,M+1):
    assert primitive[q]>=0
    assert sum(primitive[d] for d in range(1,q+1) if q%d==0)==phi[q]

# Derivadas racionales, puntos estacionarios y alias exacto (gamma,eta en unidades pi).
for _ in range(1000):
    N=rng.randrange(2000,20000)*2
    u,v=rng.randrange(5,80),rng.randrange(5,80)
    t=F(rng.randrange(1,20),2)
    z,zp=F(rng.randrange(-10,11),50),F(rng.randrange(-10,11),50)
    A,B=N+u*z,N+v*zp
    x,y=A-u*t,B-v*t
    gamma,eta=F(rng.randrange(-100,101)),F(rng.randrange(-100,101))
    derivative=-gamma*u/x+eta*v/y
    assert derivative==(eta*v*A-gamma*u*B+u*v*(gamma-eta)*t)/(x*y)
    # Pick same-sign frequencies so t is an exact zero-mode stationary point.
    gamma,eta=x/u,y/v
    assert -gamma*u/x+eta*v/y==0
    if gamma!=eta:
        assert (gamma*u*B-eta*v*A)/(u*v*(gamma-eta))==t
        assert -gamma*u*u/(x*x)+eta*v*v/(y*y)==1/eta-1/gamma
    else:
        assert v*A==u*B
    # Opposite signs, with frequencies measured in units of pi:
    gamma,eta=x/u,-y/v
    assert -gamma*u/x+eta*v/y==-2
    assert eta*v*A-gamma*u*B+u*v*(gamma-eta)*t==-2*x*y

# Sampling inequality, verified for real affine functions and rational parameters.
for _ in range(1000):
    u=F(rng.randrange(1,100),rng.randrange(1,15))
    a,b=F(rng.randrange(-50,51),7),F(rng.randrange(-50,51),11)
    # V(center+s)=a+b*s, -u/2<=s<=u/2.
    energy=a*a*u+b*b*u**3/12
    derivative_energy=b*b*u
    assert a*a<=(2/u)*energy+2*u*derivative_energy

# Normalized Gevrey window and exact logarithmic change of variable.
def bump(z):
    return exp(1-1/(1-16*z*z)) if abs(z)<.25 else 0.
B=(1-quad(bump,-.25,.25,epsabs=1e-13)[0])/quad(lambda z:z*z*bump(z),-.25,.25,epsabs=1e-13)[0]
def g(z): return bump(z)*(1+B*z*z)
assert abs(quad(g,-.25,.25,epsabs=1e-12)[0]-1)<1e-11 and g(0)==1 and B>0

def cquad(f,a,b):
    return complex(quad(lambda x:f(x).real,a,b,epsabs=1e-11,limit=400)[0],quad(lambda x:f(x).imag,a,b,epsabs=1e-11,limit=400)[0])
error=0.; tests=0
for h in [1e-4,.002,.01,.05,.15,.25]:
    lo,hi=log1p(-h/4)/h,log1p(h/4)/h
    for omega in [0.,1.,5.,10.,20.,50.,100.,200.]:
        gamma=omega/h
        a=cquad(lambda z:g(z)*(1+h*z)**(-.5)*cmath.exp(1j*gamma*log1p(h*z)),-.25,.25)
        b=cquad(lambda y:g(expm1(h*y)/h)*exp(h*y/2)*cmath.exp(1j*omega*y),lo,hi)
        error=max(error,abs(a-b));tests+=1
        assert abs(a-b)<1e-9
print('Ronda 14: pruebas auxiliares reproducibles')
print('Cuenta de caracteres por conductor (inversion, enteros):',M)
print('Fase, estacionariedad, segunda derivada y alias (grupos racionales):',1000)
print('Desigualdad de muestreo (funciones afines):',1000)
print('Normalizacion numerica de g: 1')
print('Cambios de variable logaritmicos (frecuencias sinteticas):',tests)
print('Maxima discrepancia numerica del cambio de variable:',format(error,'.3e'))
print('Todas las aserciones implementadas pasaron.')
print('No son pruebas de (30.2), de las cotas asintoticas, de GRH, de O13 ni de Goldbach.')
