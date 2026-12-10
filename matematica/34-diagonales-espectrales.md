# 34. Diagonales de módulos e inductores; separación de módulos próximos

Ronda 15, ciclos 120–125. Se trabaja con Z^rest del capítulo 33, sin máscara exterior y con selección de alturas por conductor. Las cotas se deducen bajo GRH. No se afirma que todos los términos cruzados sean pequeños ni independientes. Sea el espacio de Hilbert finito H_I=l²(I_L∩Z), con producto hermítico habitual (lineal en el primer argumento).

## L71. La energía por módulo es de escala N, no NS

En el bloque, escriba $Z_0=\sum_u z_u^0$, con z_u^0 el término de módulo u en la expresión completa de L69 (no se agrupa todavía por conductor). Los u no coprimos con N se interpretan como contribuciones nulas. Por (29.2), cada módulo satisface en t con peso distinto de cero

$$z_u^0(t)=\mu(u) w_u(t)\left(\frac u{\varphi(u)}-\Lambda(N-ut)+O_g(u/N)+e_u(t)+O(N^{-B})\right),$$

con el signo de e_u incorporado en su definición. Para todos los t, el término principal y Λ son O_ε(N^ε), y $\sum_t |e_u(t)|\ll_g\log^2 N$ por las ventanas disjuntas de L61; en particular su norma sup también es O(log²N). Hay O(LS) muestras ponderadas. Por desigualdad triangular al cuadrado y sumando u,

$$\sum_{u\in J_S}\|z_u^0\|_2^2\ll_{W,g,\epsilon}LSN^\epsilon\ll N^{1+\epsilon}.\tag{34.1}$$

No se necesita estimar los primos en cada progresión por separado: la cota trivial de Λ es suficiente al no haber términos cruzados entre módulos. No se afirma una cota semejante para $\|\sum_u z_u^0\|_2^2$.

Sea p_{u,H} la parte de módulo u retirada en la banda H de P28. Por (33.2), $\|p_{u,H}\|_2\ll (n_u(Q_H)/\varphi(u))\sqrt{SH}(1+H/L)^{-2}N^\epsilon$. Además $n_u(Q)\le Q\tau(u)$, y $\sum_u n_u(Q)/\varphi(u)\ll QN^\epsilon$ por L63. Multiplicando este último por la cota sup $O(QN^\epsilon/S)$,

$$\sum_u (n_u(Q)/\varphi(u))^2\ll Q^2N^\epsilon/S.$$

Luego $\sum_u\|p_{u,H}\|_2^2\ll Q_H^2 H(1+H/L)^{-4}N^\epsilon\ll N^{1-2\delta+\epsilon}$ con δ=1/10. En el caso de redondeo a 1 se usa $H(1+H/L)^{-4}\ll L\ll N^{4/5}$, compatible con ese exponente. Sumando bandas mediante Cauchy (su número O(log N)) y absorbiendo logaritmos, la energía de las partes retiradas por módulo es O(N^(4/5+ε)). Como $z_u=z_u^0-\sum_H p_{u,H}$,

$$\boxed{\sum_u\|z_u\|_2^2\ll_{W,g,\epsilon} N^{1+\epsilon}.}\tag{34.2}$$

Esto justifica retirar la diagonal incluso después de recortar el espectro. No se supone que la norma de un subconjunto de ceros sea menor que la del total (esa afirmación sería falsa en general).

## L72. Repeticiones del mismo inductor primitivo

Denote por O una órbita de conjugación de caracteres primitivos (uno si el carácter es real, dos si no lo es). Se agrupan así las simetrías garantizadas por la ecuación funcional; el corte por |γ| es común. Para u múltiplo del conductor q de O, sea $z_{u,O}$ su contribución a z_u; en otro caso es cero. Para un carácter de O, (30.4) vale para **cualquier subcolección finita** de ceros, aunque la selección dependa de u, siempre independiente de t. Por el peso acotado y el factor 1/φ(u),

$$\|z_{u,O}\|_2\ll \frac{\sqrt N\log(2N)}{\varphi(u)}.$$

Sólo hay O(S/q) múltiplos de q en J_S cuando q<=max J_S~S. Por tanto

$$\sum_{u}\|z_{u,O}\|_2\ll_{\epsilon} \frac{\sqrt N}{q}N^\epsilon.$$

El número de órbitas de conductor q es <=φ(q)<=q, y q=1 se trata con la única órbita. Sumando cuadrados y la serie armónica,

$$\boxed{\sum_O\left(\sum_u\|z_{u,O}\|_2\right)^2\ll_{W,g,\epsilon}N^{1+\epsilon}.}\tag{34.3}$$

