# 9. Reconstrucción espectral finita y uniforme mediante una ventana multiplicativa

Ronda 05, 09-12-2026. Se mantiene RH como hipótesis explícita. Se resuelve el problema auxiliar de truncación que aparecía en O2 de la versión 0.4. No se demuestra aquí una nueva cota de correlaciones de ceros. Las herramientas (fórmula explícita suavizada, convolución y conteo de ceros) son clásicas; no se reivindica originalidad bibliográfica de su combinación.

## L6. Ventana con transformada no negativa y masa estable

Sea N par, N>=4, y sea A>=1 un entero fijo que fija la precisión. Pongamos

$$\Delta=1/(4N),\qquad a=\Delta/4,\qquad k=\lceil(A+4)\log_2 N\rceil,\qquad T=32kN.$$

Denotamos por $u_b(x)=(2b)^{-1}1_{[-b,b]}(x)$ la densidad uniforme, y por $*$ la convolución en R. Definimos

$$f=1_{[-a,a]}*u_{a/k}^{*k},\qquad g=\frac{f*f}{\int_{\mathbb R}f^2},\qquad h(\gamma)=\int_{\mathbb R}g(u)e^{i\gamma u}\,du.$$

Todas estas funciones dependen de N y k. La elección de la escala logarítmica es deliberada: la misma h se utiliza para todos los enteros m del intervalo, evitando un coeficiente de truncación dependiente de m.

**Propiedades demostradas.** f es real, par, no negativa, acotada por 1, de soporte [-Delta/2,Delta/2], con integral Delta/2. Por Cauchy–Schwarz y f<=1,

$$\Delta/4\le\int f^2\le\Delta/2.$$

En consecuencia g es par, $0\le g\le1$ (Cauchy–Schwarz para la autocorrelación), g(0)=1, soporte [-Delta,Delta], y

$$\Delta/2\le\int g\le\Delta.$$

Con sinc(x)=sin(x)/x, sinc(0)=1, la transformada es exactamente

$$h(\gamma)=\frac{(2a)^2}{\int f^2}\,\operatorname{sinc}^2(a\gamma)\operatorname{sinc}^{2k}(a\gamma/k).\tag{9.1}$$

Por tanto $h\ge0$, es par y

$$0\le h(\gamma)\le\Delta\min\left(1,\frac{16kN}{|\gamma|}\right)^{2k}.$$

En gamma=0 se interpreta el mínimo como 1. f y g son splines compactos con suficientes derivadas continuas (k>=2); la fórmula explícita suavizada es aplicable. La masa de g no decrece respecto de Delta al crecer k, a diferencia de normalizar una sola convolución de cajas cada vez más estrecha.

## L7. Fórmula explícita con error uniforme hasta altura O_A(N log N)

Para cada entero 2<=m<N, defina

$$\Phi_m(x)=(x/m)^{-1/2}g(\log(x/m)).$$

Su soporte es $[me^{-\Delta},me^{\Delta}]\subset(m-1/2,m+1/2)$: para m<=N, $m(e^\Delta-1)\le Ne^{1/(4N)}/(4N)<1/2$ y $m(1-e^{-\Delta})\le1/4$. El soporte está en x>1. Por tanto $\sum_n\Lambda(n)\Phi_m(n)=\Lambda(m)$ exactamente, pues $\Phi_m(m)=1$.

Para una prueba compacta suficientemente suave soportada en x>1, la fórmula explícita clásica en la normalización de Mellin $\widehat\Phi(s)=\int_0^\infty\Phi(x)x^{s-1}dx$ es

$$\sum_n\Lambda(n)\Phi(n)=\widehat\Phi(1)-\sum_\rho\widehat\Phi(\rho)-\int_1^\infty\frac{\Phi(x)}{x(x^2-1)}\,dx.$$

