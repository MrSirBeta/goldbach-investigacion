# 18. Margen lineal para casi todos los pares, con exponente de ahorro

Ronda 08, ciclos 46–55. Este capítulo construye una estimación cuantitativa para **nuestra covarianza residual exacta**, no sólo para el número de Goldbach sin peso. Usa GRH para todos los caracteres de Dirichlet (incluye RH); no usa Montgomery fuerte ni la conjetura de cocientes. El método de círculo y el control de conjuntos excepcionales son clásicos. No se reivindica récord ni novedad en la teoría de Goldbach. El propósito es trasladar esas herramientas al peso de la investigación y localizar la brecha puntual.

## L28. Suma exponencial de primos en un intervalo fijo

Sea X grande y $L=\log X$, $I_X=[5X/12,7X/12]$, $e(z)=e^{2\pi iz}$. Escriba

$$S_X(\alpha)=\sum_{p\in I_X}\log p\,e(p\alpha),\qquad v_X(\beta)=\int_{I_X}e(\beta u)du.$$

Por GRH, uniformemente para caracteres módulo $q\le X$ y $u\asymp X$,

$$\theta(u,\chi)=\delta_\chi u+O(\sqrt X L^2).\tag{18.1}$$

Esta es la estimación clásica (Montgomery–Vaughan, *Multiplicative Number Theory I*, Teorema 13.7). Si $u$ es un extremo primo, el cambio entre extremo abierto y cerrado cuesta $O(L)$, absorbido en la cota. En $\alpha=a/q+\beta$, $(a,q)=1$, la expansión de la función $e(an/q)$ sobre el grupo de unidades da coeficientes $c_\chi=\sum_{r\in(\mathbb Z/q)^\times}e(ar/q)\overline{\chi(r)}$. Por Parseval en el grupo, $\sum_\chi|c_\chi|^2=\varphi(q)^2$, por lo que $\varphi(q)^{-1}\sum|c_\chi|\le\sqrt{\varphi(q)}$. El coeficiente principal es $\mu(q)$, y los primos que dividen q contribuyen a lo sumo $\log q$. Mediante sumación parcial en (18.1),

$$\boxed{S_X(a/q+\beta)=\frac{\mu(q)}{\varphi(q)}v_X(\beta)+O(\sqrt{qX}L^2(1+X|\beta|)).}\tag{18.2}$$

Incluye q=1. No se exige que todos los caracteres módulo q sean primitivos ni se usa una cota falsa de Gauss para caracteres inducidos. La norma L1 de los coeficientes se controla directamente por ortogonalidad.

## L29. Arcos menores y su energía

Tome $P=X^{1/3}/L^4$ (para X suficientemente grande, P>2). Los arcos mayores $\mathfrak M$ en el toro son los centrados en fracciones reducidas a/q, q<=P, con $|\beta|\le2P/(qX)$. Son disjuntos para X grande, pues la distancia entre centros distintos es >=1/(qr) y $4P^2<X$. Sea $\mathfrak m$ su complemento. Por aproximación de Dirichlet con $Q=\lfloor X/P\rfloor$, cada $\alpha$ tiene una fracción reducida de denominador $q\le Q$ y $|\beta|\le1/(qQ)\le2P/(qX)$. Si $\alpha\in\mathfrak m$, necesariamente q>P, de modo que $X|\beta|\le2$, y $\sqrt{qX}\le X/\sqrt P$. Como $\varphi(q)\ge\sqrt{q/2}$ (comprobable factor a factor), (18.2) da

$$\sup_{\mathfrak m}|S_X|\ll XP^{-1/2}L^2.$$

Por Parseval y Chebyshev, $\int_0^1|S_X|^2=\sum_{p\in I_X}\log^2p\ll XL$. Sea

$$E_X(N)=\int_{\mathfrak m} S_X(\alpha)^2 e(-N\alpha)d\alpha.$$

Los arcos son invariantes por negación, y $S_X(-\alpha)=\overline{S_X(\alpha)}$, así que E es real. Por Parseval,

$$\boxed{\sum_{N\in\mathbb Z}|E_X(N)|^2\le\int_{\mathfrak m}|S_X|^4\ll X^3P^{-1}L^5=X^{8/3}L^9.}\tag{18.3}$$

La igualdad de Parseval en la primera relación también vale; se escribió <= para enfatizar la cota. No es una cota puntual sublineal.

## L30. Arcos mayores: conservar el ahorro al integrar

En un arco sea $M=(\mu(q)/\varphi(q))v_X(\beta)$ y $E=S_X-M$. Se tiene $|v_X(\beta)|\ll\min(X,1/|\beta|)$ y $|E|\ll\sqrt{qX}L^2(1+X|\beta|)$. Sumando la contribución absoluta de $2ME$ sobre los arcos, la multiplicidad $\varphi(q)$ cancela el denominador de M. Con $t=X|\beta|$:

$$\sum_{q\le P}\sqrt{qX} L^2\int_0^{2P/q}\min(1,t^{-1})(1+t)dt\ll\sqrt X\,P^{3/2}L^2.$$

En el integrando se usa el valor 1 para $t=0$ del mínimo. La contribución de $E^2$ se acota por

$$\sum_{q\le P}\varphi(q)q L^4\int_0^{2P/q}(1+t)^2dt\ll P^3L^4\sum_{q\le P}q^{-1}\ll P^3L^5.$$

Con la elección de P, ambos son o(X): respectivamente $O(X/L^4)$ y $O(X/L^7)$. Tomar el máximo de E en todos los arcos antes de integrar habría perdido un factor P^{3/2}. Aquí el ahorro se obtiene sin suponer cancelación de las fases del error.

