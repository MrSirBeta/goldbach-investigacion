# 20. Arcos mayores cuadráticos: reducción del conjunto excepcional

Ronda 09. Se refina el capítulo 18 conservando la covarianza exacta del capítulo 17. La entrada es **GRH para las funciones L de Dirichlet**, no Montgomery fuerte ni la conjetura de cocientes. El método de intervalos cortos, Gallagher, caracteres y arcos mayores es clásico; se adapta aquí al peso de solapamiento del proyecto. No se reivindica una mejora sobre los resultados conocidos de Goldbach. La ganancia es respecto a la estimación del propio capítulo 18.

## L35. Un intervalo corto controlado en media cuadrática

Escriba $a_p(n)=\log n$ si n es primo, y cero en otro caso. Para $q\le X$, un carácter $\chi\pmod q$, y $1\le h\le X/4$, sea

$$A_\chi(x,h)=\sum_{x<n\le x+h}(a_p(n)\chi(n)-\delta_\chi),$$

donde $\delta_\chi=1$ si el carácter es principal. Bajo GRH, uniformemente,

$$\boxed{\int_{X/4}^{X}|A_\chi(x,h)|^2dx\ll hX\log^2(2X).}\tag{20.1}$$

**Prueba de la entrada analítica.** Para el carácter primitivo inductor (incluido zeta para conductor 1), la fórmula explícita clásica, para x no entero, tiene la forma

$$\psi(x,\chi)=\delta_\chi x-\lim_{U\to\infty}\sum_{|\gamma|\le U}\frac{x^{1/2+i\gamma}}{1/2+i\gamma}+c_\chi+r_\chi(x).$$

El límite se toma simétricamente en altura en la forma usual de la fórmula explícita. El término constante en x se cancela en las diferencias. Los términos de ceros triviales y del posible cero trivial en 0 dan $r_\chi(x)=O(\log(2x))$ uniformemente para x>=2: son una posible contribución $-\log x$ y una serie geométrica integrada, con paridad dependiente del carácter. No se necesita estimar $c_\chi$. Los puntos de salto, de medida cero, no afectan la integral. Se usa también el conteo local clásico, con multiplicidades, de a lo sumo $O(\log(q(|t|+2)))$ ceros con altura en $[t,t+1]$. Véanse Davenport, *Multiplicative Number Theory*, y Montgomery–Vaughan, *Multiplicative Number Theory I*, capítulo 12.

Para cualquier conjunto finito J de ordinadas de altura absoluta <= V, $V\ge1$, y coeficientes complejos $c_\gamma$,

$$\int_{aX}^{bX}\left|\sum_{\gamma\in J}c_\gamma e^{i\gamma\log x}\right|^2dx\ll_{a,b} X\log(q(V+2))\sum_{\gamma\in J}|c_\gamma|^2,\tag{20.2}$$

con $0<a<b$ fijos. En efecto, con $u=\log(x/X)$, se mayoriza la integral por $X$ veces una integral en u con un peso suave no negativo, compacto, que domina $e^u$ sobre $[\log a,\log b]$. El núcleo de su transformada está acotado por $C(1+|\gamma-\eta|)^{-2}$. El conteo local y la suma de $(1+|k|)^{-2}$ sobre enteros dan una cota $O(\log(q(V+2)))$ para cada fila de la matriz de módulos. La desigualdad $2|c_\gamma c_\eta|\le |c_\gamma|^2+|c_\eta|^2$ demuestra (20.2). Las fases $X^{i\gamma}$ no cambian los módulos. No se exige simplicidad ni separación mínima de los ceros.

Ponga $T=X/h\ge4$. Para $|\gamma|\le T$, la diferencia de términos de la fórmula explícita se escribe como $\int_0^h (x+t)^{-1/2+i\gamma}dt$. Por (20.2), el conteo global $O(T\log(q(T+2)))$ y Minkowski, su norma L2 sobre $x\in[X/4,X]$ es $\ll h\sqrt{T}\log(q(T+2))\ll\sqrt{hX}\log(2X)$. Aquí $x+t\asymp X$ y multiplicar por $(x+t)^{-1/2}$ cuesta $O(X^{-1/2})$.