Se obtiene por inversión de Mellin de $-\zeta'/\zeta$ y residuos, o al integrar la fórmula de von Mangoldt por partes. El último término reúne los ceros triviales $-2,-4,\ldots$; la constante de la fórmula acumulada desaparece. La suavidad compacta hace absolutamente convergente la suma de ceros en este caso. Aquí $\widehat\Phi_m(s)=m^s\int g(u)e^{(s-1/2)u}du$.

Bajo RH, con ceros no triviales $\rho=1/2+i\gamma$ contados con multiplicidad y ambos signos, definimos

$$B_N=\int g(u)e^{u/2}du,\qquad d_m=\int_1^\infty\frac{\Phi_m(x)}{x(x^2-1)}dx,$$
$$Z_N(m)=\sqrt m\sum_{|\gamma|\le T}h(\gamma)e^{i\gamma\log m}.$$

Z_N(m) es real porque h es par y se incluyen los ceros conjugados. Resulta

$$\boxed{\Lambda(m)=mB_N-d_m-Z_N(m)+O_A(N^{-A})}\tag{9.2}$$

uniformemente para todos los enteros 2<=m<N. Para probar la cota del error usamos $\#\{\gamma:|\gamma|\le U\}\ll U\log(2U)$, por Riemann–von Mangoldt. Agrupar los ceros en coronas $2^jT<|\gamma|\le2^{j+1}T$, j>=0, da

$$\begin{aligned}
\sqrt m\sum_{|\gamma|>T}|h(\gamma)|&\ll \sqrt N\,\Delta\, T\log(2T)\left(\frac{16kN}{T}\right)^{2k}\\
&\ll k\sqrt N\log(2T)\,2^{-2k}\ll_A N^{-A}.
\end{aligned}$$

En la primera desigualdad se usa que la serie $\sum_{j\ge0}2^{j(1-2k)}(1+j)$ está uniformemente acotada para k>=2. El último paso sigue de la elección de k. La altura T es O_A(N log N), no una constante independiente de N. El número de ceros necesarios es O_A(N log^2 N); no se afirma que calcularlos sea barato. El error es teórico para ceros exactos, no una certificación numérica con ceros de precisión finita.

Sea $\beta_N=NB_N$. Como g es par, $\int g e^{u/2}=\int g\cosh(u/2)$ y

$$1/8\le\beta_N\le(1/4)e^{1/(8N)}<1/3.\tag{9.3}$$

Si m/N pertenece a un compacto fijo de (0,1), entonces $d_m=O(N^{-3})$ (cambiar a u=log(x/m); el integrando es $g(u)e^{-u/2}/(m^2e^{2u}-1)$). Para los capítulos siguientes fijamos A=3 y absorbemos d_m en O(N^-3), pero solo en ese soporte central. Así

$$\Lambda(m)=\beta_N(m/N)-Z_N(m)+O(N^{-3}).\tag{9.4}$$

En particular $|Z_N(m)|\ll\log N$ allí, por (9.4), no por tomar valores absolutos de los sumandos espectrales. Esta observación permite multiplicar dos reconstrucciones con una pérdida total O(N^-2 log N).

## Alcance y comprobación

L6 es incondicional. L7 usa RH y la fórmula explícita clásica. No requiere Montgomery, GRH de Dirichlet ni la conjetura de cocientes. Esto cierra la parte de O2 que consistía en controlar la reconstrucción individual, pero deja intacta la cancelación entre los ceros relevantes. En particular, el hecho de que h sea no negativa no convierte la correlación reflejada en una norma cuadrada. Véanse los capítulos 10 y 11.

Referencias clásicas: fórmula de von Mangoldt (notas KTH, https://www.math.kth.se/math/GRU/2008.2009/SF2724/primenumbers.pdf , sección 8; se cita la identidad conocida, no se reproduce el texto); fórmula de Riemann–von Mangoldt para contar ceros (Titchmarsh, *The Theory of the Riemann Zeta-function*, 2.ª ed., cap. 9). Se da aquí la deducción de las cotas específicas; no se ha auditado la demostración de RH anunciada en 2026.
