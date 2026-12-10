"""Pruebas algebraicas y numericas de L6, L8, L9, P4.
NO calcula ceros de zeta ni verifica RH u O5.
Dependencias: Python 3 y NumPy.
"""
import math
import numpy as np


def W(t):
    return np.maximum(0., 1.-36.*(t-.5)**2)**2


def mangoldt(N):
    a=np.zeros(N)
    prime=np.ones(N,dtype=bool)
    prime[:2]=False
    for p in range(2,N):
        if prime[p]:
            prime[p*p:N:p]=False
            m=p
            while m<N:
                a[m]=math.log(p)
                m*=p
    return a


def mask(N,q):
    return np.array([math.gcd(m,q)==math.gcd(N-m,q)==1 for m in range(N)])


def algebra():
    checks=0
    min_margin=1.
    I=8/45
    J=I*(1/4-1/(36*7))
    for beta in np.linspace(1/8,1/3,101):
        D=beta*I-beta**2*J/2
        min_margin=min(min_margin,D/I)
        assert D>=23/192*I
        checks+=1
    for N in range(12,502,2):
        a=mangoldt(N)[1:]
        m=np.arange(1,N)
        w=W(m/N)
        for q in (2,6,10,30):
            allowed=mask(N,q)[1:]
            for beta in (.125,.2,1/3):
                b=beta*m/N
                z=b-a  # oracle algebraico; NO es reconstruccion desde ceros
                weight=w*allowed
                R=np.sum(weight*a*a[::-1])
                Q=np.sum(weight*z*z[::-1])
                cross=np.sum(weight*(b*a[::-1]+b[::-1]*a-b*b[::-1]))
                assert abs(R-Q-cross)<1e-9*N
                checks+=1
        # Espectro simetrico sintetico: la no negatividad de h no implica Q>=0.
        gamma=math.pi/(2*math.log(N/2))
        z=np.sqrt(m)*np.cos(gamma*np.log(m))
        Q=np.sum(w*mask(N,2)[1:]*z*z[::-1])
        assert Q<0
        checks+=1
    print(f'Algebra, margen y contraejemplo sintetico: {checks} pruebas; min D/I={min_margin:.9f}')


def window():
    # Trabajar en coordenada u/Delta, Delta=1. Discretizar caja y k-fold convolucion.
    # Usar FFT para aproximar convolucion continua; sin pretension de rigor de intervalos.
    step=1/32768
    for k in (4,8,16,32):
        a=.25
        xa=np.arange(-round(a/step),round(a/step)+1)*step
        f=np.ones(len(xa)); f[[0,-1]]*=.5
        b=a/k
        xb=np.arange(-round(b/step),round(b/step)+1)*step
        u=np.ones(len(xb)); u[[0,-1]]*=.5; u/=u.sum()
        for _ in range(k):
            # FFT convolution, rather than quadratic direct convolution.
            length=len(f)+len(u)-1
            size=1<<(length-1).bit_length()
            f=np.fft.irfft(np.fft.rfft(f,size)*np.fft.rfft(u,size),size)[:length]
        norm=np.sum(f*f)*step
        mass=(f.sum()*step)**2/norm
        assert .25-1e-8<=norm<=.5+1e-8
        assert .5-1e-8<=mass<=1+1e-8
        # Fourier transform of autocorrelation from numerical f vs analytic sinc.
        x=(np.arange(len(f))-(len(f)-1)/2)*step
        for gamma in (0.,3.,17.,42.):
            numerical=abs(np.sum(f*np.exp(1j*gamma*x))*step)**2/norm
            analytic=(.5*np.sinc(a*gamma/np.pi)*np.sinc(a*gamma/(k*np.pi))**k)**2/norm
            assert abs(numerical-analytic)<1e-6
        print(f'Ventana k={k}: masa g/Delta={mass:.9f}, norma f^2/Delta={norm:.9f}')


def poisson():
    # Aproximacion por trapecios/FFT a las integrales, sobre periodo P multiplo de q.
    # Comparar el nucleo complejo original con suma de modos; incluir ambos signos.
    checks=0
    worst=0.
    for N,q in ((60,2),(60,6),(62,6),(62,10),(60,30)):
        P=q*math.ceil(N/q)
        s=256
        x=np.arange(P*s)/s
        t=x/N
        central=(t>1/3)&(t<2/3)
        m=np.arange(1,N)
        allowed=mask(N,q)[1:]
        residues=np.array([a for a in range(q) if math.gcd(a,q)==math.gcd(N-a,q)==1])
        for gamma,eta in ((0.,0.),(11.,17.),(math.pi*N/2,-math.pi*N/2),(N,-.7*N)):
            F=np.zeros(P*s,dtype=complex)
            xx=x[central]
            F[central]=W(xx/N)*np.sqrt(xx*(N-xx))*np.exp(1j*(gamma*np.log(xx)+eta*np.log(N-xx)))
            direct=np.sum(W(m/N)*allowed*np.sqrt(m*(N-m))*np.exp(1j*(gamma*np.log(m)+eta*np.log(N-m))))
            transform=np.fft.fft(F)/s
            # Finite numerical modes, large enough to check the identity in the selected cases.
            ell=np.arange(-100*q,100*q+1)
            c=np.exp(2j*np.pi*ell[:,None]*residues[None,:]/q).sum(axis=1)
            reconstructed=np.sum(c*transform[(ell*(P//q))%(P*s)])/q
            err=abs(reconstructed-direct)/N**2
            assert err<2e-5,(N,q,gamma,eta,err)
            worst=max(worst,err)
            checks+=1
    print(f'Poisson: {checks} nucleos sinteticos; max error absoluto/N^2={worst:.3e}')


if __name__=='__main__':
    algebra(); window(); poisson()
    print('OK. Solo comprobaciones algebraicas/sinteticas; no es una prueba de Goldbach.')
