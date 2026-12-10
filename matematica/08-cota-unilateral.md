# 8. Ronda 04: cota unilateral, Montgomery y cocientes de Dirichlet

Fecha: 09-12-2026. Se retoma O1, ecuacion (5.4). Notacion de capitulos 1 y 5; `C_tw` es la constante de primos gemelos. No se presenta una prueba a partir de RH, GRH y Montgomery solamente. Se obtienen una cota promediada con Montgomery y una implicacion puntual bajo una hipotesis adicional de la literatura.

## 8.1. Especializacion verificable

Fijamos q=2 y W en C_c^1((0,1)), simetrica, 0<=W<=1, no nula. Es posible fijar W(t)=[max(0,1-36(t-1/2)^2)]^2, cuyo soporte es [1/3,2/3] y cuya integral I es 8/45. No se exige soporte estrictamente interior de (1/3,2/3) en L3, solo en (0,1); este peso es cero en los extremos 1/3 y 2/3. Sea r(n)=1_{n impar}(Lambda(n)-2), extendida por cero para n<=0. Para N par,

$$C(N)=\sum_{m=1}^{N-1} W(m/N)r(m)r(N-m).$$

La identidad de L3, ahora con $\mathfrak S_2(N)=2$, da

$$R_{2,W}(N)=2IN+C(N)+O_W(\sqrt N\log^2 N),\tag{8.1}$$

donde R_{2,W} cuenta pares de potencias primas impares ponderadas. Para q=2, RH ordinaria basta: la diferencia respecto de psi es la contribucion de potencias de 2, O(log N), y b_2=2 en los impares. Este argumento permite evitar GRH en (8.1); GRH se mantiene en la ruta de cocientes. Explicitamente, la suma de W sobre impares es NI/2+O_W(1), y la suma ponderada de r sobre impares es O_W(sqrt(N)log^2 N) por suma parcial de la cota acumulada de RH.

Meta (5.4) con q=2:

$$C(N)\ge -(2C_{tw}I-c)N\quad(c>0).\tag{8.2}$$

## 8.2. Lema 5: control promediado bajo RH y Montgomery fuerte

Sean X,H enteros pares positivos, X grande, $X^\epsilon\le H\le X^{1-\epsilon}$ para epsilon fijo entre 0 y 1/2. Asumimos RH y la forma fuerte de la conjetura de correlacion de Montgomery que, por Goldston--Montgomery, implica

$$J(Y,H)=\int_1^Y(\psi(x+H)-\psi(x)-H)^2dx\ll_\epsilon HY\log(Y/H)$$

para longitudes polinomiales en Y, alejadas de las escalas 1 y Y. Al sustituir Y=2X, se puede reducir epsilon para mantener el rango. Entonces

$$\left|\frac{2}{H}\sum_{j=1}^{H/2} C(X+2j)\right|\ll_{W,\epsilon}\frac{X\log X}{\sqrt H}+H\log X.\tag{8.3}$$

**Demostracion.** La cota $\sum_{m\le2X}r(m)^2\ll X\log X$ se sigue de $\Lambda(m)^2\le(\log(2X))\Lambda(m)$ y la cota de Chebyshev para psi. Para $X<N\le X+H$, la diferencia $|W(m/N)-W(m/X)|\ll_W H/X$ cuando $1\le m<N$, por Lipschitz (extender W por cero fuera de (0,1)). Cauchy--Schwarz muestra que reemplazar W(m/N) por W(m/X) modifica C(N) en O_W(H log X). El error total al sumar es O_W(H^2 log X).

Con W(m/X) fijo y n=X-m, intercambiamos sumas finitas. Para m impar, los N=X+2j generan exactamente todos los n impares en (X-m,X-m+H]; para m par r(m)=0. Por tanto la suma con peso congelado es

$$\sum_m W(m/X)r(m)\sum_{X-m<k\le X-m+H}r(k).\tag{8.4}$$

El soporte garantiza $1\le X-m<X$ cuando X es suficientemente grande. Como H es par,

$$\sum_{x<k\le x+H}r(k)=\psi(x+H)-\psi(x)-H-\sum_{x<2^j\le x+H}\log 2$$

para x entero, j>=1. El ultimo termino es O(log X) uniformemente para 1<=x<=X. El cuadrado de la primera discrepancia, sumado sobre x enteros 1<=x<X, es como maximo J(2X,H): para H entero, la discrepancia es constante en cada intervalo [x,x+1). De aqui

