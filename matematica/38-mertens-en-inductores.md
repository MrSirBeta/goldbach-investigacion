# 38. Cancelación de Möbius entre módulos con un mismo inductor

Ronda 16, ciclos 181–200. Se trabaja con el criterio lineal (37.1) y, cuando se indique, con la ruta de dos potencias. Los espectros se recortan por bandas comunes H<|γ|≤2H (o la banda central |γ|≤1 con H=1), y por un corte común T=C L log² N como en L70. Las estimaciones son condicionales a GRH; no se supone independencia de ceros ni se deduce un resultado puntual de un promedio sobre N.

## L86. Agrupación antes de tomar valores absolutos

Sea q el conductor de un carácter primitivo ξ. Sólo contribuyen u libres de cuadrados con q|u, (u,N)=1, de modo que q es libre de cuadrados y (q,N)=1; los demás conductores tienen contribución nula. Escriba u=qj, (j,qN)=1. El valor $\overline{\chi(N)}=\overline{\xi(N)}$ es independiente de j. Por la unicidad del inductor y la multiplicación de Möbius,

$$\sum_{u:q|u}\frac{\mu(u)w_u(t)}{\varphi(u)}K_{u,t}(\rho)
=\mu(q)\frac q{\varphi(q)}\sum_{j\sim S/q,(j,qN)=1}\mu(j)\frac j{\varphi(j)}w_{qj}(t)\frac{K_{qj,t}(\rho)}{qj}.\tag{38.1}$$

Los cortes del intervalo J_S se mantienen. Esta fórmula agrupa las repeticiones del mismo cero del mismo inductor, sin confundir ceros de caracteres distintos que eventualmente compartan ordenada. Si el corte de altura cambia con u, se debe recortar el intervalo j o usar una banda común; usamos esta última opción.

En el soporte,

$$\frac{K_{u,t}(1/2+i\gamma)}u=\int g(z)(N-u(t-z))^{-1/2+i\gamma}\,dz.$$

Su sup es O(N^-1/2), y su variación respecto de u~S en la región central es O((1+|γ|)N^-1/2): derive el integrando, use |t-z|=O(L), $N-u(t-z)\asymp N$ y la longitud O(S). El peso w_u(t) tiene sup y variación O(1), y se anula fuera de la región central; se integra sólo allí. El cambio de variable u=qj no altera la variación total. No se necesita que el test sea dos veces diferenciable.

## L87. Ahorro para alturas pequeñas

Bajo RH, (36.6) aplicado al entero qN y la expansión j/φ(j) dan sumas parciales de $\mu(j)j/\varphi(j)1_{(j,qN)=1}$ acotadas por $O_{\epsilon}(\sqrt{S/q}N^\epsilon)$ en j≤O(S/q); q≤2S, incluso S/q de orden uno. Sumación parcial en (38.1) da por cero de ξ

$$\left|\sum_{u:q|u}\frac{\mu(u)w_u(t)}{\varphi(u)}K_{u,t}(\rho)\right|\ll_{W,g,\epsilon}\frac{\sqrt{S/q}}{\sqrt N}(1+|\gamma|)N^\epsilon.\tag{38.2}$$

La fase ξ(N) tiene módulo uno. El conteo local de ceros da O(H log N) por carácter en la banda y el número de caracteres primitivos mod q es a lo sumo q. Sumando (38.2) y usando $\sum_{q\le Q}\sqrt q\ll Q^{3/2}$, se obtiene, con H≥1,

$$\boxed{|Z_{0,H}^{\le Q}(t)|\ll_{W,g,\epsilon} Q^{3/2}H^2L^{-1/2}N^\epsilon.}\tag{38.3}$$

Esta cota puntual en t (no en N promediado) lleva a

$$\boxed{\left|\sum_t\beta_V(t)Z_{0,H}^{\le Q}(t)\right|\ll_{W,g,\epsilon}Q^{3/2}H^2\sqrt L N^\epsilon.}\tag{38.4}$$

La cota de energía de la versión 0.15 sigue disponible para el mismo bloque: $O(Q\sqrt{NH}(1+H/L)^{-A}N^\epsilon)$. En H≤L, (38.4) mejora esa cota cuando $QH^3<S$, con margen de potencia si se impone $QH^3≤SN^{-δ}$. No es mejor para la banda alta H≈L. La mejora viene de sumar μ sobre los módulos inducidos con fase de variación pequeña, no de postular cancelaciones entre funciones L diferentes. El mismo argumento da norma l2 ≤ Q^(3/2)H² N^epsilon en la banda, pero aquí sólo se utiliza el límite firmado.

