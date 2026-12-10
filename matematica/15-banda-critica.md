# 15. Concentración de las interacciones en una banda crítica

Ronda 07. Se conservan exactamente la ventana g, su transformada h, T, W, J y la suma F_N de los capítulos 09 y 14. No se modifica el conteo de Goldbach. En este capítulo MC significa la **versión fuerte** de Montgomery, no solo la ley local de diferencias normalizadas. Se distingue qué se deduce de RH sin asumir MC.

## L20. Control de energía por bandas y pérdida de dos derivadas de la ventana

Escribamos L=log N. Sea R una potencia de dos, R>=1, y defina el bloque real

$$Z_R(x)=\sqrt{x}\sum_{R<|\gamma|\le 2R,\ |\gamma|\le T}h(\gamma)e^{i\gamma\log x}.$$

Para el primer bloque se incluyen las alturas <=2, si las hay. La norma continua es $\|Z\|_W^2=\int_0^N W(x/N)|Z(x)|^2dx$. Se usarán los bloques hasta T, con el último posiblemente incompleto. La siguiente función no es la suma F_N del capítulo 14:

$$\mathcal M(X,U)=\sum_{0<\gamma,\eta\le U}X^{i(\gamma-\eta)}\frac4{4+(\gamma-\eta)^2}.$$

Con $v=\log(x/N)$ y $D_U(v)=\sum_{0<\gamma\le U}N^{i\gamma}e^{i\gamma v}$, la identidad de Fourier

$$\int_{\mathbb R} e^{-2|v|}|D_U(v)|^2dv=\mathcal M(N,U)$$

es exacta. Por el conteo local (12.1), $\mathcal M(N,U)\ll U\log^2(2U)$ incondicionalmente para U>=2. Basta sumar el peso $(1+|\gamma-\eta|)^{-2}$ en intervalos de longitud uno alrededor de gamma y tomar módulos. Bajo RH, el teorema de Montgomery–Goldston da $\mathcal M(N,U)\ll U\log(2U)$ para N<=U<=N² (de hecho existe un rango mayor). Bajo RH y MC fuerte, la misma cota vale para $\sqrt N\le U\le N^2$, por el rango uniforme $U\le N\le U^2$ de MC cuando U<=N. Solo se necesita esta cota superior, no la asintótica completa.

Defina $M_R=R\log^2(2R)$ en general; se puede sustituir por $R\log(2R)$ si R>=N bajo RH, o si R>=sqrt(N) bajo RH+MC fuerte. En todos estos casos $\sup_{R\le U\le2R,\ U\le T}\mathcal M(N,U)\ll M_R$; también en el extremo inferior del bloque. La excepción del primer bloque se absorbe en la constante. Si T=O(N log N), T<=N² para N suficientemente grande.

**Lema de la ventana.** La construcción exacta del capítulo 09 satisface

$$\|g\|_1\ll N^{-1},\qquad \|g''\|_1\ll N.$$

En efecto, $f=1_{[-a,a]}*p$, donde p es una densidad de probabilidad (la convolución k veces de una uniforme). Su derivada débil es la diferencia de dos traslaciones de p, de norma L1 <=2. Por tanto $g''=f'*f'/\int f²$ en el sentido de distribuciones y $\|g''\|_1\le4/\int f²\ll N$. Esto evita una pérdida en k. En particular, tanto $h(\gamma)=\int g(u)e^{i\gamma u}du$ como $h(\gamma)=-\gamma^{-2}\int g''(u)e^{i\gamma u}du$ son válidos, la segunda para gamma no nulo.

