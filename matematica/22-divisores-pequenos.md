# 22. Evaluación uniforme de divisores pequeños: recuperar toda la serie singular

Ronda 10, ciclos 69–72. Se conserva la ruta espectral y el objetivo O7 del capítulo 17; se añade una ruta aritmética complementaria para controlar las posibles excepciones. No se supone Hardy–Littlewood, Montgomery fuerte ni la conjetura de cocientes. La evaluación con ahorro de potencia usa GRH; una variante con Bombieri–Vinogradov sólo necesita RH ordinaria. Las técnicas de inversión de Möbius, sumación parcial y productos de Euler son clásicas; no se reivindica originalidad.

## L41. Descomposición exacta con un solo factor primo

Para un N par grande, sea $a_p(m)=\log m$ si m es primo y 0 en otro caso. Usamos el peso exacto $w_N(t)=d_N(Nt)$ de los capítulos 16–17, con $D_N=\int_0^1w_N(t)dt\to D>0$. Es simétrico, no negativo, soportado dentro de $[1/4,3/4]$ para N grande y satisface $\|w_N\|_\infty+\operatorname{Var}(w_N)\ll_W1$ por L25. No se reemplazará $w_N$ por su límite en la prueba. Definimos

$$R_\star(N)=\sum_{1\le m<N} a_p(m)\Lambda(N-m)w_N(m/N).$$

De L27 y la estimación de Chebyshev, $0\le R_\star(N)-R_c^{\rm p}(N)\ll_W\sqrt N\log N$, y $R_c^{\rm p}(N)\le G(N)$ por (13.4). Análogamente, $0\le R_c(N)-R_\star(N)\ll_W\sqrt N\log N$.

La identidad elemental $\Lambda(n)=\sum_{d\mid n}\mu(d)\log(n/d)$ se deduce de $\log n=\sum_{d\mid n}\Lambda(d)$ por inversión de Möbius. Sea $2\le Y<N/4$ un real. Definimos

$$P_Y(N)=\sum_{d\le Y}\mu(d)\sum_{\substack{m<N\\m\equiv N\pmod d}}a_p(m)w_N(m/N)\log((N-m)/d),$$

$$T_Y(N)=\sum_{\substack{d>Y,\ k\ge2\\dk<N}}\mu(d)\log k\ a_p(N-dk)w_N(1-dk/N).$$

Los términos con k=1 valen cero. La expansión es una suma finita exacta:

$$\boxed{R_\star(N)=P_Y(N)+T_Y(N).}\tag{22.1}$$

Para los m primos en el soporte, m>=N/4>Y. Por tanto, si $d\le Y$ y $(d,N)>1$, no puede aparecer ningún m primo congruente con N módulo d: cualquier divisor común primo dividiría m y sería <=d<m. Así la suma exterior de $P_Y$ sólo utiliza $(d,N)=1$, incluso cuando m divide N. El caso d=1 se incluye con $\varphi(1)=1$.

## L42. Dos sumas de Möbius con límite explícito y uniforme en N

Para N par definimos

$$A_N(y)=\sum_{\substack{d\le y\\(d,N)=1}}\frac{\mu(d)}{\varphi(d)},\qquad B_N(y)=\sum_{\substack{d\le y\\(d,N)=1}}\frac{\mu(d)\log d}{\varphi(d)}.$$

El símbolo $B_N(y)$ de este capítulo no es la masa de una ventana de capítulos anteriores. Bajo RH, para todo $0<\epsilon<1/4$, uniformemente para N par e y>=2,

$$A_N(y)\ll_\epsilon N^\epsilon y^{-1/2+\epsilon},\qquad B_N(y)=-\mathfrak S(N)+O_\epsilon(N^\epsilon y^{-1/2+\epsilon}\log(2y)).\tag{22.2}$$

Aquí $\mathfrak S(N)=2C_{\rm tw}\prod_{p\mid N,\ p>2}(p-1)/(p-2)$. La prueba incluye la dependencia en N: no se aplica un resultado para N fijo sin uniformidad.

**Prueba.** Para $\Re s>0$ consideramos el producto absolutamente convergente

$$F_N(s)=\sum_{(d,N)=1}\frac{\mu(d)}{\varphi(d)d^s}=\prod_{p\nmid N}(1-p^{-s}/(p-1))=\frac{H_N(s)}{\zeta(1+s)},$$

$$H_N(s)=\prod_{p\mid N}(1-p^{-1-s})^{-1}\prod_{p\nmid N}\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}}.$$

Escribimos $H_N(s)=\sum_{r\ge1}h_N(r)r^{-s}$. Los coeficientes son multiplicativos; para j>=1,

$$h_N(p^j)=\begin{cases}p^{-j}&p\mid N,\\-p^{-j}/(p-1)&p\nmid N.\end{cases}$$

En particular, para $\sigma=-1/2+\epsilon$,

$$\sum_{r\ge1}|h_N(r)|r^{-\sigma}\ll_\epsilon\prod_{p\mid N}(1-p^{-1/2-\epsilon})^{-1}\ll_\epsilon N^\epsilon.\tag{22.3}$$

El producto de los primos que no dividen N se acota por una constante absoluta dependiente de epsilon: sus factores son $1+O(p^{-3/2-\epsilon})$. Para la última desigualdad, para p suficientemente grande según epsilon, $(1-p^{-1/2-\epsilon})^{-1}\le p^\epsilon$; los primos pequeños se absorben en la constante y $\prod_{p\mid N}p\le N$.