## P33. Corte combinado, manteniendo el error 5/6

Para la variante U=N^(1/3), V=log² N, elija por banda un umbral Q_H como el máximo de dos cortes, cada uno limitado por el mayor módulo del bloque, y redondeado hacia abajo:

$$Q_1=N^{1/3}H^{-1/2}(1+H/L)^2,\qquad Q_2=(N^{5/6}/(H^2\sqrt L))^{2/3}.$$

Si ambos son menores que 1, se puede retirar sólo conductor 1 por (33.3) y $N/\sqrt S\ll N^{5/6}$, pues S≥U. Elija la cota correspondiente al corte mayor; no se agregan dos conjuntos de caracteres superpuestos ni dos errores para la misma banda. Todas las bandas y bloques se suman con coste polilogarítmico. Esto prueba bajo GRH

$$\boxed{G(N)\ge D_NN\mathfrak S(N)-\mathcal Z^{\rm nuevo}_{>Q_H}(N)-O_{W,g,\epsilon}(N^{5/6+\epsilon}).}\tag{38.5}$$

En balance L≈S≈sqrt N, H=N^b≤L, los exponentes de Q_1 y Q_2 son 1/3−b/2 y 7/18−4b/3. Q_2 domina para b<1/15; para H=O(1), amplía el corte N^(1/3) a N^(7/18). Para la versión con U=N^(3/10), V=N^(1/20) y error 17/20, los cortes son $N^{7/20}H^{-1/2}(1+H/L)^2$ y $(N^{17/20}/(H²\sqrt L))^{2/3}$; en balance a altura constante el segundo llega a N^(2/5). No se cambia la altura de los ceros de conductor grande en la banda crítica. Para b alto se conserva Q_1.

## L88. Prueba de derivada en la suma exterior: qué aporta y qué no

En (37.3), la parte sobre b|t tiene paso b. Fijados u,z y γ con |γ|≈H≥1, la fase $\gamma\log(N-u(t-z))$ en t=bk tiene segunda derivada de módulo comparable a $Hb²/L²$ en toda región central. La prueba discreta de segunda derivada de Van der Corput da para sumas parciales en k

$$O(\sqrt H+L/(b\sqrt H))$$

(o la cota trivial por el número de k). En caso de intervalo vacío no hay contribución; b≤V≤L en bloques admisibles salvo constantes. Al integrar el test y usar sumación parcial, los factores de log t y Λ(b) cuestan logaritmos. Chebyshev da $\sum_{b≤V}\Lambda(b)\ll V$, $\sum_{b≤V}\Lambda(b)/b\ll\log(2V)$. Por tanto, **para un solo cero**,

$$\left|\sum_t\beta_V(t)w_u(t)K_{u,t}(1/2+i\gamma)\right|\ll_{W,g}\frac u{\sqrt N}\log^C(2N)(V\sqrt H+L/\sqrt H).\tag{38.6}$$

El caso de altura cero se trata por la cota trivial; no se divide por cero. Esta estimación admite resonancias discretas (no se reemplaza la suma por la integral), pero al sumar valores absolutos sobre O(H log N) ceros por carácter y todos los módulos, da $\ll N^\epsilon S²/\sqrt N (VH^{3/2}+L\sqrt H)$. En balance a H≈L≈sqrt N el segundo término tiene escala N^(5/4), demasiado grande para o(N); el primer término también debe controlarse. Se ha calculado el coste, no una cota inferior del valor real. En alturas bajas, el ahorro reproduce a lo sumo las escalas de las cotas previas sin cancelación entre caracteres. No se declara resuelta O14/O15 por (38.6).

## O16. Frontera refinada

Para el nuevo residuo de (38.5), la condición suficiente lineal es

$$\mathcal Z^{\rm nuevo}_{>Q_H}(N)\le D_NN\mathfrak S(N)-N^{5/6+\eta},\quad 0<\eta<1/6.$$

La desigualdad permanece abierta. Si se usa el corte con dos potencias, se reemplaza 5/6 por 17/20. Se han eliminado términos deterministas y ampliado un subconjunto de conductores de baja altura. No se ha demostrado una nueva cota inferior global ni se ha reducido el conjunto excepcional. O14 con los parámetros antiguos sigue siendo una vía paralela, no una consecuencia de esta ronda.
