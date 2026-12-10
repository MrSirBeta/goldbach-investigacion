"""Ronda 06: comprobaciones simbolicas y numericas de lemas auxiliares.
No calcula ceros de zeta ni prueba O5/O6. Requiere Python 3, scipy y sympy.
"""
import math
from fractions import Fraction
import random
import warnings
import sympy as sp
from scipy.integrate import quad, IntegrationWarning


def w(t):
    return (1 - 36*(t-.5)**2)**2 if 1/3 <= t <= 2/3 else 0.0


def oscillatory(S, tau):
    def phase(t):
        return S*(tau*math.log(t)+(1-tau)*math.log1p(-t))
    def amp(t):
        return w(t)*math.sqrt(t*(1-t))
    pts = [tau] if 1/3 < tau < 2/3 else None
    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        re = quad(lambda t: amp(t)*math.cos(phase(t)), 1/3, 2/3,
                  epsabs=2e-11, epsrel=2e-11, limit=1500, points=pts)[0]
        im = quad(lambda t: amp(t)*math.sin(phase(t)), 1/3, 2/3,
                  epsabs=2e-11, epsrel=2e-11, limit=1500, points=pts)[0]
    theta = phase(tau)-math.pi/4
    approx = math.sqrt(2*math.pi/S)*w(tau)*tau*(1-tau)*complex(math.cos(theta),math.sin(theta))
    return abs(complex(re,im)-approx)*S**1.5/math.log(2*S)


def main():
    t,g,e,l,N = sp.symbols('t gamma eta ell N', positive=True)
    p=g*sp.log(t)+e*sp.log(1-t)-sp.pi*l*N*t
    assert sp.simplify(sp.diff(p,t,2)+g/t**2+e/(1-t)**2)==0
    assert sp.simplify(sp.diff(p,t,3)-2*g/t**3+2*e/(1-t)**3)==0
    p3=sp.diff(p,t,3).subs({g:sp.pi*N/2,e:-sp.pi*N/2,t:sp.Rational(1,2)})
    assert sp.simplify(p3-16*sp.pi*N)==0
    P=g*sp.log(N*g/(g+e))+e*sp.log(N*e/(g+e))-sp.pi/4
    assert sp.simplify(sp.diff(P,g)-sp.log(N*g/(g+e)))==0
    assert sp.simplify(sp.diff(P,e)-sp.log(N*e/(g+e)))==0
    assert sp.simplify(sp.diff(P,g,e)+1/(g+e))==0
    assert sp.simplify(sp.diff(P,g,2)-e/(g*(g+e)))==0
    W=(1-36*(t-sp.Rational(1,2))**2)**2
    I=sp.integrate(W,(t,sp.Rational(1,3),sp.Rational(2,3)))
    J=sp.integrate(W*t*(1-t),(t,sp.Rational(1,3),sp.Rational(2,3)))
    assert I==sp.Rational(8,45) and J==sp.Rational(124,2835)
    assert J/128==sp.Rational(31,90720) and J/64==sp.Rational(31,45360)
    print('Identidades simbolicas: derivadas de fase, ejemplo cubico, I, J y constantes correctas.')
    print(f'I={I}, J={J}, J/64={J/64}, J/128={J/128}')
    print(f'Cota limite U_N: {-float(I/8-J/128):.10f}; meta: {-float(I/20):.10f}')
    print(f'Cota limite F_N: {-float(J/64):.10f}; meta: {-float(J/128):.10f}')
    # Test de geometria de soportes; independiente del perfil interior de g.
    rng=random.Random(20261209)
    ntests=0; overlaps=0
    for n in [4,6,10,20,100,1000,10000,1000000]:
        delta=1/(4*n)
        assert math.exp(2*delta)/2 < 1
        for _ in range(1000):
            x=n/3+rng.random()*n/3
            m=round(x); r=round(n-x)
            a=abs(math.log(m/x))<=delta if m>=2 else False
            b=abs(math.log(r/(n-x)))<=delta if r>=2 else False
            if a and b:
                overlaps+=1
                assert m+r==n
            ntests+=1
    print(f'Geometria de soportes: {ntests} centros; {overlaps} solapamientos; todos conservan m+r=N.')
    print('Fase estacionaria: error absoluto escalado por S^(3/2)/log(2S).')
    allerr=[]
    for S in [200,1000,4000]:
        errs=[oscillatory(S,tau) for tau in [.22,.25,.32,1/3,.34,.4,.5,.6,.66,2/3,.68,.75,.8]]
        allerr.extend(errs)
        print(f'S={S:4d}; 13 posiciones, maximo={max(errs):.8f}')
    assert len(allerr)==39 and max(allerr)<100 # control de consistencia de estos ejemplos, no cota universal
    print('39 integrales de frecuencias sinteticas: sin fallos de consistencia en esta muestra.')
    print('No se calcularon ceros reales, ni se verificaron las desigualdades globales O5 u O6.')


if __name__=='__main__':
    main()
