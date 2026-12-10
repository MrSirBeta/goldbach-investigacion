# 13. Cota alternativa sin alias modular: solapamiento de soportes

Ronda 06. Se conserva RH, la ventana multiplicativa exacta de capítulo 09 y el peso W de capítulo 10. La variable de integración será x real; el objetivo N permanece fijo, par y entero. No se promedian números N vecinos. Esta alternativa no afirma la desigualdad literal O5 con su constante original; se formula un criterio diferente que también implica Goldbach eventual.

Denote $J=\int_0^1W(t)t(1-t)dt=124/2835$ (sustituir t=1/2+u/6; $\int_{-1}^1u^2(1-u^2)^2du=16/105$). Sea $b_N(x)=B_N x=\beta_N x/N$. Para x en el intervalo central defina

$$P_N(x)=\sum_{n\ge2}\Lambda(n)(n/x)^{-1/2}g(\log(n/x)).\tag{13.1}$$

Cada sumando es no negativo. Para x en el soporte central, su soporte exige $|n-x|\le Ne^\Delta\Delta=e^\Delta/4<1/2$. En particular a lo sumo un entero n contribuye. Si $P_N(x)P_N(N-x)>0$, hay enteros n,r>=2 con $|n+r-N|\le e^\Delta/2<1$, y necesariamente n+r=N. Se mantiene exactamente la suma aritmética, no solo una aproximación a ella. Esto es diferente de reemplazar una suma de primos por una densidad continua.

## L15. Reconstrucción uniforme en x real y energía

La fórmula explícita suavizada de L7 aplicada a $\Phi_x(y)=(y/x)^{-1/2}g(\log(y/x))$ da, para x en [N/3,2N/3] y N suficientemente grande (soporte y>1),

$$P_N(x)=b_N(x)-Z_N(x)+O_W(N^{-3}),\qquad Z_N(x)=\sqrt x\sum_{|\gamma|\le T}h(\gamma)e^{i\gamma\log x}.\tag{13.2}$$

La prueba de truncación es idéntica a (9.2): el módulo de $x^{1/2+i\gamma}$ es $\sqrt x\le\sqrt N$, y la corrección trivial es O(N^-3) en el centro. No se invoca continuidad de Λ; se aplica la fórmula a cada centro real. El producto de ambas reconstrucciones, integrado contra W, tiene error O_W(N^-2 log N) porque P_N(x), Z_N(x) son O(log N) en el soporte. Además, por disjunción de los soportes y longitud <= e^Delta/2<1 de cada soporte dentro del centro,

$$\int W(x/N)|Z_N(x)|^2dx\ll_W N+\sum_{n\le N}\Lambda(n)^2\ll N\log N.\tag{13.3}$$

Para la desigualdad de soporte/longitud basta observar que cada x que contribuye a n satisface |x-n|<=e^Delta/4. No se suman las longitudes de soportes extendidos fuera del centro.

## L16. Cota inferior y criterio de positividad continuos

Defina

$$R_c(N)=\int_0^N W(x/N)P_N(x)P_N(N-x)\,dx,$$
$$V_N=\int_0^N W(x/N)Z_N(x)Z_N(N-x)\,dx.$$

Se puede restringir ambas integrales al centro. Por la propiedad n+r=N, $R_c(N)\ge0$. En cada solapamiento, W<=1 y g<=1, el producto de las dos amplitudes multiplicativas es <=e^Delta, y el intervalo tiene longitud <=e^Delta/2. Como $e^{2\Delta}/2<1$ para N>=4, se obtiene

$$0\le R_c(N)\le R(N):=\sum_{n=1}^{N-1}\Lambda(n)\Lambda(N-n).\tag{13.4}$$

No hace falta máscara impar para esta ruta. Las potencias de primos se retiran al final con L1. La integral también es comparable a un conteo central con otro peso positivo, pero no se necesita la comparación en la dirección contraria.

Para evaluar los términos cruzados en el producto de (13.2), defina $B_N'=\int g(u)e^{3u/2}du$. El peso de un solo entero, integrado sobre todos los centros x>0, es exactamente

$$\int_0^\infty (n/x)^{-1/2}g(\log(n/x))\,dx=n\int g(u)e^{-3u/2}du=nB_N'.$$

