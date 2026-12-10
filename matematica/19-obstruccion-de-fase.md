# 19. Obstrucción exacta de fase y frontera de las excepciones aisladas

Ronda 08, ciclos 56–60. Estos contraejemplos son algebraicos y se refieren a secuencias artificiales. No son contraejemplos a RH, GRH, Montgomery ni Goldbach. Permiten descartar ciertas inferencias basadas sólo en energía o en correlaciones de diferencias; no demuestran independencia lógica de las conjeturas.

## L32. Dos espectros de potencia idénticos con distinto signo de positividad aditiva

Considere $A=\{0,1,4\}$, $B=\{0,10,12\}$, $B'=12-B=\{0,2,12\}$. Las sumas A+B y A+B' no tienen colisiones. Defina

$$U=\{0,1,4,10,11,12,13,14,16\},\qquad V=\{0,1,2,3,4,6,12,13,16\}.$$

Si $P_A(z)=\sum_{a\in A}z^a$ (y análogamente para los demás conjuntos), entonces $P_U=P_AP_B$ y $P_V=z^{12}P_AP_B(z^{-1})$. Para todo $|z|=1$,

$$|P_U(z)|^2=|P_V(z)|^2.$$

Por ortogonalidad, los conteos de diferencias de U y V coinciden exactamente para **todas** las diferencias enteras, incluidos los ceros. Sin embargo, 19 no pertenece a U+U, mientras que V+V contiene 19, por las cuatro parejas ordenadas $(3,16),(16,3),(6,13),(13,6)$. Los extremos de ambos conjuntos y su cardinalidad son iguales. No se trata simplemente de una traslación, y el objetivo 19 supera el máximo 16 de cada soporte.

## L33. Ampliación: paridad, módulos fijos y discrepancia lineal en el conteo

Sea Q cualquier entero positivo, sea h un múltiplo positivo de $\operatorname{mcm}(1,\ldots,Q)$ y sea $b=3h$. Construya dos conjuntos de impares

$$\mathcal U_h=\{2(bu+j)+1:u\in U,0\le j<h\},\quad
\mathcal V_h=\{2(bv+j)+1:v\in V,0\le j<h\}.$$

Los bloques son disjuntos; ambos conjuntos contienen 9h impares, están en $[1,98h-1]$ y tienen los mismos extremos. Sus polinomios generadores son

$$z\left(\sum_{j=0}^{h-1}z^{2j}\right)P_U(z^{2b}),\qquad z\left(\sum_{j=0}^{h-1}z^{2j}\right)P_V(z^{2b}).$$

Por L32 sus espectros de potencia coinciden para todo ángulo. Además tienen **idéntico número de elementos en cada clase de residuos módulo q, para todo q<=Q**: cada bloque comienza en 1 módulo q, y la sucesión de h incrementos de dos recorre un número entero de ciclos (h es múltiplo de q). Ambos poseen el mismo número de bloques. Esto no afirma que los conteos reproduzcan la distribución reducida de los primos para q>2; sólo que son iguales entre sí. También podría multiplicarse ambos por el mismo factor de peso positivo sin alterar la igualdad de correlaciones.

Ahora tome el objetivo par $N=2(19b+h)=116h$. Para sumar N, los índices deben satisfacer

$$b(u+u')+(j+j')=19b+h-1.$$

Puesto que $0\le j+j'\le2h-2<b$, se obliga $u+u'=19$ y $j+j'=h-1$. Por tanto, si $a(n)=1_{\mathcal U_h}(n)$ y $a'(n)=1_{\mathcal V_h}(n)$,

$$\boxed{\sum_n a(n)a(N-n)=0,\qquad\sum_n a'(n)a'(N-n)=4h=N/29.}\tag{19.1}$$

Ambos soportes están dentro de [1,N-1]. Se ha preservado la masa global, todas las autocorrelaciones de traslación, las marginales modulares hasta Q y la paridad, pero no la correlación reflejada; la diferencia puede ser lineal en N. No se pretende conservar simultáneamente cada suma de intervalo corto de las dos secuencias, ni todas las correlaciones centradas contra un fondo fijo. El lema 4 del capítulo 06 tiene un alcance distinto: conserva discrepancias de sumas lineales, no necesariamente el espectro de potencia.

## L34. Toda la energía de intervalos de traslación sigue siendo insuficiente en el modelo

