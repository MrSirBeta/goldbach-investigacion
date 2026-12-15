# 39. Cota inferior para el sector rugoso y prueba de la barrera de paridad

Ronda 16, ciclos 201–220. Esta es una ruta aritmética paralela a O16. No se añade a la desigualdad espectral como una segunda contribución principal. Se utiliza (37.5) con $U=\sqrt N/(\log N)^C$ (parte entera), C fijo suficientemente grande, $V=\lceil\log^2(2N)\rceil$. Para el lema de criba siguiente no se necesita RH ni GRH. El peso w_N es no negativo, central y acotado.

## L89. Coeficiente exacto de Vaughan en números sin factores pequeños

Defina $b_{U,V}(n)=\sum_{ut=n,u>U,t>V}\mu(u)\beta_V(t)$. Si todo divisor primo de n supera U>V y n>1, los únicos divisores d≤U son 1, y no hay divisores primos de potencia ≤V. La identidad (24.1) da exactamente

$$b_{U,V}(n)=\Lambda(n)-\log n\le0.\tag{39.1}$$

Así b=0 si n es primo; b=−log n si n es compuesto libre de potencias de un solo primo, y b=−(j−1)log p si n=p^j. Como $U^3>N$ para N suficientemente grande y C fijo, en el soporte n≤3N/4 sólo hay dos tipos de compuestos rugosos: pr con p,r>U distintos, o p². En particular no hay que estimar contribuciones de tres o más factores en ese sector. Esto no clasifica los números que poseen factores ≤U.

## P34. Cota inferior sublineal uniforme del sector rugoso

Sea $B_{\mathrm{rug}}$ la parte de B_{U,V} de los n de L89. Por (39.1) no es positiva. Para cuadrados el valor absoluto es O_W(sqrt N log² N), por número de p y cotas triviales. Para pr distintos, escoja p<r, de modo que $U<p≤\sqrt N$; se cuenta cada producto una vez. Si p|N, $N-pr$ no puede ser primo central mayor que p. En los demás casos las dos formas en r son r y N−pr, primitivas, distintas y admisibles (N par). Su serie singular es $\mathfrak S(pN)≤2\mathfrak S(N)$; se comprueba contando una raíz para primos divisores de pN y dos para los restantes. El teorema 2.5 de Ford, *Sieve Methods Lecture Notes*, pp. 19–20, da para r≤N/p una cota superior $O(\mathfrak S(N)N/(p\log^2(N/p)))$ con constante absoluta, aunque p y N varíen. Se restringe a valores centrales positivos. Como p≤sqrt N, el logaritmo del denominador es ≥(log N)/2. El peso total $|b_{U,V}(pr)|a_p(N-pr)w_N$ es O_W(log² N). Por tanto

$$0\ge B_{\mathrm{rug}}(N)\ge-C_W\mathfrak S(N)N\sum_{U<p\le\sqrt N}\frac1p-O_W(\sqrt N\log^2 N).$$

Por sumación parcial de la cota de Chebyshev para π(x), la suma de recíprocos es $O_C(\log\log N/\log N)$ (el término extremo es O(1/log U), la integral de 1/(x log x) es log(log sqrt N/log U)). Se concluye, **incondicionalmente**,

$$\boxed{B_{\mathrm{rug}}(N)\ge -O_{W,C}(\mathfrak S(N)N\log\log N/\log N+\sqrt N\log^2N).}\tag{39.2}$$

También es o(N) en sentido absoluto: $\mathfrak S(N)\ll N/\varphi(N)\ll\log\log N$, pues los cocientes de factores locales respecto de N/φ(N) difieren de uno por O(p^-2) y el límite superior clásico de N/φ(N) se obtiene de Mertens. No se usa una asintótica de parejas de primos ni se supone que los semiprimos sean independientes del primo complementario. No se reclama un ahorro fijo de potencia para este intervalo logarítmico. Con U=N^(1/3), en cambio, la suma de recíprocos no es o(1) y la misma prueba no permite retirar el sector rugoso.