En el espacio de Hilbert $L²(e^{-2|v|}dv)$, toda suma de frecuencias positivas en (R,U] tiene norma $O(\sqrt{M_R})$, por la diferencia $D_U-D_R$. Una traslación v->v+u cambia la norma por un factor a lo sumo $e^{|u|}$; aquí |u|<=Delta. Minkowski aplicado a la integral de g da $O(N^{-1}\sqrt{M_R})$ para la suma ponderada por h. En la representación con g'', sumación parcial de Abel para el peso monótono gamma^-2 sobre (R,2R] da una norma $O(R^{-2}\sqrt{M_R})$ antes de integrar g''. Se obtiene así $O(NR^{-2}\sqrt{M_R})$. Estas dos estimaciones no requieren controlar la variación absoluta de h sobre una banda larga. La suma de frecuencias negativas es la conjugada de la positiva, por lo que su inclusión cuesta a lo sumo un factor dos en norma.

El cambio x=Ne^v da $\|Z_R\|_W²=N²\int W(e^v)e^{2v}|\sum h(\gamma)N^{i\gamma}e^{i\gamma v}|²dv$. El peso es compacto y está dominado por una constante por $e^{-2|v|}$. Concluimos

$$\boxed{\|Z_R\|_W^2\ll_W N^2\min(N^{-2},N^2/R^4)M_R.}\tag{15.1}$$

La estimación para R>=N bajo RH es, en particular, $O_W(N^4\log(2R)/R³)$. Para R<=N es $O_W(R\log²(2R))$ sin MC, y $O_W(R\log(2R))$ para R>=sqrt(N) si se adopta MC fuerte. QED.

## L21. Interacciones entre bandas lejanas: cota absoluta polilogarítmica

En la forma continua $V_N=\int W(x/N)Z_N(x)Z_N(N-x)dx$, agrupe ambos espectros en bandas diádicas. Si sus índices difieren en al menos tres, la razón de las magnitudes de los dos ceros es >=4. Para cualquier combinación de signos, con M=max(|gamma|,|eta|), la fase $\gamma\log t+\eta\log(1-t)$ tiene $|\phi'|\gg M$ en [1/3,2/3]. En efecto, en signos iguales la contribución de la magnitud mayor es >=1.5M y la otra <=3M/4; en signos opuestos no hay cancelación. Las derivadas superiores son O(M). Dos integraciones por partes, gracias a que W y W' se anulan en los extremos, dan $|\mathcal I_0(\gamma,\eta)|\ll_W(1+M)^{-2}$.

En el bloque con magnitud máxima comparable a R, hay O(R² log²(2R)) parejas (incluyendo todas las magnitudes menores y ambos signos). Por (9.1), $N²|h(\gamma)h(\eta)|\ll1$. La contribución absoluta de esas parejas lejanas es O_W(log²(2R)); sumar sobre las O(log N) bandas da

$$\boxed{|V_{\rm lejano}(N)|\ll_W (\log N)^3.}\tag{15.2}$$

La cota vale para cualquier subconjunto de tales parejas. No se usa MC ni cancelación entre ceros. Este argumento permite tratar los bloques de borde directamente, sin Cauchy–Schwarz contra toda la energía $O(N\log N)$ del espectro.

## P8. Banda crítica más estrecha: nuevas cotas inferiores de los bloques retirados

Sea A_N una potencia de dos comparable a $N/L^{5/2}$ y B_N^* una potencia de dos comparable a $N L^{1/2}$. Aquí B_N^* es un extremo espectral, no la masa B_N de la ventana. Si se adopta además MC fuerte, se puede elegir $A_N\asymp N/L^{3/2}$. Redondear a una potencia de dos hacia abajo cambia las estimaciones solo por factores absolutos. Para N suficientemente grande se cumple Y<A_N<B_N^*<T, donde Y es el corte de v0.6.

Sea $V_N^{\rm crit}$ la misma forma que V_N, reteniendo solo $A_N<|\gamma|,|\eta|\le B_N^*$. La diferencia consiste en parejas donde por lo menos una banda se halla fuera del intervalo. Las bandas lejanas ya cuestan O(log³N) por L21. Para bandas iguales o vecinas (diferencia de índices <=2), la reflexión x->N-x preserva la norma por simetría de W, y

$$\left|\int W Z_R(x)Z_S(N-x)dx\right|\le\|Z_R\|_W\|Z_S\|_W\le\tfrac12(\|Z_R\|_W²+\|Z_S\|_W²).$$

