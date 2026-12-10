# 23. La cola de Möbius y la correlación con primos

Ronda 10, ciclos 73–75. Este capítulo utiliza las definiciones y resultados del capítulo 22. Separamos un término basal de la cola, que sí admite una cota uniforme, y aislamos la correlación firmada restante. La cota suficiente para Goldbach continúa abierta.

## L44. Extender el corte casi hasta la raíz cuadrada

El teorema clásico de Bombieri–Vinogradov (BV), en su forma maximal para theta, afirma que para todo A>0 existe B=B(A)>0 tal que

$$\sum_{d\le \sqrt N/(\log N)^B}\max_{(a,d)=1}\max_{2\le x\le N}\left|\theta(x;d,a)-\frac{x}{\varphi(d)}\right|\ll_A N/(\log N)^A.\tag{23.1}$$

Se usa el teorema para theta (no se resta una cota de potencias $O(\sqrt N)$ independientemente en cada módulo sin contabilizarla). También se puede pasar de psi a theta aumentando B: la pérdida total es $\ll Y\sqrt N$, por Chebyshev, y se elige B>=A. La cota (23.1) es incondicional. Se utiliza la forma maximal o su versión deducida por sumación parcial de la de pi.

Para cualquier A>0, use BV con exponente A+2 y elija el B correspondiente, aumentado si hace falta. Sea $Y=\lfloor\sqrt N/(\log N)^B\rfloor$. La prueba de (22.5), manteniendo el máximo de cada módulo antes de sumar, da error de progresión $O_{W,A}(N/(\log N)^A)$. Bajo RH, (22.2) controla las dos sumas de Möbius con un error $O_{W,\epsilon}(N^{3/4+\epsilon})$ para todo epsilon>0 fijo, al absorber B y los logaritmos con un epsilon auxiliar menor. En consecuencia, bajo **RH ordinaria + BV incondicional** (no GRH), uniformemente,

$$\boxed{P_Y(N)=D_NN\mathfrak S(N)+O_{W,A}(N/(\log N)^A).}\tag{23.2}$$

Esta es una segunda elección del corte; no tiene el ahorro de potencia de (22.6) pero limita los factores complementarios en $T_Y$ a $k\le N/Y=O(\sqrt N(\log N)^B)$. No se puede usar BV para cortar en Y=√N sin los logaritmos ni con un error de potencia sin otro teorema.

## L45. Eliminar los factores complementarios inadmisibles y controlar el fondo

Para cualquiera de los dos cortes, $Y\to\infty$. En $T_Y$ se tiene $k<N/Y<N/4$ para N suficientemente grande. Si $(k,N)>1$, cualquier primo que divida ese máximo común divisor divide al supuesto primo $m=N-kd$ y es menor que m, porque m está en el soporte m>=N/4. Luego no hay contribución. En particular k es impar y k>=3, por N par. No se impone una condición adicional sobre d sin demostrarla.

Pongamos $K=\lfloor N/Y\rfloor$. Con la función $a_p$ extendida por cero fuera de los enteros primos positivos, definimos

$$Z_Y(N)=\sum_{\substack{3\le k\le K\\(k,N)=1}}\log k\sum_{Y<d<N/k}\mu(d)w_N(1-kd/N)\left[a_p(N-kd)-\frac{k}{\varphi(k)}\right].\tag{23.3}$$

El fondo $k/\varphi(k)$ es la densidad media esperada del peso primo al recorrer d para una progresión reducida de paso k. No se afirma que esa densidad aproxime puntualmente a $a_p$. Por identidad,

$$T_Y(N)-Z_Y(N)=\sum_{\substack{3\le k\le K\\(k,N)=1}}\frac{k\log k}{\varphi(k)}\sum_{Y<d<N/k}\mu(d)w_N(1-kd/N).\tag{23.4}$$

Bajo RH, cada suma interior es $O_{W,\epsilon}((N/k)^{1/2+\epsilon})$ por la cota de Mertens y sumación parcial, pues la composición lineal con $w_N$ tiene variación uniformemente acotada. Para todo epsilon>0, $k/\varphi(k)\ll_\epsilon k^\epsilon$ por el mismo argumento de factores pequeños/grandes utilizado en (22.3). Por tanto, usando $\sum_{k\le K}k^{-1/2}\ll\sqrt K$ y un epsilon auxiliar menor para absorber el logaritmo, se obtiene

$$\boxed{|T_Y(N)-Z_Y(N)|\ll_{W,\epsilon}N^{1+\epsilon}/\sqrt Y.}\tag{23.5}$$

Así, el fondo completo de la cola de divisores es sublineal para ambos cortes. Con $Y=\lfloor N^{1/3}\rfloor$ esta cota queda incluida en $O(N^{5/6+\epsilon})$. Con el corte de L44 es $O(N^{3/4+\epsilon})$. El paso no atribuye a la correlación residual la cancelación de una suma ordinaria de Möbius.