Combine con (37.5): bajo RH, para esta opción BV, basta controlar $B_{\mathrm{mixto}}=B_{U,V}-B_{\mathrm{rug}}$, restringido a compuestos con algún divisor primo ≤U (los primos no contribuyen a B), por ejemplo con $B_{\mathrm{mixto}}\ge-(1-c)D_NN\mathfrak S(N)$ para c>0 fijo. El resto está abierto. No se aplica (39.2) a O16 sin cambiar los umbrales. No se ha probado un nuevo margen lineal del conteo total.

## L90. Un modelo de paridad que sobrevive a datos de divisibilidad muy fuertes

Sea λ(n)=(-1)^Ω(n), con multiplicidad en Ω. Bajo RH se tiene $\sum_{n≤x}\lambda(n)\ll_\epsilon x^{1/2+\epsilon}$: para Re s>1 su serie de Dirichlet es ζ(2s)/ζ(s); bajo RH, en Re s≥1/2+δ se usa la cota de Littlewood para 1/ζ y la convergencia absoluta de ζ(2s), con Perron y extremo semientero como en L67. δ y el exponente de Littlewood se eligen pequeños. No se requiere una hipótesis de Chowla para esta suma de primer orden.

Para las dos secuencias no negativas $v_\pm(n)=1\pm\lambda(n)$, la multiplicatividad completa implica

$$\sum_{n≤x,d|n}v_\pm(n)=\lfloor x/d\rfloor\pm\lambda(d)\sum_{m≤x/d}\lambda(m).\tag{39.3}$$

Así para D≤x^(1−δ), δ>0 fijo,

$$\sum_{d≤D}\left|\sum_{n≤x,d|n}v_\pm(n)-\lfloor x/d\rfloor\right|\ll_\epsilon x^{1/2+\epsilon}D^{1/2}\ll x^{1-δ/2+\epsilon}.\tag{39.4}$$

La suma con v_+ es cero sobre los primos y la de v_- los duplica. Los dos modelos comparten datos de divisibilidad, incluso con errores agregados de ahorro de potencia casi hasta nivel uno. No representan los primos reales ni demuestran que RH, GRH o un teorema de tipo II sean lógicamente insuficientes para Goldbach. Precisamente identifican por qué no se puede usar (39.4) para transferir una cota de tipo I sola a una cota inferior prima. Véase la discusión general de paridad de Tao (2014) y el marco de rangos de tipo I/II de Ford–Maynard (arXiv:2407.14368).

## L91. Certificado de paridad sobre candidatos de Chen: alcance exacto

Para N par y n=N−p≥2, sea $\mathcal A_N=\{p<N:p\text{ primo},\ \Omega(N-p)\in\{1,2\}\}$. No se añade una restricción central sin justificar una versión de Chen con ese peso. Sea v(p) cualquier peso no negativo y defina $M=\sum_{p\in\mathcal A_N}v(p)$, $L=\sum_{p\in\mathcal A_N}v(p)\lambda(N-p)$. Entonces

$$\sum_{p\in\mathcal A_N,\,N-p\text{ primo}}v(p)=(M-L)/2.\tag{39.5}$$

Los cuadrados de primos tienen Ω=2 y signo +, igual que los semiprimos de factores distintos; no se los confunde con primos. Para v=1, Chen garantiza M>0 para todo N par suficientemente grande, pero no M>L. Una cota L≤(1−c)M, c>0 fijo, sería suficiente. Esta condición pide una información de paridad **sobre primos desplazados**, no sobre todos los enteros, y no se deduce de (39.3). Sin cuantificación, M>L para v=1 es equivalente a Goldbach en ese rango. No se presenta como solución. Los resultados de Mangerel, *On a Goldbach-Type Problem for the Liouville Function*, IMRN 2024, estudian patrones de λ(m)λ(N−m) sin exigir primalidad; no garantizan esta condición restringida. Este contraste permite descartar una transferencia indebida de la rigidez multiplicativa de λ al conjunto de Chen.

## Cierre de la ruta aritmética

La cota (39.2) sí controla una contribución negativa específica en la opción RH+BV con U casi sqrt N. La barrera de (39.4) explica por qué el paso pendiente debe ser una estimación que preserve la correlación con primalidad real, no otra mejora de datos puramente locales. O16 sigue abierta; tampoco se ha probado la cota de B_mixto ni eliminado excepciones.
