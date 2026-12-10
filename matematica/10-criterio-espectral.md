# 10. Un criterio direccional con margen positivo, sin centrar los ceros

Ronda 05. Este capítulo usa L7, la distribución acumulada de Mangoldt y ortogonalidad modular. No supone la hipótesis de cocientes para la reducción. Distinguir el criterio suficiente nuevo de la desigualdad más fuerte O1 de la versión 0.4.

Fijamos el mismo peso central de 8.1:

$$W(t)=[\max(0,1-36(t-1/2)^2)]^2\,1_{[1/3,2/3]}(t),\quad I=\int_0^1 W=8/45,\quad J=\int_0^1W(t)t(1-t)dt.$$

W es simétrica, no negativa, de clase C^1 y con segunda derivada débil acotada; $0<J\le I/4$. Las conclusiones se extienden a cualquier peso fijo no negativo, simétrico, con soporte compacto dentro de (0,1), acotado por 1 y de regularidad C^1; para el capítulo 11 se exige además segunda derivada débil integrable (o C infinito).

## L8. Descomposición exacta a error sublineal, con módulo fijo

Sea q un entero par fijo (puede ser cuadrado libre como antes), y N par. Escribimos

$$\mathcal A_q(N)=\{a\bmod q:(a,q)=(N-a,q)=1\},\qquad d_q(N)=|\mathcal A_q(N)|/q,\quad b_q=q/\varphi(q).$$

En este capítulo $b_q$ es un escalar, no la función periódica $b_q(m)$ del capítulo 5. Sea $M_q(m,N)$ el indicador de m mod q en $\mathcal A_q(N)$. Usando el Z_N(m) real de (9.2), defina la forma cuadrática espectral sin centrar

$$Q_{q,N}=\sum_{m=1}^{N-1}W(m/N)M_q(m,N)Z_N(m)Z_N(N-m).\tag{10.1}$$

Solo se usan m y N-m en el soporte central; Z_N se puede definir por la misma suma finita también para m=1, que no contribuye cuando N es suficientemente grande. Definimos

$$D_{q,N}=d_q(N)\left(b_q\beta_N I-\beta_N^2J\right).$$

Entonces, bajo GRH si q es arbitrario fijo, o solo bajo RH si q=2,

$$\boxed{R_{q,W}(N)=Q_{q,N}+ND_{q,N}+O_{q,W}(\sqrt N\log^2 N).}\tag{10.2}$$

Aquí $R_{q,W}(N)=\sum_m W(m/N)M_q(m,N)\Lambda(m)\Lambda(N-m)$, como en 5.2. La fórmula es una identidad asintótica uniforme en los pares N con q y W fijos. No se ha demostrado uniformidad para q creciente.

**Demostración.** Ponga t=m/N y $b(m)=\beta_N t$. Por (9.4), $Z_N(m)=b(m)-\Lambda(m)+O(N^{-3})$. En el soporte central $|Z_N(m)|\ll\log N$. Al multiplicar y sumar se tiene

$$R_{q,W}=Q_{q,N}+\sum_m WM_q[b(m)\Lambda(N-m)+b(N-m)\Lambda(m)]-\sum_m WM_q b(m)b(N-m)+O_W(N^{-2}\log N).$$

Por GRH, cada residuo unitario mod q satisface $\psi(x;q,a)=x/\varphi(q)+O_q(\sqrt x\log^2(2x))$. Para q=2 basta RH y retirar las potencias de 2. Sumación parcial contra W(t)t y W(t)(1-t), cuyas variaciones están uniformemente acotadas (beta_N<1/3), permite reemplazar cada Lambda en los términos cruzados por la densidad b_q en los residuos permitidos, con error $O_{q,W}(\sqrt N\log^2N)$. El total de las dos sumas cruzadas es entonces $\sum_m WM_q b_q\beta_N=N d_q b_q\beta_N I+O_{q,W}(\sqrt N\log^2 N)$, por una suma de Riemann en cada residuo. El último término es $N d_q\beta_N^2 J+O_{q,W}(1)$. Esto prueba (10.2). QED.