$$\sum_{m:W(m/X)\ne0}\left|\sum_{X-m<k\le X-m+H}r(k)\right|^2\ll HX\log(2X/H)+X\log^2 X\ll_\epsilon HX\log X.$$

Aplicar Cauchy--Schwarz a (8.4), usar la cota de energia de r y dividir por H/2. El resultado es (8.3). QED.

**Consecuencia.** Para H del orden de X^delta, 0<delta<1 fijo, el promedio es o(X), uniformemente en X par. Por (8.1), el promedio de R_{2,W}(N) es 2IX+o(X); tras eliminar potencias primas, en cada intervalo de esta longitud existe un N par con una representacion ponderada positiva para X grande. No se ha controlado C(N) individualmente. Un promedio con signo permite errores negativos de orden X en un punto y no elimina todas las excepciones. Este resultado no se reivindica como nuevo; es una aplicacion de un teorema clasico a nuestra covarianza.

## 8.3. Precedente directo: Gou--Wang--Xu

Preprint *Landau's problems through ratios of L-functions*, Haozhe Gou, Victor Y. Wang y Max Wenqiang Xu, 13-11-2026, arXiv:2611.18825. Fuente: https://arxiv.org/abs/2611.18825 . Se consultaron hipotesis 1.1, teorema 1.1 y las ecuaciones (3.3), (3.12), (3.18), (3.24); no se ha auditado de forma independiente todo el manuscrito.

Bajo GRH y RC_D(omega_D), con ahorro fijo omega_D>0 y uniformidad para todos los conductores primitivos (tambien compuestos) y los desplazamientos complejos especificados en su hipotesis 1.1, los autores deducen una asintotica puntual de Goldbach con ahorro de potencia. Para nuestra meta es suficiente la version ponderada de su ecuacion (3.18). Para f,g continuas con soporte compacto en (0,1), esta da

$$\sum_{m+n=N}\Lambda(m)\Lambda(n)f(m/N)g(n/N)=N\mathfrak S(N)\int_0^1 f(t)g(1-t)dt+o_{f,g}(N\mathfrak S(N)).\tag{8.5}$$

En (3.18) se empieza con multiplos de N; el soporte aisla m+n=N. La hipotesis de cocientes NO se ha deducido de Montgomery. El error de (8.5) es relativo a N S(N); no es licito convertirlo en o(N) uniformemente, pues S(N) puede crecer. El teorema 1.1 para el peso no suavizado tiene un ahorro de potencia, pero ello no autoriza extrapolar ese mismo error a un W compacto arbitrario.

## 8.4. Proposicion P3: demostracion condicional de (5.4)

**Supuestos:** GRH de Dirichlet y RC_D(omega_D) de Gou--Wang--Xu, en su alcance original. Para todo W fijo como en 8.1 y todo N par suficientemente grande,

$$\boxed{C_{2,W}(N)\ge -(2C_{tw}-1/2)IN.}\tag{8.6}$$

**Demostracion.** En (8.5), fijar $f=g=\sqrt W$, continuas, no negativas y de soporte compacto; por simetria, su producto reflejado es W e integral I. Excluir las potencias de 2 elimina a lo sumo O(log N) indices m o N-m, cada uno con peso <= log^2 N. La perdida O(log^3 N) es o(N). Por (8.1), existe una sucesion epsilon_N>=0 que tiende a 0 a lo largo de todos los N pares, tal que

$$\frac{C_{2,W}(N)}{NI}\ge (1-\epsilon_N)\mathfrak S(N)-2-o(1).\tag{8.7}$$

El I>0 fijo permite absorber el error relativo de (8.5). Para N par, S(N)>=2 C_tw, por lo cual

$$\liminf_{N\to\infty,\ 2\mid N}\frac{C_{2,W}(N)}{NI}\ge 2C_{tw}-2.$$

Ahora $C_{tw}=\prod_{p>2}(1-(p-1)^{-2})\ge\prod_{k\ge1}(1-(2k)^{-2})=2/\pi>5/8$ por el producto de Wallis; la desigualdad se obtiene al incluir todos los enteros pares en vez de solo p-1. Por tanto $2C_{tw}-2>-(2C_{tw}-1/2)$ (equivalente a $4C_{tw}>5/2$). El margen positivo y la definicion de liminf dan (8.6) para todos los N pares suficientemente grandes. QED.

En (5.4) podemos escoger c=I/2, o c=4/45 para el W explicito. Eliminar las potencias primas, mediante L1, permite aplicar (5.3) y concluir $G(N)\ge (I/2)N-O_W(\sqrt N\log^2 N)>0$ eventualmente. Es una transferencia del resultado condicional de Gou--Wang--Xu, NO una demostracion independiente de Goldbach ni una prueba de RC_D. El umbral no se ha hecho efectivo.

