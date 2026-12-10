# 25. Cotas parciales: diagonal de tipo II y semiprimos desequilibrados

Ronda 11, ciclos 80–83. Se estudian por separado la nueva suma de tipo II y la cola original. Los resultados parciales no se suman como si fueran componentes disjuntas de una sola identidad. No se demuestra la cota global.

## L49. Dispersión: la diagonal admite un ahorro de potencia

Particionamos (24.7) en intervalos diádicos de d y k, denotados I y J, incluidos los cortes U,V. Sean D y K las escalas de los intervalos, de modo que $d\asymp D$, $k\asymp K$. En cada bloque no vacío por el soporte, $DK\asymp N$, $D\gg U$, $K\gg V$. Los intervalos se recortan en los umbrales sin cambiar sus cotas superiores. Fijado k, sobre I definimos

$$h_k(d)=1_{(d,N)=1}w_N(1-dk/N)[a_p(N-dk)-b_N(k)],$$

entendiendo el peso como cero fuera de su soporte y la función prima como cero fuera del dominio de enteros positivos. En J se toman sólo $(k,N)=1$. Para el bloque $\mathcal B_{I,J}$, Cauchy–Schwarz da

$$|\mathcal B_{I,J}|^2\le \left(\sum_{d\in I}|\mu(d)|^2\right)\sum_{d\in I}\left|\sum_{k\in J}\beta_V(k)h_k(d)\right|^2\ll D(\Delta_{I,J}+\mathcal R_{I,J}),\tag{25.1}$$

$$\Delta_{I,J}=\sum_{k\in J}\beta_V(k)^2\sum_{d\in I}|h_k(d)|^2,$$

$$\mathcal R_{I,J}=\sum_{k\ne\ell\in J}\beta_V(k)\beta_V(\ell)\sum_{d\in I}h_k(d)h_\ell(d).\tag{25.2}$$

El último término puede tener ambos signos; sólo la suma de diagonal y términos cruzados es no negativa. Se mantienen los pesos exactos.

**Cota diagonal incondicional.** Para las elecciones de U,V de P17, $N/k\asymp D\gg N^{1/5}/(\log N)^B$, de modo que $\log(N/k)\gg\log N$. La desigualdad de Brun–Titchmarsh, para la clase reducida N módulo k, implica

$$\#\{d\in I:N-dk\text{ primo en }[N/4,3N/4]\}\le\pi(N;k,N)\ll\frac{N}{\varphi(k)\log(N/k)}\ll \frac{D k}{\varphi(k)\log N}.$$

Aquí la clase de N se toma módulo k y el símbolo $\pi(N;k,N)$ no cuenta todos los primos hasta N. Dado que $|a_p|\le\log N$, $\|w_N\|_\infty\ll_W1$ y $k/\varphi(k), b_N(k)\ll_\epsilon N^\epsilon$ con epsilon auxiliar, se obtiene $\sum_{d\in I}|h_k(d)|^2\ll_{W,\epsilon} D N^\epsilon$. Finalmente $\beta_V(k)\le\log k$ da

$$\boxed{\Delta_{I,J}\ll_{W,\epsilon}DK N^\epsilon.}\tag{25.3}$$

La contribución diagonal a la cota de $|\mathcal B_{I,J}|$ es a lo sumo $O_{W,\epsilon}(N^{1+\epsilon}/\sqrt K)$. Sumada sobre los $O(\log^2 N)$ bloques, es $O_{W,\epsilon}(N^{7/8+\epsilon})$ con el corte RH+BV de (24.9) y $O_{W,\epsilon}(N^{9/10+\epsilon})$ con el corte de (24.10). Se usan epsilons auxiliares para los logaritmos. No se atribuye esta cota al residuo completo.

## L50. Los factores locales de las parejas cruzadas no son independientes

Para k distinto de l, ambos coprimos con N, las formas $N-kd$ y $N-\ell d$ son lineales primitivas. Para cada primo p consideramos d uniforme módulo p, restringido a d distinto de cero si $p\mid N$ (la restricción de (24.7)). Denotemos por $s_k(p),s_\ell(p)$ las probabilidades locales de no divisibilidad de cada forma y por $s_{k,\ell}(p)$ la probabilidad conjunta. Las marginales son positivas. El cociente de probabilidad conjunta por producto de marginales es exactamente