La consecuencia clásica de RH $M(x)=\sum_{n\le x}\mu(n)=O_\epsilon(x^{1/2+\epsilon})$ da por sumación parcial $U(x)=\sum_{n\le x}\mu(n)/n=O_\epsilon(x^{-1/2+\epsilon})$. El límite de U es cero: la serie converge por sumación parcial y su valor es el límite de $1/\zeta(1+s)$ cuando s tiende a cero por la derecha. La identidad de coeficientes $1_{(d,N)=1}\mu(d)/\varphi(d)=(h_N*(\mu/\operatorname{id}))(d)$, con $\operatorname{id}(n)=n$, proporciona

$$|A_N(y)|=\left|\sum_{r\le y}h_N(r)U(y/r)\right|\ll_\epsilon y^{-1/2+\epsilon}\sum_{r\le y}|h_N(r)|r^{1/2-\epsilon}\ll_\epsilon N^\epsilon y^{-1/2+\epsilon}.$$

Así, para cada N, la serie de $F_N$ converge también con una derivada cerca de s=0 (sumación parcial con la cota de A; por ejemplo $\Re s>-1/2+\epsilon$). Como $1/\zeta(1+s)=s+O(s^2)$,

$$F_N(0)=0,\qquad F'_N(0)=H_N(0)=\prod_{p\mid N}(1-1/p)^{-1}\prod_{p\nmid N}\left(1-\frac1{(p-1)^2}\right)=\mathfrak S(N).$$

La igualdad de la última expresión con la serie singular usa que 2 divide N. Para p impar que divide N, el cociente de su factor por $1-1/(p-1)^2$ es $(p-1)/(p-2)$. Obsérvese el signo: $F'_N(0)=-\sum_{(d,N)=1}\mu(d)\log d/\varphi(d)$. Sumación parcial de la cola usando $A_N(y)$ y su límite cero da la segunda cota de (22.2). Esto prueba ambas uniformemente. QED.

## L43. Evaluación puntual bajo GRH

Sea $L_N=\int_0^1 w_N(t)\log(1-t)dt$, acotado uniformemente por el soporte y L25. Bajo GRH se obtiene, para $2\le Y<N/4$,

$$\boxed{P_Y(N)=D_NN\mathfrak S(N)+O_{W,\epsilon}\left(N^{1+\epsilon}Y^{-1/2+\epsilon}\log(2N)+Y\sqrt N\log^3(2N)\right).}\tag{22.4}$$

**Prueba.** Para $d\le Y$ y $(N,d)=1$ usamos la estimación clásica bajo GRH

$$\theta(x;d,N)=\frac{x}{\varphi(d)}+O(\sqrt N\log^2(2N)),\qquad 2\le x\le N.$$

Aquí $\theta$ sólo cuenta primos, y el error uniforme se deduce de la fórmula explícita para los caracteres y la retirada de las potencias. Para d=1 se usa RH; para d>x se puede restringir al intervalo central x>=N/4>d, que es todo lo necesario. La función $x\mapsto w_N(x/N)\log((N-x)/d)$, extendida por cero fuera del soporte, tiene norma sup y variación $O_W(\log(2N))$: se usa L25 y $N-x\asymp N$ allí. Por sumación parcial, su suma sobre primos de la clase N es

$$\frac{N}{\varphi(d)}\big[D_N\log(N/d)+L_N\big]+O_W(\sqrt N\log^3(2N)).$$

Se suma con los signos $\mu(d)$, sin atribuirles cancelación en los errores de progresión. Así

$$P_Y(N)=N\{(D_N\log N+L_N)A_N(Y)-D_NB_N(Y)\}+O_W(Y\sqrt N\log^3(2N)).\tag{22.5}$$

Sustituir (22.2) prueba (22.4). El término principal tiene signo positivo y contiene la serie singular **completa**, no sólo el factor de paridad ni un producto truncado. QED.

## P15. Elección de corte y reducción del problema

Tomando $Y=\lfloor N^{1/3}\rfloor$, la igualdad de potencias $1-\frac12(1/3)=\frac12+1/3=5/6$ equilibra los dos errores de (22.4). Para cualquier $\epsilon>0$, aplicando (22.4) con un epsilon auxiliar menor y absorbiendo logaritmos, se concluye, uniformemente para N par bajo GRH,

$$\boxed{P_Y(N)=D_N N\mathfrak S(N)+O_{W,\epsilon}(N^{5/6+\epsilon}).}\tag{22.6}$$

Esto no es una asintótica para $R_c$ ni para Goldbach: queda $T_Y$. Usando (22.1) y L27,

$$G(N)\ge D_N N\mathfrak S(N)+T_Y(N)-O_{W,\epsilon}(N^{5/6+\epsilon}).\tag{22.7}$$

Además, por (17.3), existe una relación asintótica, no sólo una desigualdad, con la variable de la ronda 09:

$$C_2^c(N)+2D_NN=D_N N\mathfrak S(N)+T_Y(N)+O_{W,\epsilon}(N^{5/6+\epsilon}).\tag{22.8}$$

Esto localiza en los divisores grandes la posible cancelación de la contribución principal. No se ha demostrado una mejora estricta uniforme de la cota inferior de la covarianza. El error $N^{5/6+\epsilon}$ es mayor que el error determinista de (17.3); esta ruta proporciona estructura aritmética, no un reemplazo numéricamente más fuerte de O7. Se mantiene la ruta de arcos mayores y el conjunto excepcional de P13 sin cambios.
