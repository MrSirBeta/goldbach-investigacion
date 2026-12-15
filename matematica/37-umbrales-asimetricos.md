# 37. Umbrales asimétricos y mejora del error determinista

Ronda 16, ciclos 161–180. Se usa L82 del capítulo 36 y las identidades de Vaughan del capítulo 24. Se conserva el peso exacto w_N; no se cambia la función G ni se supone Goldbach. Se distinguen dos rutas: la lineal bajo GRH de este capítulo, y la ruta cuadrática anterior con U=V=N^(1/5), que sigue abierta. Las cotas de una ruta no se insertan automáticamente en la otra.

## P32. Error uniforme para umbrales libres

Bajo GRH, los capítulos 22 y 24 dan, para U,V≥2, UV<N/4 y umbrales en rango polinómico,

$$P_U(N)=D_NN\mathfrak S(N)+O_{W,\epsilon}(N^{1+\epsilon}U^{-1/2}+U\sqrt N\log^3 N),$$
$$J_{U,V}(N)=O_{W,\epsilon}(N^{1+\epsilon}U^{-1/2}\log(2V)+UV\sqrt N\log^3 N).$$

En P_U se aplica la estimación de θ en progresiones reducidas bajo GRH, uniforme en q≤U; la variación de $w_N(x/N)\log((N-x)/d)$ es O(log N). La cola de A_N y B_N en L42 aporta el primer error. En J se usa (24.4), (24.6). Para verificar (24.5) nótese que si p|a entonces φ(ap^j)=φ(a)φ(p^j)p/(p−1), y el conjunto μ(a)≠0 contiene sólo a=pa', (a',p)=1; el término de corrección tiene signo positivo al extraer el factor μ(p)=-1. No es necesario asumir U=V. Ambos términos que provienen de $P_U-J$ se conservan; J no se descarta por ser de signo favorable.

Sea $\mathcal Z_{U,V}(N)=\sum_{I,J}\sum_t\beta_V(t)Z_0(t)$, construido con los umbrales indicados, **sin** recortar todavía conductores. Por (24.2), (36.7) y L27,

$$\boxed{R_\star(N)=D_NN\mathfrak S(N)-\mathcal Z_{U,V}(N)+O_{W,g,\epsilon}(N^{1+\epsilon}U^{-1/2}+UV\sqrt N N^\epsilon+N^{1/2+\epsilon}).}\tag{37.1}$$

En particular la misma expresión con un error inferior da G(N)≥R_star(N)−O(sqrt N log N). Es una identidad con residuo, no una cota inferior positiva del conteo. El término $N/\sqrt V$ de la ruta anterior desaparece para este objetivo lineal. No se requiere restar por segunda vez el fondo b_N de (24.7): (36.7) se refiere directamente a B.

## L83. Optimización del exponente y dos opciones

Para U=floor(N^a), V=floor(N^b), a,b>0 y a+b<1/2, el exponente de error en (37.1), sin epsilon, es

$$E(a,b)=\max\{1-a/2,\ 1/2+a+b\}.$$

Para b fijo en (0,1/2), el mínimo en a se obtiene cuando ambas rectas se cruzan, a=(1−2b)/3, con $E=5/6+b/3$. En particular a=3/10, b=1/20 produce $E=17/20$, frente al 9/10 de (33.4). Los dos factores siguen creciendo como potencias de N, aunque la longitud mínima de t baja a N^(1/20). No se usa O14 con los mismos parámetros ni se obtiene su estimación de energía de (37.1).

Una variante con más flexibilidad es U=floor(N^(1/3)), V=ceil((log(2N))^2). Para N grande, V<U, UV=o(sqrt N) y ambos umbrales tienden a infinito. El coste logarítmico se absorbe en N^epsilon. Resulta

$$\boxed{G(N)\ge D_NN\mathfrak S(N)-\mathcal Z_{U,V}(N)-O_{W,g,\epsilon}(N^{5/6+\epsilon}).}\tag{37.2}$$

Este exponente coincide con la ruta de Möbius de v0.10; la ventaja aquí es conservar la estructura bilineal y espectral de Vaughan con dos umbrales crecientes. El rango de la variable exterior t puede ser polilogarítmico; la estimación L1 de capítulo 36 y las ventanas Gevrey siguen siendo válidas, pero las antiguas estimaciones cuadráticas que exigían S,L≥N^(1/5) no se trasladan sin revisión. No se afirma que esta variante reduzca el tamaño real de $\mathcal Z$.

## O15. Nuevo criterio suficiente lineal

Con la variante logarítmica, sería suficiente una cota uniforme para todo N par grande