La última igualdad usa la paridad de g. Por soporte, paridad y masa O(Delta), $|B_N'-B_N|=O(\Delta^3)$ (diferencia de cosh(3u/2) y cosh(u/2)). Para $F(x)=W(x/N)b_N(N-x)$, extendido por cero fuera del centro, $F$ es uniformemente O(1) y Lipschitz con constante O_W(1/N). Por tanto, al sustituir F(x) por F(n) en el soporte de cada bump, se comete un error O(1/N) por unidad de Λ(n), y la diferencia de masas nB'_N−b_N(n) es O(N^-2) para enteros relevantes. Sumando con $\psi(N)=O(N)$,

$$\int F(x)P_N(x)dx=\sum_n\Lambda(n)W(n/N)b_N(n)b_N(N-n)+O_W(1).$$

Por el PNT bajo RH, $\psi(x)=x+O(\sqrt x\log^2(2x))$. La suma parcial contra la función de variación acotada $\beta_N^2W(t)t(1-t)$ da

$$\int W(x/N)b_N(N-x)P_N(x)dx=N\beta_N^2J+O_W(\sqrt N\log^2N).$$

Por simetría, la otra integral cruzada es la misma. La integral determinista $\int W b_N(x)b_N(N-x)dx=N\beta_N^2 J$ es exacta. Desarrollando (13.2) resulta

$$\boxed{R_c(N)=V_N+N\beta_N^2J+O_W(\sqrt N\log^2N).}\tag{13.5}$$

En particular, usando (13.4) y L1,

$$\boxed{G(N)\ge V_N+\frac{J}{64}N-O_W(\sqrt N\log^2N).}\tag{13.6}$$

Aquí G es el conteo ponderado de primos, no de potencias, y se ha usado $\beta_N\ge1/8$. Esto prueba que $V_N\ge-JN/128$ uniformemente para pares grandes sería suficiente para Goldbach eventual. El margen es J/128>0. Se insiste: la cota (13.6) es un resultado; su antecedente $V_N\ge-JN/128$ no se ha demostrado.

La cota inferior realmente obtenida por positividad de P_N, sin usar Goldbach, es

$$V_N\ge-N\beta_N^2J-O_W(\sqrt N\log^2N).\tag{13.7}$$

No se puede usar (13.7) junto con (13.5) como si se ganara un término positivo: ambas contienen la misma contribución determinista. Se trata de la frontera trivial en esta variable, no de una solución.

## L17. Límite de la masa y constantes de las cotas inferiores existentes

En L6, f es la convolución del indicador de [-a,a] con la distribución de la suma S_k de k variables independientes uniformes en [-a/k,a/k]. Entonces $\mathbb E S_k^2=a^2/(3k)$ y

$$\|f-1_{[-a,a]}\|_1\le 2\mathbb E|S_k|\le 2a/\sqrt{3k}.$$

Como 0<=f<=1, $|\int f^2-2a|\le2\|f-1_{[-a,a]}\|_1$. Por L6, el denominador está acotado inferiormente por a. Así

$$\int g=2a(1+O(k^{-1/2})),\quad \beta_N=N\int g(u)\cosh(u/2)du=\frac18+O((\log N)^{-1/2}).$$

Por (13.7), $V_N\ge-(J/64+o(1))N$ bajo RH. Análogamente, por (10.2) y L10 con R_{2,W}>=0, el U_N original satisface

$$U_N\ge-\left(\frac I8-\frac J{128}+o(1)\right)N.$$

El coeficiente original es aproximadamente 0.02188, frente a la meta 2/225≈0.00889; el coeficiente nuevo es J/64≈0.00068342, frente a J/128≈0.00034171. La normalización es diferente, de modo que comparar esos coeficientes entre métodos como si fueran el mismo error sería incorrecto. La ventaja de la nueva ruta es eliminar modos, no reducir automáticamente la brecha de positividad.

## Relación espectral

Al expandir Z_N(x) y cambiar x=Nt, se obtiene la identidad exacta

$$V_N=N^2\sum_{|\gamma|,|\eta|\le T}h(\gamma)h(\eta)N^{i(\gamma+\eta)}\mathcal I_0(\gamma,\eta).\tag{13.8}$$

Equivale a dos veces la contribución ell=0 de U_N. No se afirma que U_N sea aproximadamente V_N/2: los modos no nulos pueden ser de orden N. En vez de eliminarlos por una estimación injustificada, (13.4)–(13.6) construyen una segunda vía de positividad que no los requiere. El capítulo 14 reduce (13.8) a un solo tipo de fase estacionaria, con errores uniformes.