## L31. Completar el término principal uniformemente en N

La suma sobre a del término principal es el Ramanujan $c_q(N)=\sum_{(a,q)=1}e(-Na/q)$. Sólo q libres de cuadrados contribuyen, por $\mu(q)^2$. Su producto multiplicativo da $|c_q(N)|\le(q,N)$ para estos q. Defina

$$\mathfrak S(N)=\sum_{q\ge1}\frac{\mu(q)^2 c_q(N)}{\varphi(q)^2}=2C_{\rm tw}\prod_{p>2,p\mid N}\frac{p-1}{p-2}\quad (N\text{ par}).$$

La igualdad sigue de los factores locales $c_p(N)=p-1$ si p divide N y −1 si no. Para $N\asymp X$, la cola en q>P es $\ll_\epsilon \tau(N)P^{-1+\epsilon}$, ya que $\varphi(q)^{-2}\ll_\epsilon q^{-2+\epsilon}$ y $(q,N)\le\sum_{d\mid q,d\mid N}d$. En detalle, para cada divisor d de N se suma $d^{-1+\epsilon}\sum_{k>P/d}k^{-2+\epsilon}\ll P^{-1+\epsilon}$, tanto d<=P como d>P. Del mismo modo

$$\sum_{q\le P}\frac{\mu(q)^2|c_q(N)|q}{\varphi(q)^2}\ll_\epsilon \tau(N)P^\epsilon\log(2P).$$

Para extender cada integral en beta a toda la recta se pierde a lo sumo $O(qX/P)$ por integral de $|v_X|^2$ en la cola. Por las dos cotas anteriores y $\tau(N)\ll_\epsilon N^\epsilon$, la extensión de las integrales y de la serie cuesta $O_\epsilon(X^{1+\epsilon}P^{-1+\epsilon}\log(2P))=o(X)$, eligiendo por ejemplo $\epsilon=1/32$. No se utiliza la cota promedio de la serie para un N fijo. Por inversión de Fourier (v_X^2 integrable),

$$\int_{\mathbb R}v_X(\beta)^2e(-N\beta)d\beta=\ell_X(N):=|I_X\cap(N-I_X)|.$$

Por tanto, uniformemente en enteros $X\le N\le25X/24$,

$$R_I(N):=\sum_{p,r\in I_X,p+r=N}\log p\log r=\ell_X(N)\mathfrak S(N)+E_X(N)+o(X).\tag{18.4}$$

## P11. Una mejora lineal de la cota residual fuera de un conjunto excepcional

En ese intervalo $\ell_X(N)=7X/6-N\ge X/8$. Para pares, $\mathfrak S(N)\ge2C_{\rm tw}>1.3$ (sólo se necesita esta cota clásica). De (18.3) hay a lo sumo $O(X^{2/3}L^9)$ enteros con $|E_X(N)|>X/100$. Para todos los otros pares y X suficientemente grande, el error o(X) de (18.4) es <=X/100, y así $R_I(N)\ge X/8$; de hecho $1.3/8-2/100>1/8$.

Para p,r de I_X y p+r=N en el intervalo indicado, $p/N\in[2/5,7/12]$. El W de capítulo 10, $W(t)=(1-36(t-1/2)^2)^2$ dentro de su soporte, satisface $W(t)\ge(16/25)^2$. Por la fórmula de d de (16.1), $d(t)\ge W(t)\min(t,1-t)/12\ge256/18750=:d_*$ (pues $\min/\max\le1$). Uniformemente $d_N(p)\ge d_*/2$ para N grande, por L22. Por ello, para esos pares buenos,

$$R_c^{\rm p}(N)\ge (d_*/2)R_I(N)\ge\frac{d_*X}{16}\ge\frac{24d_*}{400}N=0.0008192\,N.\tag{18.5}$$

La misma cota vale para R_c y para G. Observe que el peso se refiere a p/N y que no se está promediando el entero N en esta deducción. Los errores de (17.3) son uniformes; además $D_N=D+o(1)$. Así, fuera del mismo conjunto excepcional y para X suficientemente grande,

$$\boxed{C_2^c(N)\ge-2DN+\frac{N}{2000}.}\tag{18.6}$$

El margen 1/2000=0.0005 deja holgura para absorber todos los o(N). Cubre también el objetivo O6 de v0.6 para esos pares, porque $1/2000>J/128$ y se puede usar (16.6) y (15.4), bajo RH implícita en GRH. Una cobertura por un número fijo de intervalos geométricos con razón 25/24 extiende el resultado a todos los pares de $[X,2X]$ excepto $O(X^{2/3}\log^9X)$ de ellos. Sumación diádica también da esa cota para las excepciones hasta X, cambiando la constante implícita y contando un rango finito inicial.

**Alcance:** ésta es una cota inferior con margen lineal para casi todos los pares, no para todos. La cantidad de excepciones permitida todavía crece con X. Las constantes y el umbral no se han hecho numéricamente efectivos. Los resultados clásicos de conjuntos excepcionales, incluso bajo GRH, pueden ser más fuertes que el exponente de este argumento. El resultado concreto de este repositorio es (18.6) con un peso central y margen explícitos. No es una nueva demostración de Goldbach.

## Auditoría de las hipótesis

La única entrada analítica fuerte en (18.2) es GRH uniforme para caracteres; no es consecuencia de RH ordinaria. El resto emplea aproximación de Dirichlet, ortogonalidad, Parseval, sumación parcial, estimaciones elementales de divisores y la serie singular clásica. No hay deducción de una cota uniforme de (18.3). Véase capítulo 19 para la obstrucción de fase y el problema de los pares restantes.
