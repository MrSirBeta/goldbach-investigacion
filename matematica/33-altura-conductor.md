# 33. Corte conjunto de alturas y conductores, sin máscara exterior

Ronda 15, ciclos 111–119. Se conserva el test Gevrey de L64, el peso w_N de L25, la identidad de Vaughan y el bloque de L57. Todos los resultados analíticos que usan ceros se entienden bajo GRH. Se obtienen ahorros uniformes por bloques, no una cota de Goldbach.

## L69. Eliminar la máscara exterior por la identidad aritmética

Para N suficientemente grande, u,t=o(N) en todos los bloques: u,t<=O(N^(4/5)). En el soporte de w_u(t), m=N-ut pertenece a [N/4,3N/4]. Si (t,N)>1, un primo p común divide m, y p<=t<N/4<=m. Por tanto m no puede ser primo. Así $a_p(m)=0$ en todas las clases exteriores prohibidas. Se puede trabajar con

$$F_0(t)=\sum_{u\in J_S,(u,N)=1}\mu(u)w_u(t)a_p(N-ut)=F(t)$$

para todos los t enteros del bloque, sin $1_{(t,N)=1}$ en la fórmula de F_0. La condición (u,N)=1 se mantiene; de lo contrario la ortogonalidad (29.1) no se aplica como está escrita. La posible potencia de un primo que divide N no se descarta dentro de Λ; sí se descarta dentro de a_p, y se controla como error de potencias.

En (29.4), omita la máscara exterior y use (29.2) para todos t del bloque. Denote $Z_0(t)$ esa suma no enmascarada. Se conserva

$$F_0=-Z_0+E_0,\qquad \|E_0\|_2\ll_{W,g,\epsilon}\sqrt L S N^\epsilon(1/S+1/L+1/\sqrt N)^{1/2}.\tag{33.1}$$

La prueba de (29.5) no necesitaba restringir t: el polo se controla por (28.2) con r=1 para todo t; la disjunción de ventanas por u y la cota de multiplicidades τ(N-p^j) para las potencias son válidas sin máscara; ceros triviales y truncación tienen las mismas cotas. En particular (33.1) permite reemplazar el residuo lineal por $\sum_t\beta_V(t)Z_0(t)$ pagando O(N^(9/10+ε)), porque S,L>>N^(1/5). Se pueden estudiar las interacciones espectrales sobre t entero de paso 1. Esto no dice que los sumandos espectrales individuales se anulen en las clases prohibidas; sólo F_0 lo hace, y la suma total Z_0 lo aproxima con (33.1). No se suprime la máscara de los caracteres en N ni se cambia el objetivo de Goldbach. Eliminarla en un Gram parcial sin reconstrucción no habría sido válido.

## L70. Energía de una banda de alturas: dependencia explícita en H

Sea $\Gamma_{\chi,H}$ cualquier subcolección de ceros del inductor primitivo χ de conductor q<=N, independiente de t y u dentro del bloque, contenida en $H<|\gamma|\le2H$ para H>=1 (se usa H=1 también para la banda central |γ|<=1, separándola de la banda (1,2]). Incluye multiplicidades. Sea $V_{u,\chi,H}(t)=\sum_{\gamma\in\Gamma_{\chi,H}}K_{u,t}(1/2+i\gamma)$, usado sólo en t centrales con m comparable a N. Para cualquier A fijo positivo,

$$\boxed{\left(\sum_{t:\,N-ut\in[N/4,3N/4]}|V_{u,\chi,H}(t)|^2\right)^{1/2}\ll_{g,A}\sqrt{uH}\,(1+H/L)^{-A}\log(2N)}\tag{33.2}$$

uniformemente para H<=C_A L log²(2N). Constantes dependientes de comparabilidad LS~N y u~S. Prueba: repetir (30.3) con una banda. El número de ceros es O(H log N), por conteo local; para cada γ la suma de $(1+|\gamma-\eta|)^{-2}$ sobre η es O(log N), pues q<=N y las alturas son polinómicas. Con exponente a de decaimiento suficientemente grande, el Gram integral de (30.2) queda acotado por $u^2 H (1+uH/N)^{-2A}\log^2 N$. El mismo argumento con g' y $\partial_x V_g=-u^{-1}V_{g'}$ acota la energía de la derivada por $H(1+uH/N)^{-2A}\log^2N$. La desigualdad de muestreo de L62 divide el primero por u y multiplica el segundo por u. Esto prueba (33.2), incluso para u real comparable a S, pues los centros N-ut siguen separados por u. Un corte común $T=C L\log^2N$ se puede elegir para todos los módulos del bloque, con C suficientemente grande para (31.3) y cualquier potencia de error prescrita; el número de bandas es O(log N). No se supone que los ceros sean independientes ni simples.

