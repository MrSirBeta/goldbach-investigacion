# 5. Ronda 03: dirección de paridad y covarianza reflejada

## Lema 2 (paridad de caracteres; identidad exacta clásica)

Sea N>2 y f real, soportada en los enteros 1,...,N-1 coprimos con N. Defina $F_\chi=\sum_m f(m)\chi(m)$ para caracteres módulo N. Entonces

$$\frac1{\varphi(N)}\sum_\chi\chi(-1)|F_\chi|^2=\sum_m f(m)f(N-m).\tag{5.1}$$

**Prueba.** Al expandir el módulo cuadrado aparece $\varphi(N)^{-1}\sum_\chi\chi(-m)\overline{\chi(n)}$, que vale 1 si $n\equiv-m\pmod N$ y 0 en otro caso. En el intervalo dado la única posibilidad es n=N-m. QED.

Separando caracteres pares e impares, con $D=\sum f^2$ y $G_f=\langle f,J_N f\rangle$:

$$\frac{2}{\varphi(N)}\sum_{\chi(-1)=1}|F_\chi|^2=D+G_f,$$
$$\frac{2}{\varphi(N)}\sum_{\chi(-1)=-1}|F_\chi|^2=D-G_f.$$

Equivalentemente, las dos energías normalizadas por phi son $\|P_+f\|^2$ y $\|P_-f\|^2$. Esta identidad es una aplicación de ortogonalidad, no un resultado nuevo de la literatura; enlaza directamente con la estrategia de caracteres impares de Li–Liu. Las relaciones de paridad deben mantenerse al aplicar fórmulas explícitas o modelos aleatorios. El modelo en que ambos tipos tienen la misma energía no produce Goldbach.

Si $f(m)=a(m)w(m/N)1_{(m,N)=1}$, donde w es real no negativa, simétrica y acotada por 1, el lado derecho es una suma ponderada de parejas de primos para el N exacto. Una diferencia positiva de energías implica Goldbach. Con soporte en (1/3,2/3), la única pareja de primos que puede excluir la condición de coprimalidad es la diagonal p=N/2; si p=N/2 es primo, Goldbach ya se cumple. La identidad no impone positividad estricta por sí misma. El objetivo es una desigualdad **direccional** sobre el promedio con signo $\chi(-1)$, no una cota de cada carácter ni de toda la norma de operador. No se afirma que coincida con la forma cuadrática específica de Li–Liu; esa identificación exige cotejar los pesos y el operador de su artículo.

## Lema 3 (reducción escalar suave, módulo fijo)

Fije q cuadrado libre con 2|q y una función $W\in C_c^1((0,1))$, $0\le W\le1$, simétrica $W(t)=W(1-t)$, con $I=\int_0^1 W(t)dt>0$. Puede elegirse soporte (1/3,2/3) para estudiar parejas centrales. Para N par defina

$$b_q(m)=\frac q{\varphi(q)}1_{(m,q)=1},\quad a_q(m)=\Lambda(m)1_{(m,q)=1},\quad r_q(m)=a_q(m)-b_q(m),$$
$$C_{q,W}(N)=\sum_{m=1}^{N-1} W(m/N)r_q(m)r_q(N-m).$$

**Proposición bajo GRH, para q y W fijos:**

$$\sum_{m=1}^{N-1}W(m/N)a_q(m)a_q(N-m)=NI\mathfrak S_q(N)+C_{q,W}(N)+O_{q,W}(\sqrt N\log^2 N).\tag{5.2}$$

**Prueba.** Expandir ambos factores en b+r. El producto b(m)b(N-m) es periódico módulo q, vale $(q/\varphi(q))^2$ en los $|A_q(N)|$ residuos admisibles y 0 en los demás. La suma ponderada sobre cada residuo es $(N/q)I+O_W(1)$ por suma de Riemann / sumación parcial; el término principal es $NI\mathfrak S_q(N)+O_{q,W}(1)$.

Por GRH, para cada residuo unitario a mod q y x<=N, $\psi(x;q,a)=x/\varphi(q)+O_q(\sqrt x\log^2(2x))$. La suma acumulada de b_q en ese residuo es $x/\varphi(q)+O_q(1)$, así que la discrepancia acumulada de r_q es $O_q(\sqrt N\log^2 N)$, uniformemente en x<=N. En $\sum_m W(m/N)r_q(m)b_q(N-m)$ se suman solo los residuos admisibles; en cada uno b_q(N-m) es constante. La sumación parcial con W de variación acotada da $O_{q,W}(\sqrt N\log^2 N)$. El segundo término cruzado es idéntico por simetría. Queda el término C exacto. QED.

Al eliminar potencias de primos con el lema 1, resulta

$$G(N)\ge NI\mathfrak S_q(N)+C_{q,W}(N)-O_{q,W}(\sqrt N\log^2 N).\tag{5.3}$$

**Objetivo suficiente nuevo para el proyecto** (no demostrado): para algún q,W fijos como arriba y c>0, demostrar uniformemente sobre los pares N grandes

$$C_{q,W}(N)\ge -(2C_{tw}I-c)N.\tag{5.4}$$

En ese caso $G(N)\ge cN-O_{q,W}(\sqrt N\log^2 N)>0$. No se necesita el valor absoluto de C. La elección de q fijo evita exigir uniformidad modular creciente para esta reducción, pero toda la interacción aritmética restante se concentra en C; no se ha eliminado la barrera de paridad.

## Cómo se conecta C con los ceros

Para m unitario, la ortogonalidad permite extraer $\Lambda(m)$ por caracteres. Para cada carácter inducido por $\chi^*$, sea $u_\chi(m)=\Lambda(m)\chi(m)-b_q(m)\chi(m)$. Entonces, por diferencia de la fórmula explícita,

$$u_\chi(m)=d_\chi(m)-\lim_T\sum_{|\gamma_{\chi^*}|\le T}K_h(m,\gamma_{\chi^*}),$$

bajo GRH, con $d_\chi(m)=2h\delta_\chi-b_q(m)\chi(m)+$ diferencia de correcciones (incluidos factores Euler omitidos). Se debe usar la fórmula completa de cada carácter, especialmente para principal e imprimitive. En m no unitario u=0 y las correcciones cancelan adecuadamente. Así, la identidad expandida de C contiene un término con núcleo

$$\sum_{m<N} W(m/N)1_{m\equiv a\,(q)}K_h(m,\gamma)K_h(N-m,\eta),$$

con a en $A_q(N)$, las fases de caracteres apropiadas y términos deterministas/cruzados. La suma debe truncarse antes de expandirse y solo después tomar el límite; no hay cota uniforme establecida.

La formulación (5.4) es más concreta que pedir una ley general de ocho ceros: es una desigualdad unilateral para un núcleo particular y puede estudiarse por cancelaciones de fase, no por magnitudes totales. El siguiente archivo demuestra por qué las estimaciones lineales solas no bastan.
