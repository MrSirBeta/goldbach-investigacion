# 12. Cotas inferiores por bloques: frecuencias bajas, bandas diagonales y zonas no estacionarias

Ronda 06. Se mantiene la ventana de capítulo 09, A=3, q=2, el peso W de capítulo 10 y las definiciones de U_N y T de capítulo 11. RH es una premisa explícita. Todos los O y los límites siguientes son uniformes en N par suficientemente grande; el umbral no es efectivo en este trabajo. Los argumentos de conteo y fase se desarrollan para los ceros de zeta con multiplicidad. No se supone una ley estadística de Montgomery.

Pongamos $Y=N/(\log N)^6$, $D_s=N^{1/2}/(\log N)^9$, $D_o=N^{1/3}/(\log N)^8$. Basta considerar N tan grande que 1<Y<T y ambos D sean mayores que 1. Recordemos $T\asymp N\log N$, $L_N=O(\log N)$, $h(\gamma)\le 1/(4N)$ y $\sum_{|\gamma|\le T}h(\gamma)=O(\log^2N)$. La fórmula de Riemann–von Mangoldt, con error O(log t), implica el conteo local

$$\#\{\gamma\in [a,a+d],\ |\gamma|\le T\}\ll (d+1)\log(2T),\qquad d\ge0.\tag{12.1}$$

No se usa una separación mínima entre ceros ni se supone simplicidad. Para la región de alturas <=Y se puede sustituir T por Y. Este es un límite superior local, no una asintótica del número de ceros en intervalos de longitud 1.

## L11. Eliminación de frecuencias bajas en la forma reflejada

Defina $Z_L(x)=\sqrt{x}\sum_{|\gamma|\le Y}h(\gamma)e^{i\gamma\log x}$ y $Z_H(x)=Z_N(x)-Z_L(x)$. Ambas funciones son reales por simetría. Sea $\|v\|_{W,d}^2=\sum_{m\text{ impar}} W(m/N)|v(m)|^2$, extendiendo las sumas solo al soporte de W. Entonces

$$\boxed{\|Z_L\|_{W,d}^2\ll_W Y\log^2(2Y).}\tag{12.2}$$