Para una banda $V<|\gamma|\le2V$ con $V\ge T$, la suma de los cuadrados de $1/(1/2+i\gamma)$ es $O(\log(q(V+2))/V)$. Por (20.2), cada una de las dos evaluaciones en x y x+h, multiplicada por la raíz cuadrada correspondiente, tiene norma L2 $\ll X\log(q(V+2))/\sqrt V$. La suma de estas normas sobre $V=2^jT$ es $O(X\log(q(T+2))/\sqrt T)$, nuevamente $O(\sqrt{hX}\log(2X))$. Esto justifica también la convergencia de las colas en L2; la fórmula explícita identifica el límite casi por doquier. La diferencia de los términos triviales cuesta $O(\sqrt X\log(2X))$ en norma, admisible para h>=1.

Falta retirar dos tipos de correcciones. Para cualquier sucesión no negativa $r_n$ con masa total M en $n\le2X$,

$$\int_{\mathbb R}\left(\sum_{x<n\le x+h}r_n\right)^2dx\le hM^2.\tag{20.3}$$

La suma es <=M, y su integral es exactamente hM. Para pasar a un carácter inducido, la masa de las potencias de primos que dividen q es $O(\omega(q)\log(2X))=O(\log^2(2X))$. Para pasar de Mangoldt a primos exclusivamente, L27 da masa $O(\sqrt X)$. En ambos casos se aplica (20.3) a los módulos de los términos eliminados, y se usa Minkowski. Sustituir la longitud h por el número de enteros del intervalo en el término principal cuesta a lo sumo 1. Se obtiene (20.1). Para $0\le h<1$ se dispone de la cota trivial $O(X\log^2(2X))$ porque en cada intervalo hay a lo sumo un entero. QED.

## L36. Estimación cuadrática en un arco corto por Plancherel

Fije una función real suave $w\in C_c^\infty((5/12,7/12))$, $0\le w\le1$, igual a 1 en $[17/40,23/40]$. Se puede elegir simétrica respecto a 1/2. Los extremos elegidos dejan espacio positivo para suavizar. Es un peso auxiliar fijo, distinto de W y de $w_N$ del capítulo 17. Sea $e(t)=e^{2\pi it}$,

$$S_\chi(\beta)=\sum_n a_p(n)\chi(n)w(n/X)e(n\beta),\qquad V_X(\beta)=\sum_n w(n/X)e(n\beta).$$

Para $1/X\le\xi\le1/2$, bajo GRH y $q\le X$,

$$\boxed{\int_{-\xi}^{\xi}|S_\chi(\beta)-\delta_\chi V_X(\beta)|^2d\beta\ll_w X\xi\log^2(2X).}\tag{20.4}$$

**Prueba.** Primero $4/X\le\xi\le1/2$; tome $h=1/(2\xi)\in[1,X/8]$. Defina $b_n=(a_p(n)\chi(n)-\delta_\chi)w(n/X)$ y $B_h(x)=\sum_{x<n\le x+h}b_n$. Sólo contribuyen $x\in[X/4,X]$, gracias al soporte del peso. Sumación parcial en cada intervalo da

$$B_h(x)=w((x+h)/X)A_\chi(x,h)-\frac1X\int_0^h w'((x+t)/X)A_\chi(x,t)dt.$$

Por (20.1), la cota trivial para t<1 y Minkowski, $\|B_h\|_2\ll_w\sqrt{Xh}\log(2X)$; el factor $h/X\le1/8$ no aumenta el orden. La transformada de $B_h$ es el producto de la serie finita de los $b_n$ y la transformada de un indicador de longitud h. Esta última tiene módulo $|\sin(\pi h\beta)/(\pi\beta)|\ge2h/\pi$ en $|\beta|\le1/(2h)$ (valor h en cero). Plancherel real demuestra (20.4). Para $1/X\le\xi<4/X$ se amplía el arco a $4/X$, a coste de un factor a lo sumo 4. QED. Es la forma de la desigualdad de Gallagher que necesitamos, con la prueba incluida.

Ponga también $v_X(\beta)=\int_\mathbb R w(u/X)e(\beta u)du$. Por Poisson y la caída rápida de la transformada de w, $V_X(\beta)-v_X(\beta)=O_{w,A}(X^{-A})$ uniformemente para $|\beta|\le1/2$, para cada A fijo. Por tanto (20.4) se conserva con $v_X$.

## L37. Promedio simultáneo en los numeradores de un arco

Sea $L=\log(2X)$, $P=X^{1/2}/L^2$, y sean los arcos mayores $\mathfrak M$ del capítulo 18 con $q\le P$, $(a,q)=1$, $|\beta|\le\xi_q=2P/(qX)$. Se consideran en el toro, de forma disjunta para X grande porque $4P^2<X$. Defina $S_X(\alpha)=\sum_n a_p(n)w(n/X)e(n\alpha)$.