$$\boxed{\mathcal Z_{U,V}(N)\le D_NN\mathfrak S(N)-N^{5/6+\eta},\qquad 0<\eta<1/6.}\tag{O15}$$

Tome epsilon<eta y use (37.2). Con la variante de dos potencias se sustituye 5/6 por 17/20 y 1/6 por 3/20. El residuo depende de los nuevos parámetros; no es correcto comparar los umbrales de error manteniendo el antiguo residuo Z^rest de v0.15 fijo. O15 sigue abierta. Se trata de una mejora del error de reducción, no de un avance que por sí mismo garantice positividad en un nuevo N.

## L84. Bloques pequeños en la variable de Möbius: una evaluación directa

Fijemos u~S, t~L con SL~N, u>U, t>V; intervalos de t y u recortados independientemente. Usamos la identidad exacta

$$\beta_V(t)=\log t-\sum_{b\le V,\,b|t}\Lambda(b).\tag{37.3}$$

Con u fijo, la primera suma sobre t es una suma de pesos primos en la progresión m≡N mod u con test $w_N(m/N)\log((N-m)/u)1_{(N-m)/u\in I_L}$. Su supremo y variación en m son O(log N), incluso con extremos recortados. En el término b|t, el módulo es ub y el test carece de log t; el intervalo en m es el mismo. Si $(ub,N)>1$ y ub<N/4, el peso primo es cero, por soporte. Para el rango $SV=o(N)$, esto se cumple uniformemente. Bajo GRH la suma de errores sobre u,b es $O_{W,\epsilon}(SV\sqrt N N^\epsilon)$, contando todos los b (no hace falta ahorrar usando los b con Λ(b)≠0).

Los principales son de la forma $\sum_u\mu(u)I(u)/\varphi(ub)$ sobre (u,N)=1 con (b,N)=1, donde

$$I(u)=\int_0^N w_N(x/N)1_{(N-x)/u\in I_L}\,dx$$

o el análogo con log t. En u~S, sup y variación son O(N) (O(N log N) con log t), ya que los extremos son funciones monótonas de u y $w_N$ es acotado; dentro del intervalo común la variación del log u también es O(1). Para u libre de cuadrados,

$$\frac{u\varphi(b)}{\varphi(ub)}=\prod_{p|u,\,p\nmid b}(1+1/(p-1))=\sum_{h|u,\,(h,b)=1}\frac{\mu^2(h)}{\varphi(h)}.$$

La demostración de (36.6) con sumación parcial adicional para 1/u da $O(N^{1+\epsilon}S^{-1/2}/\varphi(b))$ por principal (con log N absorbido). Como $\sum_{b\le V}\Lambda(b)/\varphi(b)\ll\log(2V)$, se concluye

$$\boxed{|B_{I,J}(N)|\ll_{W,\epsilon}N^{1+\epsilon}S^{-1/2}+SV\sqrt N N^\epsilon.}\tag{37.4}$$

Es uniforme bajo GRH y no necesita una hipótesis de dos primos. Para U=N^(1/3), V=log² N, se pueden retirar todos los bloques S≤N^(1/3+δ), 0<δ<1/6, pagando $O(N^{5/6+δ+\epsilon})$ al sumar. Es un intercambio entre reducción de rango y error; no se acumula ese ahorro con un cambio idéntico de U. No permite retirar la región S≈sqrt N con ahorro de potencia. Para un intervalo más largo, la estimación absoluta de los errores de progresiones sería demasiado grande.

## L85. Alternativa RH+BV con casi todo el rango pequeño de u eliminado

Para cualquier A>0 elija B suficientemente grande en Bombieri–Vinogradov y V=ceil(log²(2N)), $U=\lfloor\sqrt N/(\log(2N))^{B+3}\rfloor$. Entonces UV≤sqrt N/log^B N para N grande. Las pruebas de L43, L47, L48 (con BV aplicado al máximo en clases reducidas y extremos) dan bajo RH ordinaria

$$R_\star(N)=D_NN\mathfrak S(N)+B_{U,V}(N)+O_{W,A}(N/\log^A N).\tag{37.5}$$

El error de cola $NU^{-1/2}N^\epsilon=o(N/\log^A N)$, y el peso de J≤log N se absorbe eligiendo B para A+2. No se requiere GRH para (37.5); si se representa B mediante ceros de Dirichlet sí se necesita GRH para (36.7). Ahora u>sqrt N/(log N)^(B+3) y t≤O(sqrt N (log N)^(B+3)), no ambos cerca de sqrt N. Esto favorece el estudio de pocos factores muy grandes de Möbius, pero el control puntual del residuo permanece abierto. Es una alternativa con error logarítmico, no una mejora de potencia respecto de (37.2).