**Prueba.** Al expandir la norma, el núcleo para un par de ceros es $\sum_{m\text{ impar}}W(m/N)m e^{i(\gamma-\eta)\log m}$. Escriba $d=\gamma-\eta$. Poisson en la progresión impar da $N^{2+id}/2$ multiplicado por la suma de integrales con amplitud $W(t)t$, fase $d\log t-\pi\ell Nt$ y coeficientes $(-1)^\ell$. Para ell=0, el cambio u=log t seguido de dos integraciones por partes da $O_W((1+|d|)^{-2})$. Para ell distinto de 0, $|d|\le 2Y$ implica $|d/t-\pi\ell N|\gg N|\ell|$ cuando N es suficientemente grande; las otras derivadas son O(Y). Dos integraciones por partes (W y W' se anulan en los bordes, W'' es integrable) dan $O_W((N|\ell|)^{-2})$. Así, el núcleo está acotado en módulo por

$$\ll_W N^2\big[(1+|\gamma-\eta|)^{-2}+N^{-2}\big].$$

Por (12.1), la suma sobre eta de $(1+|\gamma-\eta|)^{-2}$ es O(log(2Y)), al agrupar en intervalos de longitud uno a ambos lados de gamma. Hay O(Y log(2Y)) ceros hasta Y. Al multiplicar por $h(\gamma)h(\eta)\ll N^{-2}$ obtenemos (12.2), incluyendo el término $O(Y^2\log^2(2Y)/N^2)$. No se ha usado cancelación de fases entre pares de ceros. QED.

La reconstrucción (9.4) y la cota elemental $\sum_{m\le N}\Lambda(m)^2\le\log N\,\psi(N)\ll N\log N$ dan $\|Z_N\|_{W,d}^2\ll_W N\log N$. La reflexión m→N-m es isométrica en la norma ponderada (W simétrica y N par). Cauchy–Schwarz, aplicado a la diferencia entre el producto de Z_N y el de Z_H, implica

$$\left|Q_{2,N}-\sum_{m\text{ impar}}W(m/N)Z_H(m)Z_H(N-m)\right|\ll_W\sqrt{NY}\,(\log N)^{1/2}\log(2Y)+Y\log^2(2Y).$$

Con Y elegido arriba, el lado derecho es $O_W(N/(\log N)^{3/2})$. En particular, el bloque completo con al menos una altura baja tiene tanto cota inferior como superior sublineal. La transferencia a U_N truncado cuesta como máximo O(log^4 N) por L10; la prueba de L10 sirve sin cambio para cualquier subconjunto de parejas.

La versión continua de (12.2) es $\int W(x/N)|Z_L(x)|^2dx\ll Y\log^2(2Y)$: la misma prueba usa solo la integral ell=0, sin Poisson. La cota del espectro completo continuo se prueba independientemente en capítulo 13, antes de aplicar Cauchy–Schwarz allí. No se ha sustituido un muestreo discreto por una integral en esta demostración.

## L12. Estimaciones uniformes de cada integral, incluida la degeneración cúbica

Para la fase de capítulo 11 con q=2 escribimos

$$\phi(t)=\gamma\log t+\eta\log(1-t)-\pi\ell Nt,$$
$$\phi'=\gamma/t-\eta/(1-t)-\pi\ell N,\quad \phi''=-\gamma/t^2-\eta/(1-t)^2,\quad \phi'''=2\gamma/t^3-2\eta/(1-t)^3.$$

**Corrección de signo:** en el ejemplo del capítulo 11, la tercera derivada debe llevar un signo menos delante de eta; el valor numérico $16\pi N$ de ese ejemplo sí era correcto. No existe una garantía de segunda derivada no nula para signos opuestos.

Si $M=\max(|\gamma|,|\eta|)>Y$, y ambas alturas tienen el mismo signo, $|\phi''|\gg M$ en [1/3,2/3]. Si tienen signos opuestos, $|\phi'''|\gg M$ allí. Van der Corput con amplitud de variación acotada (o sumación parcial a partir de la versión sin amplitud) da

$$\boxed{|\mathcal I_\ell(\gamma,\eta)|\ll_W\begin{cases}M^{-1/2}&\gamma\eta>0,\\ M^{-1/3}&\gamma\eta<0.\end{cases}}\tag{12.3}$$

Válido para cada ell, también cuando se anula phi'' en el caso opuesto. La prueba usa que el orden de derivada es >=2; no se exige monotonía de phi'. Una referencia para el lema con amplitud es el capítulo 4, lema 4.21 de las notas de análisis de Bonn (bibliografía, ronda 06).

En signos opuestos, para gamma=a>0 y eta=-b<0, el punto donde phi''=0 es $t_0=\sqrt a/(\sqrt a+\sqrt b)$, con

$$\phi'(t_0)=(\sqrt a+\sqrt b)^2-\pi\ell N.$$

La degeneración cúbica es posible solo con el signo apropiado de ell y con t_0 en el soporte. El cambio simultáneo de signos de gamma, eta, ell produce el conjugado. La estimación de orden 3 cubre toda esta zona por pareja, pero no basta por sí sola para sumar todas las parejas.

## L13. Las bandas diagonales aportan o(N)

Entre alturas altas ($Y<|\gamma|,|\eta|\le T$), defina las dos bandas:

- D_s: signos iguales, $|\gamma-\eta|\le D_s$;
- D_o: signos opuestos, $|\gamma+\eta|\le D_o$.

En esta notación el mismo símbolo D designa la anchura, no una variable de integración. Para cada gamma, (12.1) acota el número de eta de cualquiera de las bandas por $O((D+1)\log(2T))$. El número total de pares es $O(T(D+1)\log^2(2T))$. Usando (12.3), $N^2h(\gamma)h(\eta)\ll1$, y $O(\log N)$ modos, obtenemos, para sus contribuciones al U_N de (11.3),

$$|U_{D_s}|\ll_W(D_s+1)N^{1/2}(\log N)^7,$$
$$|U_{D_o}|\ll_W(D_o+1)N^{2/3}(\log N)^6.$$

Por las elecciones de D_s y D_o, ambas son $O_W(N/(\log N)^2)$ cuando N es suficientemente grande. Incluyen las resonancias exactas de alturas iguales o conjugadas y bandas mucho más anchas que el espaciado medio. No se ha demostrado que cada par dé contribución positiva. El resultado elimina estas bandas en conjunto, sin Montgomery.

## L14. Eliminar las regiones no estacionarias con margen Y

Entre las parejas altas que quedan, conserve únicamente triples (gamma,eta,ell) para los cuales

$$\min_{t\in[1/3,2/3]}|\phi'(t)|<Y.\tag{12.4}$$

Para todos los demás, dos integraciones por partes dan

$$|\mathcal I_\ell|\ll_W Y^{-2}+TY^{-3}+T^2Y^{-4}\ll_W N^{-2}(\log N)^{26}.$$

En efecto, sobre el soporte las derivadas segunda y tercera de phi son O(T), y las de $(\phi')^{-1}$ hasta orden dos se obtienen por la regla de la cadena; la amplitud y su primera derivada se anulan en ambos extremos. Sumando con $N^2(\sum h)^2=O(N^2\log^4N)$ y O(log N) modos, el bloque descartado tiene módulo $O_W(\log^{31}N)=o(N)$. Esto incluye todos los modos ell=0 para signos opuestos altos, y los modos de signo incorrecto: si gamma>0, eta<0 y ell<=0 entonces phi'>=Y; el caso simétrico se obtiene por conjugación. No se descartan modos no nulos de signo correcto si la derivada puede ser pequeña.

## P6. Nueva frontera para el U_N original

Sea U_N^* la suma (11.3) restringida a parejas altas, fuera de ambas bandas diagonales, y a (12.4). Los bloques se retiran en ese orden para no contarlos dos veces. L11–L14 y L10 prueban

$$\boxed{U_N=U_N^*+O_W\left(N/(\log N)^{3/2}+\log^{31}N\right).}\tag{12.5}$$

Por ello, cualquiera de los siguientes criterios implica Goldbach eventual bajo RH:

- $U_N^*\ge -IN/20$ uniformemente (margen I/20 en P5, menos o(N));
- $U_N^*\ge -o(N)$ uniformemente.

No se deduce que el criterio original literal $U_N\ge-IN/20$ se cumpla con el mismo margen exacto: hay un error sublineal de signo desconocido. Sí se obtiene el mismo objetivo de positividad. Para deducir esa desigualdad literal desde la nueva se necesita un margen adicional, por ejemplo $U_N^*\ge-IN/40$.

El resultado de este capítulo son cotas inferiores demostradas de los bloques eliminados, no una cota suficiente del bloque U_N^*. La estimación absoluta de todas las parejas altas con (12.3) solo da O(N^2 log^5 N Y^-1/3), que excede N. Eliminar las bandas locales no elimina las resonancias restantes ni convierte la correlación conjunta en la de Montgomery. En el capítulo 13 se ensaya una ruta alternativa que evita por completo los modos modulares sin pasar a un promedio en N.