Cada banda tiene un número acotado de vecinas. Las parejas retiradas de este tipo solo involucran bandas hasta una constante por A_N o desde una constante por B_N^*. Sumar (15.1) geométricamente da, para las bajas, $O_W(A_N L²)$ bajo RH, o $O_W(A_N L+\sqrt N L²)$ bajo RH+MC (se usa el conteo trivial por debajo de sqrt(N)). Para las altas, todas las bandas pertinentes tienen R>=N eventualmente; bajo RH, sin MC, se obtiene $O_W(N^4 L/(B_N^*)³)$. Con las elecciones anteriores ambas cotas son $O_W(N/\sqrt L)$. Así

$$\boxed{V_N=V_N^{\rm crit}+O_W(N/\sqrt{\log N}).}\tag{15.3}$$

Esta es una estimación de ambos signos de los bloques descartados, por tanto también una cota inferior. Para una banda más flexible se pueden usar A_N~N/(L² r(N)) bajo RH, A_N~N/(L r(N)) bajo MC fuerte, y B_N^*~N(L r(N))^{1/3}, con r(N)->infinito lentamente y r(N)<=L, obteniendo O(N/r(N)) más términos menores. En particular no se necesita MC para retirar la cola alta.

Defina F_N^crit como la suma exacta (14.2) con la restricción adicional $A_N<\gamma,\eta\le B_N^*$. Se mantienen las condiciones de razón, D_s, h y fase; no se reemplazan ceros reales por una malla. Las estimaciones de (14.3) para signos opuestos, banda diagonal y error de fase estacionaria son válidas para cualquier subconjunto de parejas. Por tanto $V_N^{\rm crit}=F_N^{\rm crit}+O_W(\mathcal R(N))$, sin un nuevo problema de truncación. Junto con (15.3) y (14.3),

$$\boxed{F_N=F_N^{\rm crit}+O_W(N/\sqrt{\log N}).}\tag{15.4}$$

Se usa que $\mathcal R(N)=O(N/\sqrt{\log N})$ asintóticamente. No se han calculado las constantes efectivas ni se supone que el régimen asintótico empiece en un rango pequeño.

El criterio suficiente queda

$$G(N)\ge F_N^{\rm crit}+JN/64-O_W(N/\sqrt{\log N}),\qquad F_N^{\rm crit}\ge-JN/128\ \Longrightarrow\ G(N)>0\text{ eventualmente}.$$

La segunda desigualdad sigue abierta. La primera es consecuencia de P7 y (15.4) bajo RH (o RH+MC si se usa el corte inferior más fuerte). La cota inferior ya disponible para el bloque crítico es $-(J/64+o(1))N$, no una mejora en el coeficiente lineal. La novedad es localizar la parte que falta. Una cota de energía por sí sola no prueba el signo de la interacción bilineal dentro de esa banda.

## Referencias y auditoría

- D. A. Goldston, S. M. Gonek, A. E. Özlük y C. Snyder, *On the Pair Correlation of Zeros of the Riemann Zeta-Function*, Proc. London Math. Soc. 80 (2000), 31–49. https://doi.org/10.1112/S0024611500012211 . El resumen distingue el rango demostrado |alpha|<=1 del conjetural |alpha|>=1.
- A. Kandhil, A. Languasco, P. Moree, *Pair correlation of zeros of Dirichlet L-functions: a possible path towards the conjectures of Chowla, Elliott-Halberstam and Montgomery*, https://doi.org/10.1007/s00208-026-03383-y , introducción, ecuaciones (2)–(3). Se usa únicamente la cota superior de la función de pares de zeta en los rangos indicados. La cota fuerte se mantiene como hipótesis.
- El control de g'', la traslación en norma, la suma de bandas lejanas y la transferencia a F_N^crit se desarrollan aquí; no se reivindica que sean nuevos en la literatura. RH se conserva como hipótesis, sin afirmar su resolución.