## 8.5. Extension: reducir arbitrariamente la covarianza negativa esperada

Bajo las mismas hipotesis adicionales, sea z>=3 entero fijo, q=producto de los primos <=z, $P_z=\prod_{p>z}(1-(p-1)^{-2})$ y $M_z=\prod_{p\le z}(1-1/p)^{-1}$. Entonces S(N)>=P_z S_q(N) y S_q(N)<=M_z, por inspeccion de los factores locales. Como q fijo, excluir potencias de primos divisores de q cuesta O_q(log^3 N). Repitiendo el paso (8.7) con L3,

$$\liminf_{N\to\infty,\ 2\mid N}\frac{C_{q,W}(N)}{NI}\ge -(1-P_z)M_z.\tag{8.8}$$

Justificacion: para epsilon_N<1, (1-epsilon_N)S(N)-S_q(N)>=(P_z(1-epsilon_N)-1)S_q(N), y el ultimo coeficiente es no positivo, de modo que se acota por (P_z(1-epsilon_N)-1)M_z. Ademas $1-P_z\le\sum_{n\ge z}n^{-2}\le1/(z-1)$ y M_z=O(log z) por Mertens. Asi, para cualquier tolerancia kappa>0 puede fijarse z suficientemente grande y obtener $C_{q,W}(N)\ge-\kappa IN$ para todos los pares suficientemente grandes, siempre bajo RC_D y GRH. No se permite hacer crecer z con N sin uniformidad adicional. Es una interpretacion en nuestra notacion del resultado ponderado, no una cota incondicional.

## 8.6. Que estimacion analitica conviene atacar ahora

Los cocientes 2/2 permiten recuperar los productos de derivadas logaritmicas mediante derivacion en los desplazamientos del numerador. Para un caracter primitivo,

$$\partial_u\partial_v\left.\frac{L(s+u,\chi)L(t+v,\bar\chi)}{L(s,\chi)L(t,\bar\chi)}\right|_{u=v=0}=\frac{L'}{L}(s,\chi)\frac{L'}{L}(t,\bar\chi).$$

La fase de paridad $\chi(-1)$ es esencial. Para un conductor d, denote por R_e(s,t;u,v) la suma de esos cocientes sobre caracteres primitivos de paridad e, y por R=R_0+R_1. La ecuacion funcional en los numeradores da una segunda suma $R^\vee=h_0R_0+h_1R_1$ con factores gamma dependientes de la paridad (las root numbers conjugadas se cancelan). Si $h_0\ne h_1$, entonces

$$R_0-R_1=\frac{2R^\vee-(h_0+h_1)R}{h_0-h_1}.\tag{8.9}$$

Es la extraccion de paridad de (3.3) del preprint. La division es delicada: a alturas opuestas, los coeficientes pueden crecer exponencialmente. El articulo usa pesos racionales con transformadas de Mellin de tipo gamma y, para el conteo exacto no suavizado, un detector del entero N. No basta aplicar un bound de Montgomery a cada factor por separado.

**Objetivo O4 (reformulado, no probado):** para la suma primitiva firmada de derivadas logaritmicas y el termino principal de la ecuacion (3.10), establecer el control integrado de su diferencia exigido en (3.12), para los pesos racionales f,g de (3.5), o solo para una familia finita suficiente para una aproximacion inferior con margen positivo. En la notacion del articulo, la estimacion requerida es O(d^{1-omega+epsilon}) tras integrar el error contra el modulo de la transformada doble de Mellin sobre Re s=Re t=1/2+eta, con omega>2eta>0. Se requiere uniformidad sobre conductores, incluyendo los divisores de cada N. Este objetivo apunta a una estimacion con informacion de fase, no a una cota de toda la norma del operador. No se ha demostrado que sea estrictamente mas debil que Goldbach ni que se deduzca de RH+GRH+Montgomery; en particular, no debe presentarse como una hipotesis ya establecida.

El resultado de Languasco--Perelli (1996) bajo GMC(theta) solo garantiza O_epsilon(X^epsilon) excepciones en intervalos adecuados; tampoco basta para sustituir RC_D. Las correlaciones de pares de ceros y las leyes locales GUE no controlan por si mismas la integral de error de (3.12). La ruta nueva identifica un objetivo analitico concreto con una transferencia publicada y evita intentar deducir factorizaciones de ocho ceros sin justificacion.