## P28. Corte dependiente de altura que conserva el error de potencia

Sea $Z_{0,H}^{\le Q}$ la parte de Z_0 en la banda H inducida por q<=Q, con 1<=Q<=max J_S=O(S). Por (33.2), desigualdad triangular y el conteo de múltiplos de L63,

$$\|Z_{0,H}^{\le Q}\|_2\ll_{W,g,A,\epsilon}Q\sqrt{SH}(1+H/L)^{-A}N^\epsilon.$$

Por Cauchy con β_V(t)<=log N, se obtiene la cota firmada

$$\boxed{\left|\sum_t\beta_V(t)Z_{0,H}^{\le Q}(t)\right|\ll Q\sqrt{NH}(1+H/L)^{-A}N^\epsilon.}\tag{33.3}$$

Para fijar parámetros, tome A=2 y δ=1/10 (también se admite δ<1/10). Elija por banda el corte

$$Q_H=\min\{\max J_S,\max(1,\lfloor N^{1/2-\delta}H^{-1/2}(1+H/L)^2\rfloor)\}.$$

Si se redondea a 1 cuando el valor interior es menor que 1, la cota firmada es O(N/sqrt(S) N^ε), porque $\sqrt H(1+H/L)^{-2}\ll\sqrt L$. Es O(N^(9/10+ε)) en el rango de bloques. El resto de casos queda en O(N^(1-δ+ε)). Se eliminan todas las bandas y conductores así seleccionados pagando O(N^(9/10+ε)) global, absorbiendo los O(log³ N) bloques/bandas en epsilon. Para energía, la norma total retirada en cada bloque es O($\sqrt L S N^{-1/10+\epsilon}$), por la misma cota antes de multiplicar √L. Los cortes y la conjugación de los caracteres son compatibles (se usa |γ|). No se agregan de nuevo contribuciones eliminadas en la versión anterior; el nuevo corte sustituye aquel.

En balance S,L~sqrt(N), H=N^b con 0<=b<1/2, este corte elimina conductores hasta orden N^(2/5-b/2) (mientras no exceda el módulo); por ejemplo b=1/8 da N^(27/80), y H~sqrt(N) da N^(3/20). Si se admite el error mayor N^(19/20+ε), δ=1/20 da exponente 9/20-b/2, hasta N^(31/80) en H=N^(1/8). En bloques con S pequeño, pueden retirarse incluso **todos** los conductores de una banda: por ejemplo, con δ=1/10, S<=N^(3/10) y H<=N^(1/5), $S\sqrt{NH}\le N^{9/10}$; el corte se puede tomar igual al máximo módulo, ajustando una constante en el error. Esta conclusión es válida para bandas bajas, no para todo el espectro.

## P29. Criterio unilateral después de la retirada

Escriba $Z^{\mathrm{rest}}_{I,J}$ para Z_0 conservando por banda únicamente q>Q_H (y |γ|<=T). Con (33.1), (33.3), (24.10), la retirada del fondo b_N de L48 y de las potencias de L27, la misma deducción que en (29.7) da

$$\boxed{G(N)\ge D_NN\mathfrak S(N)-\mathcal Z_N^{\mathrm{rest}}-O_{W,g,\epsilon}(N^{9/10+\epsilon}),\quad\mathcal Z_N^{\mathrm{rest}}=\sum_{I,J}\sum_t\beta_V(t)Z^{\mathrm{rest}}_{I,J}(t).}\tag{33.4}$$

Se conserva D_N exacto, que tiende a D>0. El error de reconstrucción permanece sublineal, con el exponente 9/10 de la alternativa previa de P24; frente al corte principal de la versión 0.14 (19/20), se preserva más precisión y se retiran bandas de conductores mayores en alturas bajas. Para todo epsilon suficientemente pequeño, bastaría $\mathcal Z_N^{\mathrm{rest}}\le D_NN\mathfrak S(N)-N^{9/10+\eta}$ uniformemente con 0<η<1/10 (elija ε<η). Una cota lineal con margen fijo también basta. Ninguna se ha probado. No se deduce que todo N grande satisfaga Goldbach. Los ahorros de 32 y 33 actúan sobre componentes distintos; no se suman como mejoras acumuladas del margen de positividad.
