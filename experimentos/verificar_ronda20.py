"""Finite checks for the paired spectral formulation. No zeros are computed.
Requires numpy and sympy. The character energies are evaluated arithmetically.
"""
import math
import itertools
from collections import Counter, defaultdict
import numpy as np
from sympy import factorint, primitive_root

counts = Counter()

def check(name, value):
    if not value:
        raise AssertionError(name)
    counts[name] += 1

def near(x, y):
    return np.allclose(x, y, rtol=2e-10, atol=2e-9)

def W(t):
    t = np.asarray(t, dtype=float)
    z = 4*(t-.5)
    r = np.zeros_like(z)
    j = abs(z)<1
    r[j] = np.exp(1-1/(1-z[j]**2))
    return r

def U(t):
    t = np.asarray(t, dtype=float)
    return 2*t**.25*W(t)

limit = 2**20
isprime = np.ones(limit+1, dtype=bool)
isprime[:2] = False
for p in range(2, math.isqrt(limit)+1):
    if isprime[p]:
        isprime[p*p::p] = False
lam = np.zeros(limit+1)
for p0 in np.flatnonzero(isprime):
    p = int(p0)
    v = p
    while v <= limit:
        lam[v] = math.log(p)
        v *= p
square = np.zeros(limit+1, dtype=bool)
square[np.arange(1,math.isqrt(limit)+1)**2] = True

# Complete multiplicative Fourier transform, using cyclic coordinates in each CRT factor.
def char_table(N):
    units = np.array([n for n in range(1,N) if math.gcd(n,N)==1])
    orders, coordinates = [], []
    for p0,e0 in factorint(N).items():
        p,e = int(p0),int(e0)
        q=p**e
        if p==2 and e==1:
            continue
        if p==2 and e>=3:
            d=2**(e-2)
            table={}
            for j in range(d):
                a=pow(5,j,q)
                table[a]=(0,j)
                table[(-a)%q]=(1,j)
            orders.extend((2,d))
            coordinates.extend([[table[int(n)%q][j] for n in units] for j in (0,1)])
        else:
            d=q-q//p
            g=int(primitive_root(q))
            table={pow(g,j,q):j for j in range(d)}
            orders.append(d)
            coordinates.append([table[int(n)%q] for n in units])
    indices = list(itertools.product(*(range(d) for d in orders)))
    M = np.asarray(indices, dtype=int)
    coords=np.asarray(coordinates)
    chars=np.exp(2j*np.pi*(M/np.array(orders))@coords)
    odd=np.real(chars[:, -1]) < 0
    return units, orders, indices, chars, odd

for N in range(4,513,2):
    n,orders,indices,chars,odd=char_table(N)
    phi=len(n)
    check('odd cardinality',odd.sum()*2==phi)
    check('orthogonality',near(chars@chars.conj().T,phi*np.eye(phi)))
    a=lam[n]*W(n/N)
    b=a*square[n]
    c=lam[n]*U(n/N)*square[n]
    f=a-b
    p=a*isprime[n]
    A,B,C,F,P=(chars[odd]@np.stack((a,b,c,f,p),axis=1)).T
    def ip(x,y): return (2/phi)*np.vdot(y,x)
    def refl(x,y): return np.dot(x,y[::-1])
    def diag(x): return np.dot(x,x)
    for x,X in ((a,A),(b,B),(c,C),(f,F),(p,P)):
        check('odd energy identity',near(ip(X,X),diag(x)-refl(x,x)))
    check('mixed square identity',near(ip(A,B),diag(b)-refl(a,b)))
    check('mixed matched weight identity',near(ip(A,C),np.dot(a,c)-refl(a,c)))
    check('square removal',near(F,A-B))
    check('disjoint supports',near(np.dot(f,b),0))
    check('reflection after removing squares',near(refl(f,f),refl(a,a)-2*refl(a,b)+refl(b,b)))
    check('odd energy correction',near(ip(F,F),ip(A,A)-diag(b)-refl(b,b)+2*refl(a,b)))
    check('prime power removal sign',refl(f,f)>=refl(p,p)-1e-10)
    if N%8!=2:
        check('square-square local obstruction',near(refl(b,b),0) and near(refl(c,c),0))
    # Projection onto the fibers chi^2 in the odd family.
    groups=defaultdict(list)
    for j,k in enumerate(np.asarray(indices)[odd]):
        groups[tuple((2*int(i))%d for i,d in zip(k,orders))].append(j)
    projected=np.empty_like(A)
    hset={int(x*x%N) for x in n}
    hset|={(-x)%N for x in tuple(hset)}
    inH=np.isin(n,list(hset))
    for fiber in groups.values():
        projected[fiber]=np.mean(A[fiber])
        check('square fiber constant',near(B[fiber],B[fiber[0]]) and near(C[fiber],C[fiber[0]]))
    check('fiber projection identity',near(projected,chars[odd]@(a*inH)))
    check('half-sector vanishes on complement',near(chars[odd]@(b*~inH),0))
    check('reflection preserves H',np.array_equal(inH,inH[::-1]))
    check('Goldbach separates across H',near(refl(a,a),refl(a*inH,a*inH)+refl(a*~inH,a*~inH)))
    check('matched energy comparison exact',near(ip(C,C)/math.sqrt(N)-ip(A,A)/N,refl(a,a)/N+(diag(c)-refl(c,c))/math.sqrt(N)-diag(a)/N))

# Independent quadratures for matched weights.
x,w=np.polynomial.legendre.leggauss(256)
t=.5+.25*x; wt=.25*w
s=.5*(.5+math.sqrt(.75))+.5*(math.sqrt(.75)-.5)*x
ws=.5*(math.sqrt(.75)-.5)*w
I0=np.dot(wt,W(t)**2); I1=np.dot(wt,W(t)**2*np.log(t))
J=np.dot(ws,U(s*s)**2); K=np.dot(ws,U(s*s)**2*np.log(s))
check('matched weight log coefficient',near(J/2,I0))
check('matched weight constant coefficient',near(K,I1))
print('I0 = %.12g; I1 = %.12g; J_U/2 = %.12g; K_U = %.12g'%(I0,I1,J/2,K))

# Arithmetic proxies for the spectral energies; no assumption about zeros is tested.
rng=np.random.default_rng(20261211)
print('\nScale | samples | mean abs comparator error | max abs error | mean G_prime/N')
for k in (10,12,14,16,18,19):
    lo=2**k
    hi=min(2*lo,limit)
    Ns=np.unique(2*rng.integers(lo//2,hi//2,size=24))
    err=[]; gold=[]
    for N0 in Ns:
        N=int(N0)
        n=np.arange(1,N)
        mask=np.gcd(n,N)==1
        a=lam[n]*W(n/N)*mask
        c=lam[n]*U(n/N)*mask*square[n]
        p=a*isprime[n]
        Aenergy=np.dot(a,a)-np.dot(a,a[::-1])
        Cenergy=np.dot(c,c)-np.dot(c,c[::-1])
        comparator=Cenergy/math.sqrt(N)-Aenergy/N
        g=np.dot(p,p[::-1])/N
        err.append(abs(comparator-g));gold.append(g)
        check('arithmetic proxy energy nonnegative',Aenergy>=-1e-8 and Cenergy>=-1e-8)
    print(f'{lo:7d} | {len(Ns):2d} | {np.mean(err):.8f} | {max(err):.8f} | {np.mean(gold):.8f}')

print('\nPassed checks:')
for name,c in counts.items(): print(f'{name}: {c}')
print('TOTAL:',sum(counts.values()))
print('No failed assertions. Numerical algebra only; no GRH or pointwise bound verified.')