## P4. Criterio de positividad finito bajo RH

Especializar q=2: $d_2=1/2$, $b_2=2$, por lo que

$$D_{2,N}=\beta_N I-\tfrac12\beta_N^2 J\ge\frac{23}{192}I>\frac I{10}.\tag{10.3}$$

En efecto, $J\le I/4$ y beta_N>=1/8, beta_N<=1/3 implican $D_{2,N}\ge\beta_N I(1-\beta_N/8)\ge(1/8)(23/24)I$. Así, una condición suficiente para Goldbach eventual es

$$\boxed{Q_{2,N}\ge-\frac{I}{20}N\quad\text{para todos los pares N suficientemente grandes}.}\tag{O5}$$

Bajo RH y O5, (10.2) y L1 (pérdida por potencias primas, $O(\sqrt N\log^2N)$) dan para el conteo ponderado de primos propiamente dichos, y por tanto para G(N),

$$G(N)\ge\frac I{20}N-O_W(\sqrt N\log^2 N)>0$$

para todos los pares suficientemente grandes. La misma conclusión seguiría de $Q_{2,N}\ge0$ o de $Q_{2,N}\ge-o(N)$ uniforme. **Ninguna de estas desigualdades se ha demostrado a partir de RH, GRH o Montgomery.** No hay un umbral numérico auditado ni cobertura finita nueva.

## Relación con la meta histórica

De (5.2) y (10.2), con q=2,

$$C_{2,W}(N)=Q_{2,N}+(D_{2,N}-2I)N+O_W(\sqrt N\log^2 N).\tag{10.4}$$

El objetivo (5.4) antiguo, $C_{2,W}\ge-(2C_{tw}I-c)N$, es más exigente que lo necesario, porque el término principal exacto para q=2 es 2IN, no $2C_{tw}IN$. Basta $C_{2,W}\ge-(2I-c)N$ para algún c>0 fijo (con el error sublineal). O5 demuestra esta última condición *si se demuestra O5*, pero no implica automáticamente (5.4). Para la meta antigua se requeriría una cota inferior de Q del orden de $[(2-2C_{tw})I+c-D_{2,N}]N$, con margen para el error. El preprint Gou–Wang–Xu, bajo hipótesis adicionales, sigue proporcionando la transferencia de v0.4. No hemos deducido esa hipótesis.

## Verificación negativa: h>=0 no basta

La forma de (10.1) es una correlación reflejada, no una norma. Sea $N\ge 12$ par y elija un espectro de juguete simétrico con frecuencias $\pm\gamma$ y coeficientes iguales positivos, donde $\gamma=\pi/(2\log(N/2))$. Su vector es proporcional a $\sqrt m\cos(\gamma\log m)$. En $N/3<m<N/2$ el coseno es positivo; en $N/2<m<2N/3$ es negativo; en el centro es cero. Para pares distintos del centro que estén en el soporte, el producto reflejado es negativo. En todo N suficientemente grande hay m impar no central con W(m/N)>0. Luego la forma cuadrática para q=2 es estrictamente negativa, aunque los coeficientes espectrales sean positivos y los exponentes tengan parte real 1/2.

Este ejemplo no usa los ceros verdaderos de zeta y no refuta O5 para ellos. Demuestra únicamente que una prueba basada en la no negatividad de h y la realidad de las frecuencias no es válida. Incluso el tamaño de las frecuencias y su distribución no pueden ignorarse. Para los ceros reales, Cauchy–Schwarz da la cota inferior trivial $Q_{2,N}\ge-\sum_{m\,impar}W(m/N)Z_N(m)^2$, de orden O(N log N) por (9.4) y $\sum_{m<N}\Lambda(m)^2\ll N\log N$. No proporciona el margen de O5.