El control de las sumas lineales de $\mu(d)$ bajo RH y de $a_p(N-kd)-k/\varphi(k)$ bajo GRH no proporciona por sí solo control del producto. Para k variable, los errores en progresiones también deben conservar su dependencia de N y k. El término Z conserva precisamente esa correlación conjunta y sus signos; no es el segundo momento de una suma de ceros.

## P16. Criterio unilateral y conexión con la covarianza espectral

Bajo GRH, elija $Y=\lfloor N^{1/3}\rfloor$. Las ecuaciones (22.7), (22.8) y (23.5) implican

$$\begin{aligned}G(N)&\ge D_NN\mathfrak S(N)+Z_Y(N)-O_{W,\epsilon}(N^{5/6+\epsilon}),\\ C_2^c(N)+2D_NN&=D_NN\mathfrak S(N)+Z_Y(N)+O_{W,\epsilon}(N^{5/6+\epsilon}).\end{aligned}\tag{23.6}$$

Bajo RH con el corte de L44 se tiene la misma pareja de relaciones con error $O_{W,A}(N/(\log N)^A)$ para cualquier A>0, escogiendo B según A. Las constantes y el umbral dependen del corte elegido. En ambos casos se conserva la condición puntual N fijo y par.

**Objetivo O8 (abierto).** Para el primer corte, bastaría demostrar, para algún $0<\eta<1/6$,

$$\boxed{Z_Y(N)\ge -D_NN\mathfrak S(N)+N^{5/6+\eta}}\tag{O8}$$

uniformemente para todos los pares suficientemente grandes. Aplicar (23.6) con $0<\epsilon<\eta$ demuestra entonces Goldbach eventual bajo GRH; también daría O7 con cualquier delta positivo tal que $1/2+\delta<5/6+\eta$. Alternativamente bastaría cualquier margen lineal fijo sobre $-D_NN\mathfrak S(N)$, para cualquiera de los dos cortes con sus respectivos errores. El hecho de que $D_N\to D>0$ y $\mathfrak S(N)\ge2C_{\rm tw}$ permite, por ejemplo, aspirar a la cota más fuerte $Z_Y(N)=o(N)$, pero no se ha probado. No se confunde el error de la aproximación con una cota para Z.

Un argumento por contraposición también da una condición necesaria para una excepción genuina: si $G(N)=0$, no hay ninguna representación prima, por lo que $R_c^{\rm p}(N)=0$ y $R_\star(N)\ll_W\sqrt N\log N$. Con (22.1)–(23.5) esto implica

$$Z_Y(N)=-D_NN\mathfrak S(N)+O_{W,\epsilon}(N^{5/6+\epsilon})\quad (Y=\lfloor N^{1/3}\rfloor).\tag{23.7}$$

La cota negativa no se deduce con un margen positivo sólo de la no negatividad del conteo. La identidad (23.7) localiza lo que una excepción tendría que producir: una correlación de Möbius con primos de magnitud lineal negativa, a través de los factores complementarios admisibles. No demuestra que esa cancelación sea imposible. Si O8 se demuestra únicamente para el conjunto que dejó P13, y con el mismo peso exacto y rangos uniformes, P13 cubre el resto bajo GRH.

### Plan falsable para la siguiente ronda

1. Estudiar $\sum_{Y<d<N/k}\mu(d)w_N(1-kd/N)[a_p(N-kd)-k/\varphi(k)]$ en intervalos diádicos de d y k, distinguiendo k pequeño de k próximo a √N. La cota de Mertens de L45 sólo se aplica al fondo.
2. Buscar una estimación con signo de la suma sobre k, no una independencia entre la primalidad de N−kd y la paridad de factores de d. Una cota del valor absoluto de toda la suma sería más fuerte de lo necesario. La correlación con Möbius es una entrada aritmética adicional, relacionada con la barrera de paridad de la criba.
3. Contrastar métodos de dispersión (Type II), identidad de Vaughan/Heath-Brown y las correlaciones conjuntas de Dirichlet. Si se utiliza $1/\zeta(s)$, no se debe suponer que los ceros son simples ni que $1/\zeta'(\rho)$ tiene una cota uniforme bajo RH; esos pasos requerirían justificación adicional.
4. No atribuir el control puntual a Languasco–Perelli (1996): su resultado bajo GRH y GMC(theta) es una cota de tamaño del conjunto excepcional, no la ausencia de excepciones. El nuevo objetivo O8 no ha sido deducido de RH, GRH ni Montgomery. No se reivindica que sea más débil que O7; su ventaja es que especifica los coeficientes aritméticos y el rango residual.

El umbral efectivo y la comprobación finita restante siguen pendientes. No se han calculado ceros reales ni demostrado Goldbach.