En cada arco escriba $M(a/q+\beta)=(\mu(q)/\varphi(q))v_X(\beta)$ y $E=S_X-M$. La expansión en caracteres de la función $e(an/q)$ sobre unidades usa

$$c_\chi(a)=\sum_{r\in(\mathbb Z/q)^\times}e(ar/q)\overline{\chi(r)}=\chi(a)c_\chi(1).$$

El coeficiente principal es $\mu(q)$. Para todo carácter, incluso no primitivo, $|c_\chi(1)|^2\le q$: por Parseval sobre **todos** los residuos aditivos a, $\sum_{a\bmod q}|c_\chi(a)|^2=q\varphi(q)$, y los $\varphi(q)$ numeradores reducidos tienen el mismo módulo. Así no se invoca una fórmula de Gauss reservada a caracteres primitivos.

Escriba $r_\chi(\beta)=S_\chi(\beta)-\delta_\chi v_X(\beta)$. Por ortogonalidad sobre los numeradores reducidos,

$$\sum_{(a,q)=1}\left|\frac1{\varphi(q)}\sum_\chi c_\chi(a)r_\chi(\beta)\right|^2=\frac1{\varphi(q)}\sum_\chi |c_\chi(1)|^2|r_\chi(\beta)|^2.\tag{20.5}$$

Los primos no coprimos con q tienen masa a lo sumo $\log q$ y se añaden al error. Por (20.4) y $1/X\le\xi_q\le1/2$, la integral del lado derecho es $\ll_w qX\xi_q L^2\ll_w PL^2$. La integral del cuadrado de la corrección no coprima, sumada en a, es $O(\varphi(q)\xi_q L^2)$. Sumando en q y usando $(a+b)^2\le2(a^2+b^2)$,

$$\boxed{\int_{\mathfrak M}|E|^2\ll_w P^2L^2.}\tag{20.6}$$

Esta cota mejora el coste $O(P^3 L^5)$ de la estimación anterior (18.2) aplicada directamente. La diferencia es que se integran los cuadrados antes de sumar en q y se aprovecha la ortogonalidad exacta en a.

Por Plancherel continuo, $\int_{\mathbb R}|v_X|^2\ll_w X$. Por ello

$$\int_{\mathfrak M}|M|^2\ll_w X\sum_{q\le P}\frac1{\varphi(q)}\ll_w X\log(2P).$$

La última cota se obtiene de $q/\varphi(q)=\sum_{d\mid q}\mu(d)^2/\varphi(d)$ y la convergencia de $\sum_d1/(d\varphi(d))$ (basta $\varphi(d)\ge\sqrt{d/2}$). Cauchy–Schwarz global, sin descartar antes la ortogonalidad, da uniformemente en N:

$$\left|\int_{\mathfrak M}(S_X^2-M^2)e(-N\alpha)d\alpha\right|\ll_w P\sqrt X L^{3/2}+P^2L^2\ll_w X/\sqrt L=o(X).\tag{20.7}$$

Se trata de control de los arcos mayores; no es una cota de fase para los menores.

## L38. Arcos menores con denominadores hasta casi raíz cuadrada

Por GRH, sumación parcial y la expansión en caracteres como en (18.2), ahora con el peso w,

$$S_X(a/q+\beta)=\frac{\mu(q)}{\varphi(q)}v_X(\beta)+O_w(\sqrt{qX}L^2(1+X|\beta|))$$

uniformemente para $q\le X$, $(a,q)=1$, $|\beta|\le1/2$. Aquí la estimación puntual de PNT es $\theta(u,\chi)=\delta_\chi u+O(\sqrt X L^2)$ para $u\asymp X$. La corrección de primos divisores de q es $O(L)$, absorbida. El peso suave permite reemplazar el principal discreto por el continuo como en L36. Los coeficientes de expansión tienen norma L1 dividida por $\varphi(q)$ a lo sumo $\sqrt{\varphi(q)}$, por Parseval sobre los residuos reducidos.

Para cada $\alpha\in\mathfrak m=\mathbb R/\mathbb Z\setminus\mathfrak M$, Dirichlet da un a/q reducido con $P<q\le\lfloor X/P\rfloor$ y $|\beta|\le2P/(qX)$; de otra manera el punto estaría en un arco mayor. Por tanto $X|\beta|\le2$ y, usando $\varphi(q)\ge\sqrt{q/2}$,

$$\sup_{\mathfrak m}|S_X|\ll_w XP^{-1/2}L^2.$$