La desigualdad controla **todas** las parejas de módulos con la misma órbita primitiva, incluso si el mismo inductor se repite y tiene ceros exactamente comunes. En particular controla la suma de los valores absolutos de sus productos internos. No requiere hipótesis sobre independencia de espectros. No se extiende automáticamente a todos los caracteres distintos de un mismo conductor.

## P30. Gram fuera de las dos diagonales

Por inclusión-exclusión en el desarrollo del cuadrado,

$$\begin{aligned}
\|Z^{\mathrm{rest}}\|_2^2={}&\sum_u\|z_u\|_2^2+\sum_O\|\sum_u z_{u,O}\|_2^2-\sum_{u,O}\|z_{u,O}\|_2^2\\
&+\sum_{u\ne v,\ O\ne P}\operatorname{Re}\langle z_{u,O},z_{v,P}\rangle.
\end{aligned}\tag{34.4}$$

Las tres primeras sumas son O(N^(1+ε)) por (34.2) y (34.3). La igualdad cuenta parejas ordenadas y los términos conjugados garantizan realidad. El residual real es firmado; el signo de Möbius permanece en z. No se reemplaza por una suma de módulos absolutos. La tercera suma resta la intersección que se habría contado dos veces.

## L73. Retirar módulos próximos sin estimar ceros individualmente

Para cualquier D>=1, se usa $2ab\le a^2+b^2$ y el hecho de que cada entero u tiene a lo sumo 2 floor(D)+1 vecinos con |u-v|<=D. Así, por (34.2),

$$\sum_{|u-v|\le D}|\langle z_u,z_v\rangle|\ll (1+D)N^{1+\epsilon}.\tag{34.5}$$

Para excluir de esta suma las parejas con O=P, (34.3) acota la suma absoluta de estas interacciones por O(N^(1+ε)), incluso en cualquier subconjunto de parejas. Defina

$$\mathcal C_{I,J}(D)=\sum_{|u-v|>D,\ O\ne P}\operatorname{Re}\langle z_{u,O},z_{v,P}\rangle.$$

Entonces, directamente por partición de las parejas (o por (34.4)),

$$\boxed{\|Z^{\mathrm{rest}}\|_2^2=\mathcal C_{I,J}(D)+O((1+D)N^{1+\epsilon}).}\tag{34.6}$$

Tome D=floor(S N^(-1/10)); como S>>N^(1/5), D>>N^(1/10) y D=o(S). Resulta

$$\boxed{\|Z^{\mathrm{rest}}\|_2^2=\mathcal C_{I,J}(D)+O(LS^2 N^{-1/10+\epsilon}).}\tag{34.7}$$

La referencia natural de energía es LS²~NS, no N². Con D se elimina una vecindad de los módulos iguales que contiene un número creciente de módulos; no se elimina todo el sector de módulos comparables. La contribución de este error a la cota de Cauchy del residuo lineal es O(N^(19/20+ε)). Es una cota sobre el error de la reducción de energía; el criterio unilateral directo (33.4) mantiene O(N^(9/10+ε)).

## P31. Nuevo criterio de energía suficientemente débil

Si se obtuviese, para algún 0<σ<1/20 fijo,

$$\boxed{\mathcal C_{I,J}(D)\ll_{W,g,\sigma} LS^2 N^{-2\sigma}}\tag{O14}$$

como cota superior (no valor absoluto), uniformemente en los bloques de Vaughan y N par grande, (34.7) daría $\|Z^{\mathrm{rest}}\|_2\ll \sqrt L S N^{-\sigma}$ al escoger ε suficientemente pequeño en el error. Cauchy con β, suma de bloques, y (33.4) implicarían $G(N)\ge D_NN\mathfrak S(N)-O(N^{1-\sigma+\epsilon})>0$ eventualmente, ya que $D_N\to D_\infty>0$ (D_∞ no es el corte D de este capítulo). O14 no se ha deducido de GRH, ni de Montgomery, ni de la correlación conjunta de Languasco–Perelli. Es un criterio refinado de energía, **más fuerte que el criterio unilateral** de (33.4), no una prueba de este último. De (34.7) y la no negatividad del cuadrado sólo se obtiene la cota inferior $\mathcal C\ge -O(LS²N^{-1/10+ε})$, que no sirve como la cota superior requerida.

La ganancia concreta: en O14 no aparecen parejas con módulos próximos ni el mismo carácter primitivo/conjugado; tampoco las bandas retiradas en P28. Distintos caracteres pueden tener el mismo conductor, por lo que no se debe describir la condición como independencia de todos los conductores distintos. No se demuestra positividad eventual ni universal.