Para una secuencia real finita a, extendida por cero, defina $D_a(k)=\sum_n a(n)a(n+k)$. Para cualquier entero H>=1, la identidad exacta

$$\sum_{x\in\mathbb Z}\left(\sum_{j=0}^{H-1}a(x+j)\right)^2=\sum_{|k|<H}(H-|k|)D_a(k)$$

se sigue al expandir los cuadrados y contar las parejas j,j'. Por tanto las dos secuencias de L33 tienen la misma energía de todos los intervalos deslizantes, a todas las escalas, y la misma suma de los conteos de esos intervalos. Aun esa información exacta no determina (19.1). Las leyes de ceros de Montgomery no son idénticas a estas energías aritméticas, y no se infiere de aquí que RH+MC sea lógicamente insuficiente. Se refuta la inferencia abstracta de que la información de diferencias, por sí sola y sin una restricción aritmética adicional, fija la positividad de una suma reflejada.

En efecto, para $S(\alpha)=\sum a(n)e(n\alpha)$ la energía de diferencias determina $|S|^2$, mientras que la correlación aditiva en N es

$$\int_0^1 S(\alpha)^2e(-N\alpha)d\alpha=\int_0^1|S(\alpha)|^2\cos(2\arg S(\alpha)-2\pi N\alpha)d\alpha.$$

La última forma real es válida porque a es real; se puede asignar cualquier argumento en los ceros de S. El segundo integrando necesita precisamente la fase que no aparece en el espectro de potencia. El mismo problema aparece en la banda de ceros de capítulo 15 y en la forma de reflexión del capítulo 16.

## P12. No se puede eliminar un caso aislado a partir de (18.3)

Para los arcos menores de capítulo 18 defina $K_X=\int_{\mathfrak m}|S_X|^2\ll X\log X$. Para cada N par, sea $U_N(\alpha)+iV_N(\alpha)=S_X(\alpha)e(-N\alpha/2)$ con U,V reales (estos nombres son locales a este capítulo, no los núcleos de capítulos 11 y 13). Entonces exactamente

$$E_X(N)=\int_{\mathfrak m}U_N^2-\int_{\mathfrak m}V_N^2=2\int_{\mathfrak m}U_N^2-K_X.$$

Para obtener una cota unilateral $E_X(N)\ge-bX$, basta y es equivalente demostrar $\int_{\mathfrak m}U_N^2\ge K_X/2-bX/2$. En particular $b=1/100$ sería suficiente en el argumento de capítulo 18. Es una reformulación direccional, no una cota probada. La estimación (18.3) no prohíbe un coeficiente aislado de tamaño lineal: la secuencia artificial $e_X(N)=-X$ en un único N y cero en los demás satisface la cota $\sum|e_X|^2=X^2\ll X^{8/3}\log^9X$. También satisface cualquier cota de momentos $\sum|e_X|^{2k}\ll X^{2k+\nu}$ con $\nu\ge0$. No se afirma que e_X surja de primos; muestra que el argumento puramente de momentos no puede cerrar esa brecha.

Además, combinar únicamente (18.3) con el máximo trivial $|E_X(N)|\le K_X$ da, para $k\ge1$,

$$\sum_N|E_X(N)|^{2k}\ll_k X^{2k+2/3}(\log X)^{2k+7},$$

que no elimina casos aislados. El exponente $2k+2/3$ viene de $2k-2+8/3$; no es un ahorro en relación con $X^{2k}$. La fórmula de Wick o una ley determinantal local no justifican automáticamente un exponente menor. La diferencia necesaria en las energías de U y V no se obtiene usando sólo su suma K_X.

## Próxima prueba que debe intentarse

Una vía suficientemente precisa es demostrar una estimación unilateral de los arcos menores $E_X(N)$ para los N que sobrevivieron al capítulo 18, no una nueva equivalencia global. Otra es probar O7 del capítulo 17 directamente en la banda espectral crítica, donde el margen suficiente puede ser sublineal. Si se usa el enfoque de Dirichlet, es indispensable controlar fases y no sólo las diferencias de alturas de ceros. Los ejemplos de L33–L34 impiden considerar una cota de energía o una reconstrucción de módulos por sí sola como demostración. No se obtuvo aquí la cota puntual para ningún N arbitrario del conjunto excepcional; sigue siendo el obstáculo esencial.