$$\frac{s_{k,\ell}(p)}{s_k(p)s_\ell(p)}=\begin{cases}1,&p\mid N k\ell,\\p/(p-1),&p\nmid Nk\ell,\ p\mid(k-\ell),\\1-1/(p-1)^2,&p\nmid Nk\ell(k-\ell).\end{cases}\tag{25.4}$$

En efecto, si p divide N, ambos valores son no nulos en las clases permitidas. Si p no divide N pero divide al menos un coeficiente, la correspondiente forma es constante no nula. En los demás casos, las dos raíces son $N/k$ y $N/\ell$ módulo p; coinciden exactamente cuando p divide k−l. La última posibilidad no ocurre para p=2, ya que N es par. Multiplicando factores, obtenemos el cociente local

$$\mathcal L_N(k,\ell)=\prod_{p\nmid Nk\ell,\ p\mid(k-\ell)}\frac p{p-1}\prod_{p\nmid Nk\ell(k-\ell)}\left(1-\frac1{(p-1)^2}\right).\tag{25.5}$$

Es positivo y convergente para k≠l. Para k=l se ha utilizado la diagonal por separado. La identidad es únicamente local: no es una fórmula asintótica para dos primos simultáneos en un intervalo de d. No permite reemplazar el término cruzado (25.2) por cero. Incluso el modelo local sugiere correlaciones dependientes de los divisores de k−l. Cualquier método de dispersión debe conservarlas o justificar su cancelación al sumar con los pesos.

**Objetivo O9 (suficiente, abierto).** Para el corte de (24.9), una estimación uniforme, por ejemplo

$$\mathcal R_{I,J}\ll_{W,\sigma} DK^2 N^{-2\sigma}\qquad (0<\sigma<1/8)\tag{O9}$$

como cota superior firmada para cada bloque (no hace falta acotar su valor absoluto), implicaría por (25.1)–(25.3) que $\mathcal B=o(N)$ después de sumar los bloques. Es más fuerte que la cota unilateral de P17 y no se ha deducido de RH/GRH, Montgomery ni de la criba de cotas superiores. La versión análoga para (24.10) requiere $0<\sigma<1/10$. El método de Cauchy puede ser demasiado exigente por la pérdida del signo de Möbius; O9 es una ruta falsable y no una nueva conjetura establecida. En particular, un mayor ahorro en la diagonal no soluciona (25.2).

## L51. Cota inferior de una rama de la cola de divisores original

Volvemos, independientemente, a $T_Y$ de (22.1), con $Y=\lfloor N^{1/3}\rfloor$. Definimos la cola **por entero n**,

$$t_Y(n)=\sum_{d\mid n,\ d>Y}\mu(d)\log(n/d).$$

Sea $2\le L\le N^{1/4}$ y restrinjamos el sumatorio sobre n al conjunto de productos $n=pk$ con p primo, $p>Y$, $1\le k\le L$ y $n\in[N/4,3N/4]$. Como $p>Y>L$, este p es único y no divide a k. Todos los divisores de k están por debajo de Y y todos los divisores de n que contienen p están por encima de Y. Si k>1, la parte pequeña de la inversión de Möbius es

$$\sum_{d\mid k}\mu(d)\log(pk/d)=\log p\sum_{d\mid k}\mu(d)+\Lambda(k)=\Lambda(k).$$

Además $\Lambda(pk)=0$ pues p no divide k. Si k=1, el término pequeño es $\log p$ y la cola es cero. Por consiguiente, la contribución de toda esta rama a $T_Y$ es exactamente

$$T_Y^{\rm chico}(N;L)=-\sum_{2\le k\le L}\Lambda(k)\sum_{p>Y,\ p\text{ primo}}a_p(N-kp)w_N(1-kp/N)\le0.\tag{25.6}$$

El sumatorio interior es finito por el soporte. No se trata de restringir k en (23.3): hemos agrupado **todos** los divisores de cada n de la rama. Sólo sobreviven k que son potencias de primos, y si $a_p(N-kp)>0$ deben ser impares y coprimos con N (un divisor primo común menor que $N/4$ dividiría al primo). En la expresión $a_p$ el subíndice designa la función peso primo del proyecto; no es un parámetro que dependa del primo de sumación.

