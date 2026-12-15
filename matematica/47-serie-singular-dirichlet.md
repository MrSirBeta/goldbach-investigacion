# 47. Serie singular torcida: el espectro de los caracteres al cuadrado

Ronda 19. Deduccion a partir del capitulo 42. Las identidades son incondicionales; el desplazamiento de contorno se hace bajo GRH. No se afirma novedad bibliografica. Los parametros racionales se mantienen fijos en las asintoticas de esta seccion.

## 47.1. Reduccion multiplicativa exacta

Escribimos e(x)=exp(2 pi i x), C2=0.660161815846... y S(2m)=2 C2 f(m), con f multiplicativa, f(2^j)=1 y f(p^j)=(p-1)/(p-2) para p impar y j>=1. Para (a,q)=1, sea Q=q/(q,2), A=2a/(q,2), de modo que e(2am/q)=e(Am/Q). Introducimos

$$D_{a,q}(s)=\sum_{n\ge1}n\mathfrak S(n)e(an/q)n^{-s}=4C_2 2^{-s}\sum_{m\ge1}m^{1-s}f(m)e(Am/Q).$$

Agrupar por d=(m,Q), m=dk, r=Q/d, (k,r)=1. Se cumple f(dk)=f(d)f_d(k), donde f_d es multiplicativa, f_d(p^j)=1 si p|2d, y f_d(p^j)=f(p) si p no divide 2d y j>=1. Definir

$$c_\chi(A;r)=\frac1{\varphi(r)}\sum_{b\in(\mathbb Z/r\mathbb Z)^\times}e(Ab/r)\overline{\chi(b)}.$$

Por ortogonalidad, en Re s>2:

$$D_{a,q}(s)=4C_2 2^{-s}\sum_{d\mid Q}d^{1-s}f(d)\sum_{\chi\bmod Q/d}c_\chi(A;Q/d)F_{d,\chi}(s),\tag{47.1}$$
$$F_{d,\chi}(s)=L(s-1,\chi)\prod_{p\nmid 2d}\left(1+\frac{\chi(p)p^{1-s}}{p-2}\right).$$

Separamos cada factor local en (1+chi(p)p^-s) por un factor convergente. Resulta

$$\boxed{F_{d,\chi}(s)=\frac{L(s-1,\chi)L(s,\chi)}{L(2s,\chi^2)}\prod_{p\mid 2d}(1+\chi(p)p^{-s})^{-1}H_{d,\chi}(s)}\tag{47.2}$$

$$H_{d,\chi}(s)=\prod_{p\nmid 2d}\left(1+\frac{2\chi(p)p^{-s}}{(p-2)(1+\chi(p)p^{-s})}\right).$$

El producto H converge localmente absolutamente en Re s>0; los factores finitos (1+chi(p)p^-s) no se anulan ahi. Se usan L im-primitivas cuando corresponde, con su convencion de factores de Euler. La expresion es meromorfa en Re s>0. No se afirma que H no tenga ceros, ni que los polos posibles no se cancelen en la suma finita (47.1).

**Consecuencia espectral:** los posibles polos no triviales de esta parte aritmetica proceden de los ceros de L(2s,chi^2). Bajo GRH estan en s=rho_{chi^2}/2, es decir Re s=1/4 e Im s=gamma_{chi^2}/2. La familia incluye el caso zeta del capitulo 44. Los factores de Euler omitidos pueden producir ceros en Re s=0, no en Re s>0. Un polo de L(2s,chi^2) no genera un polo de su reciproco. No se presupone simplicidad.

## 47.2. Un termino secundario comun a todos los racionales

Sea J_{a/q}(t)=sum_n n S(n)e(an/q) exp(-nt). Por Mellin, su transformada es Gamma(s)D_{a,q}(s). El residuo en s=2 es M_q^2, M_q=mu(q)/phi(q), por la media racional (42.3). Se puede justificar directamente mediante sumacion parcial y la singularidad simple en s=2. En s=1, solo puede haber contribucion si chi es principal (polo de L(s,chi)). Si r=Q/d>1, L(s-1,chi)=zeta(s-1) prod_{p|r}(1-p^{1-s}) tiene un cero en s=1 y cancela ese polo. La unica contribucion restante es d=Q, r=1, chi trivial. Su residuo, con el factor 4C2 2^-s incluido, es

$$2C_2 f(Q)\frac{\zeta(0)}{\zeta(2)}\prod_{p\mid 2Q}(1+p^{-1})^{-1}H_{Q,1}(1).$$

Comparado con Q=1, el cociente es 1: cada p impar divisor de Q cancela mediante f(p)=(1+1/p)H_{1,1,p}(1). El primo 2 no modifica el cociente. Por el calculo del capitulo 44, el residuo base es -1/2. Asi, independientemente de a y q,

$$\boxed{\operatorname{Res}_{s=1}D_{a,q}(s)=-1/2.}\tag{47.3}$$

Esta identidad de residuos es incondicional. Bajo GRH, para q fijo y 0<epsilon<1/4, el contorno de Mellin se puede desplazar a Re s=1/4+epsilon. Ahi L(2s,chi^2) no tiene ceros ni polos que impidan la estimacion del reciproco; por las cotas clasicas de L y de 1/L a distancia positiva de la linea critica hay crecimiento a lo sumo polinomico. Los productos H y los factores finitos son acotados en dicha franja y Gamma(s) aporta decaimiento exponencial. Por tanto

$$\boxed{J_{a/q}(t)=\frac{M_q^2}{t^2}-\frac1{2t}+O_{q,\epsilon}(t^{-1/4-\epsilon})\quad(t\to0^+).}\tag{47.4}$$

Sin GRH tambien se obtiene la formula con O_{q,epsilon}(t^-1/2-epsilon) desplazando a Re s=1/2+epsilon, donde Re(2s)>1. El mismo termino secundario subsiste incluso en racionales cuyo M_q es cero. Los residuos en 1/4+i gamma/2 se mantienen como posibles polos, no como una expansion convergente demostrada. Las constantes dependen de q: no usar (47.4) para denominadores crecientes sin estimacion adicional.

## 47.3. Alcance y antecedentes

La factorizacion para q=1 es la de Goldston–Suriajaya (Acta Arith. 200, 2021, DOI 10.4064/aa200821-24-2). La descomposicion por maximo comun divisor y caracteres es clasica. La expresion (47.1)-(47.4) es una deduccion en el proyecto, cuya originalidad no se ha comprobado exhaustivamente. Su ventaja es que conecta los ceros de cada L(s,chi) (en la parte prima) con los de L(s,chi^2) (en la parte aritmetica), sin identificar indebidamente sus ordenadas. No proporciona una cota inferior puntual de Goldbach.