Defina $E_X(N)=\int_{\mathfrak m}S_X(\alpha)^2e(-N\alpha)d\alpha$ (real por simetría). Parseval y $\int_0^1|S_X|^2\ll_w XL$ dan

$$\boxed{\sum_{N\in\mathbb Z}|E_X(N)|^2\ll_w X^3P^{-1}L^5=X^{5/2}L^7.}\tag{20.8}$$

No se deduce una cota puntual o(X) de (20.8).

## P13. Mejora de la estimación excepcional para la covarianza exacta

El término principal de (20.7) se completa como en L31: por integración por partes $|v_X(\beta)|\ll_w\min(X,|\beta|^{-1})$, y la serie singular converge absolutamente. Al sumar en a se obtienen los Ramanujan $c_q(N)$ y sólo q libres de cuadrados. Para $N\asymp X$ la cola en q>P se acota por $O_\epsilon(\tau(N)P^{-1+\epsilon})$ y la extensión de las integrales en beta cuesta $O_{w,\epsilon}(X\tau(N)P^{-1+\epsilon}\log(2P))$. Ambas pérdidas en la contribución principal son o(X), usando $\tau(N)\ll_\epsilon N^\epsilon$ con epsilon pequeño fijo. La demostración detallada de estas dos sumas figura en el capítulo 18 y no depende de que el peso sea un indicador. En consecuencia,

$$R_w(N):=\sum_{p+r=N}\log p\log r\,w(p/X)w(r/X)=\mathfrak S(N)J_X(N)+E_X(N)+o_w(X),\tag{20.9}$$

uniformemente para $X\le N\le25X/24$, donde $J_X(N)=\int w(u/X)w((N-u)/X)du$. Por la meseta del peso auxiliar, $J_X(N)\ge(23/20-25/24)X=13X/120$. Para N par, $\mathfrak S(N)\ge2C_{\rm tw}>1$; esta cota elemental sigue incluso de comparar el producto de los primos impares con el producto telescópico $\prod_{k=2}^\infty(1-k^{-2})=1/2$.

Por (20.8) a lo sumo $O_w(X^{1/2}L^7)$ enteros satisfacen $|E_X(N)|>X/400$. Para X suficientemente grande la pérdida uniforme o(X) en (20.9) es <=X/400. Para cada par restante, $R_w(N)\ge(13/120-1/200)X>X/10$.

Si $w(p/X)w(r/X)>0$ y $p+r=N$, entonces $p/N\in[2/5,7/12]$. Por L22 y el argumento de P11, $d_N(p)\ge d_*/2$ para N grande, con $d_*=256/18750$. Como $w\le1$, se obtiene

$$R_c^{\rm p}(N)\ge(d_*/2)R_w(N)\ge(d_*/20)X\ge0.00065536N.$$

Por (17.3) y $R_c\ge R_c^{\rm p}$, se concluye

$$\boxed{C_2^c(N)+2D_N N\ge N/2000} \tag{20.10}$$

para todos los pares de $[X,25X/24]$ salvo $O_w(X^{1/2}\log^7 X)$, para X suficientemente grande bajo GRH. También se conserva $C_2^c(N)+2DN\ge N/2000$ para X suficientemente grande porque $D_N-D=o(1)$ y hay holgura en el coeficiente 0.00065536. Una cobertura por un número fijo de intervalos con razón 25/24 extiende (20.10) a $[X,2X]$. Las constantes implícitas dependen del peso fijo y las constantes de los teoremas clásicos utilizados. No se han hecho explícitas numéricamente.

### Alcance de P13

- Frente a la versión 0.8, el exponente del conjunto excepcional de **nuestro margen con peso central** baja de 2/3 a 1/2 (con logaritmos). No es un récord frente a los resultados clásicos de Goldbach bajo GRH.
- Se conserva el peso exacto $D_N$ en (20.10), así que se satisface O7 para esos N, para cualquier delta fijo entre 0 y 1/2 y N grande.
- Esta deducción no elimina una excepción aislada, ni verifica O7 uniformemente para todos los pares. La estimación necesaria para ese paso debe controlar las fases de los arcos menores o aportar información distinta.
- Languasco–Perelli (1996, DOI 10.1112/S0025579300011827) ya relacionaron una hipótesis de correlación conjunta de ceros de Dirichlet con conjuntos excepcionales muy pequeños. No se asume aquí esa hipótesis ni se transfiere su teorema sin adaptar los pesos. Véase también la revisión de Bhowmik–Grimmelt (2026, DOI 10.1007/s10476-026-00191-z) para el contexto de los conjuntos excepcionales.
