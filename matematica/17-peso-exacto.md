# 17. Cota modular con peso exacto y error de raíz cuadrada

Ronda 08, ciclos 41–45. Se mantiene la definición de la covarianza continua $C_2^c(N)$ del capítulo 16 (Mangoldt, no solamente primos). El objetivo es evitar el error $O(N/\sqrt{\log N})$ que provenía de reemplazar $d_N$ por su límite. Todos los resultados de este capítulo son para N par suficientemente grande. RH es una hipótesis, no un resultado establecido.

## L25. Variación uniforme del peso exacto

Sea $a_0=1/(16N)$, y $g=(f*f)/\int f^2$ la ventana de los capítulos 09 y 13. Allí $f$ es la convolución del indicador de $[-a_0,a_0]$ con una densidad de probabilidad, $0\le f\le1$, $\int f^2\ge a_0$ y $\operatorname{Var}(f)\le2$ (la convolución con una medida de probabilidad no aumenta la variación). Por tanto $g$ es Lipschitz con constante a lo sumo $2/a_0=32N$: la derivada débil de $f*f$ es $(Df)*f$, de norma sup a lo sumo $\operatorname{Var}(f)\|f\|_\infty$. Esto es uniforme en el número de convoluciones k. Además $0\le g\le1$ y su soporte es $[-1/(4N),1/(4N)]$.

Extienda $d_N(m)$ de (16.1) a centros reales $m=Nt$, $0<t<1$, mediante la misma integral; escriba $w_N(t)=d_N(Nt)$. No se interpola aritméticamente: sólo se extiende el núcleo. Por el soporte de W y de g, $w_N(t)=0$ fuera de $[1/4,3/4]$ para N grande. Con $x=Nt+y$,

$$w_N(t)=\int_{-1}^{1} W(t+y/N)\, \left(\frac{t}{t+y/N}\frac{1-t}{1-t-y/N}\right)^{-1/2}g\left(\log\frac{t}{t+y/N}\right)g\left(\log\frac{1-t}{1-t-y/N}\right)\,dy$$

para $t\in[1/4,3/4]$ y N suficientemente grande. El intervalo fijo contiene todo el soporte por el argumento de capítulo 13; los denominadores son positivos. Las amplitudes son uniformemente acotadas y Lipschitz en t. Para el primer argumento de g, $\partial_t\log(t/(t+y/N))=(y/N)/(t(t+y/N))=O(1/N)$; análogamente para el segundo. La cota Lipschitz $O(N)$ de g se cancela con ese factor $O(1/N)$. Integrando sobre y, y extendiendo por cero (se anula en un entorno de los extremos del intervalo), se obtiene

$$\|w_N\|_\infty+\operatorname{Var}(w_N)\ll_W1.\tag{17.1}$$

De hecho $w_N$ es uniformemente Lipschitz. Es simétrica y no negativa. Sea $D_N=\int_0^1w_N(t)dt$. El capítulo 16 da $D_N=D+O_W((\log N)^{-1/2})$, pero **no** se efectuará esa sustitución en los errores finos. En particular $D_N\to D>0$.

## L26. Identidad exacta y mejora del término de error

Por disjunción de soportes, para N par,

$$\begin{aligned}
A_N&=\sum_{2\le m\le N-2,\ m\text{ impar}}d_N(m),\\
B_N^{\rm odd}&=\sum_{2\le m\le N-2,\ m\text{ impar}}\Lambda(m)d_N(m),\\
R_c(N)&=C_2^c(N)+4B_N^{\rm odd}-4A_N.\tag{17.2}
\end{aligned}$$

Aquí $B_N^{\rm odd}$ no es la masa de ventana $B_N$ de capítulo 09. Los coeficientes 4 se deben al fondo de peso 2 en los impares y a dos términos cruzados. Los términos de Mangoldt en pares (potencias de 2) permanecen dentro de $R_c$ y C; no se han borrado de la identidad.

Por (17.1), $A_N=ND_N/2+O_W(1)$, al usar una suma de Riemann de paso 2/N. Bajo RH, $\sum_{m\le x,m\text{ impar}}\Lambda(m)=x+O(\sqrt{x}\log^2(2x))$: basta restar la masa de las potencias de 2, $O(\log x)$. Por integración de Stieltjes por partes y variación uniforme (17.1),

$$B_N^{\rm odd}=ND_N+O_W(\sqrt N\log^2 N).$$

Se deduce la nueva identidad asintótica, uniforme para N par:

$$\boxed{R_c(N)=2D_N N+C_2^c(N)+O_W(\sqrt N\log^2N).}\tag{17.3}$$

Este es un refinamiento real de (16.5) para el término determinista, no una mejora del coeficiente de la cota inferior en D. No se afirma que $2DN$ pueda sustituir a $2D_NN$ con error de raíz cuadrada. En particular la no negatividad de $R_c$ ahora da $C_2^c\ge-2D_NN-O_W(\sqrt N\log^2N)$.

## L27. Retirar potencias de primos con menor pérdida

Sea $a_p(m)=\log m$ para m primo y cero en otro caso. Por la cota de Chebyshev $\theta(x)\ll x$,

$$\sum_{m\le N}(\Lambda(m)-a_p(m))=\sum_{j=2}^{\lfloor\log_2N\rfloor}\theta(N^{1/j})\ll \sqrt N+N^{1/3}\log N\ll\sqrt N.$$

Cada otro factor de Mangoldt es $\le\log N$ y los pesos $d_N(m)$ son uniformemente acotados. Al sustituir ambos factores por pesos primos, el error es no negativo y $\ll_W\sqrt N\log N$. Esto vale también para el conteo sin peso. Defina $R_c^{\rm p}(N)=\sum_{m=2}^{N-2}a_p(m)a_p(N-m)d_N(m)$; su positividad implica Goldbach y $R_c^{\rm p}(N)\le G(N)$ por (13.4), que se aplica también al subconjunto de primos. En consecuencia, bajo RH,

$$\boxed{G(N)\ge C_2^c(N)+2D_N N-O_W(\sqrt N\log^2N).}\tag{17.4}$$

## P10. Criterio sublineal suficiente, y su versión puramente exacta

Bajo RH bastaría demostrar, para algún $0<\delta<1/2$ y todos los pares grandes,

$$\boxed{C_2^c(N)\ge -2D_N N+N^{1/2+\delta}.}\tag{O7}$$

En efecto $\sqrt N\log^2N=o(N^{1/2+\delta})$. Más generalmente basta cualquier margen positivo que domine la cota efectiva del error en (17.4). Este objetivo es menos exigente que un margen lineal fijo. No se ha probado. Tampoco basta sustituir el margen por una cantidad arbitrariamente pequeña en (17.4).

Para una versión exacta use (17.2): basta $C_2^c(N)>-4B_N^{\rm odd}+4A_N+K_W\sqrt N\log N$ con $K_W$ una cota válida para las potencias. Si se define una covarianza con pesos exclusivamente primos y el mismo fondo, el umbral exacto $-4\sum_{m\text{ impar}}a_p(m)d_N(m)+4A_N$ es precisamente la condición equivalente a $R_c^{\rm p}(N)>0$. Su uso como hipótesis no constituye una demostración. El progreso de este capítulo es reducir el error determinista y de potencias sin asumir una correlación nueva.

La cota O7 es suficiente para Goldbach eventual bajo RH, no equivalente a Goldbach sin peso. Si alguna vez se demuestra, todavía hay que obtener un umbral efectivo y cubrir los pares restantes.