Para tales k, aplicamos la criba superior uniforme de dos formas lineales al par de formas $x$ y $N-kx$. Véase Kevin Ford, *Sieve Methods Lecture Notes*, teorema 2.5, pp. 19–20. Sus hipótesis se cumplen: primitividad, formas distintas, una raíz prohibida módulo un primo que divide kN y dos en los restantes; no hay obstrucción local porque 2 divide N. Su serie singular es $\mathfrak S(kN)$, que, al ser k una potencia de un primo impar, satisface $\mathfrak S(kN)\le2\mathfrak S(N)$. El teorema tiene constante dependiente sólo del número de formas, no de k o N. Con longitud $N/k$ y $\log(N/k)\ge(3/4)\log N$, el número de pares primos del sumatorio interior es $\ll \mathfrak S(N)N/(k\log^2 N)$. Multiplicamos por $\log N$ para el peso primo, y por la norma sup uniforme de $w_N$. De (25.6) obtenemos, incondicionalmente,

$$\boxed{0\ge T_Y^{\rm chico}(N;L)\ge -C_W\mathfrak S(N)N\frac{\log(2L)}{\log N}.}\tag{25.7}$$

Se usa $\sum_{k\le L}\Lambda(k)/k\ll\log(2L)$, que se deduce de Chebyshev. La constante $C_W$ puede escogerse independiente de L,N. No se está usando una asintótica para dos primos ni la conjetura de Hardy–Littlewood.

Si se considera sólo k con exponente al menos 2, la suma $\sum_{p,j\ge2}\log p/p^j=\sum_p\log p/(p(p-1))$ converge. Para esa subrama, (25.7) mejora a $O_W(N\mathfrak S(N)/\log N)$ en magnitud, incluso para L tan grande como $N^{1/4}$. En particular es $o(N)$: $\mathfrak S(N)\ll\log\log(3N)$ se deduce de Mertens para el producto de primos $p\le\log N$ y de $\sum_{p\mid N,p>\log N}1/p\ll1$ para el resto. La misma razón hace que (25.7) sea $o(N)$ si $L=(\log N)^A$ con A fijo.

## P18. Un presupuesto parcial de cancelación negativa

Como $D_N\to D>0$, se puede elegir una constante fija $0<\delta<1/4$ suficientemente pequeña en función de W y $C_W$ (por ejemplo, $C_W\delta<D/16$). Con $L=\lfloor N^\delta\rfloor$ y N suficientemente grande, (25.7) implica

$$\boxed{T_Y^{\rm chico}(N;L)\ge-\tfrac14 D_NN\mathfrak S(N).}\tag{25.8}$$

El umbral y el delta no se han evaluado numéricamente. Sea $T_Y^{\rm resto}=T_Y-T_Y^{\rm chico}$. Con la evaluación de P15 bajo GRH, queda

$$G(N)\ge \tfrac34D_NN\mathfrak S(N)+T_Y^{\rm resto}(N)-O_{W,\epsilon}(N^{5/6+\epsilon}).\tag{25.9}$$

Sería suficiente que el resto cumpliera $T_Y^{\rm resto}\ge -\tfrac12 D_NN\mathfrak S(N)$ uniformemente, por ejemplo. No se ha demostrado. La mejora (25.8) sí es una cota inferior de un bloque no trivial de la cola y evita que esta rama muy desequilibrada explique por sí sola toda la cancelación. Los valores de la cola asociados a los demás n no están acotados por (25.7). Las ramas (25.6) y (24.7) son reorganizaciones diferentes del mismo problema: no se acumulan sus supuestos ahorros.

En la identidad de Vaughan también se ve por qué desaparecen productos extremadamente desequilibrados: si n=pk, p primo mayor que k, y k<=min(U,V) con p>U, entonces para cualquier divisor d>U de n, d contiene p y el factor complementario es <=V, de modo que $\beta_V$ es cero. La evaluación de tipo I ya incorpora esa cancelación; no se resta (25.8) otra vez en (24.9).

La prioridad es ahora una cota con signo para (24.7) en la región balanceada, o directamente (25.9) para la cola restante. No se han eliminado las excepciones de P13. No se invoca Chen como si garantizara dos primos, ni una cota superior de criba como si diera una inferior. Goldbach permanece abierta.
