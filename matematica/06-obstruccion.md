# 6. Ronda 03: obstrucción de perturbación antisimétrica

Resultado algebraico/probabilístico desarrollado para esta revisión. No se reivindica novedad bibliográfica. Su alcance es una limitación lógica de estrategias basadas exclusivamente en discrepancias lineales tolerantes a ciertos errores, no una refutación de RH, GRH, Montgomery ni de Goldbach.

## Lema 4 (eliminación de pares preservando masa y discrepancias)

Sea N par >=4, y $a_m\ge0$ para 1<=m<N, $a_m\le L$, con $a_{N/2}=0$. Sea $\mathcal A$ una familia finita de M>=1 subconjuntos de $\{1,\ldots,N-1\}$. Existe una secuencia $c_m\ge0$, soportada dentro del soporte de a, tal que:

1. $c_m+c_{N-m}=a_m+a_{N-m}$ para todo m (misma componente simétrica $P_+c=P_+a$).
2. $c_m c_{N-m}=0$ para todo m, por lo que $\langle c,J_Nc\rangle=0$.
3. $c_m\le2L$ y para todo $A\in\mathcal A$ simultáneamente, si $B_A=\sum_{m\in A}a_m$ y $V_A=\sum_{\{m,N-m\}:|A\cap\{m,N-m\}|=1}a_ma_{N-m}$ (cada pareja no ordenada una vez), entonces

$$\left|\sum_{m\in A}(c_m-a_m)\right|\le \sqrt{2V_A t}+\frac{2L t}{3},\qquad t=\log(4M).\tag{6.1}$$

Además $V_A\le L B_A$ y $V_A\le\langle a,J_N a\rangle/2$.

### Demostración

Para cada pareja no ordenada $\{m,n\}$ con n=N-m y m!=n, si s=a_m+a_n>0, elija independientemente $(c_m,c_n)=(s,0)$ con probabilidad a_m/s y $(0,s)$ con probabilidad a_n/s. Si s=0 use (0,0); el centro se conserva en 0. Esto asegura 1 y 2, soporte y c<=2L, y $\mathbb E[c_m]=a_m$.

Para A fijo, las parejas incluidas enteramente o excluidas enteramente aportan cero a la discrepancia. Cada pareja cruzada aporta una variable centrada de dos posibles valores $a_n$ y $-a_m$ (si A contiene m), con módulo <=L y varianza $a_ma_n$. Las parejas son independientes. La desigualdad de Bernstein para sumas de variables centradas acotadas da probabilidad <=$2e^{-t}$ de superar el umbral de (6.1) (se usa la forma segura $\sqrt{2Vt}+2Lt/3$). Por unión sobre M conjuntos la probabilidad de algún fallo es <=$2M e^{-t}=1/2$. Por tanto existe una realización que satisface todas las cotas.

Cada pareja cruzada tiene un único miembro en A, cuyo peso multiplicado por el peso de su compañero es <=L veces el peso del miembro. De aquí $V_A\le L B_A$. La segunda cota resulta sumando sobre todas las parejas no ordenadas, cuya suma es la mitad de la forma cuadrática. QED.

Si $a_{N/2}>0$, Goldbach ya es cierta cuando a son pesos primos. Para una versión general del lema puede eliminarse ese centro con un error lineal adicional <=L, pero ya no se preserva exactamente su masa. No ocultar esta excepción.

## Aplicación a pesos primos

Elija a_m=log(m) si m es primo y 0 si no, con N/2 compuesto. Tome L=log N. Para cada intervalo y progresión aritmética de módulo <=N, los conjuntos de enteros correspondientes forman una familia de tamaño polinómico en N (a lo sumo O(N^4) al enumerar dos extremos, módulo y residuo). Por el teorema de los números primos $B_A\le\sum_{p<N}\log p=O(N)$. Por (6.1) hay una modificación con

$$\sup_{A\in\mathcal A}\left|\sum_{m\in A}c_m-\sum_{m\in A}a_m\right|=O(\sqrt N\log N+\log^2N).\tag{6.2}$$

Por GRH, las sumas acumuladas de pesos primos en progresiones tienen error $O(\sqrt N\log^2(qN))$ (la sustitución de Mangoldt por primos añade a lo sumo $O(\sqrt N\log N)$). La modificación (6.2) preserva estimaciones lineales a esa escala en los conjuntos considerados, sin modificar la masa por cada pareja reflejada, pero su correlación aditiva en N es cero. De forma más precisa, (6.1) da una escala local dependiente del peso del conjunto y del número/masa de parejas cruzadas.

**Qué NO dice el lema.** c no es la función log-primo: sus pesos pueden duplicarse y se construyen para un N particular. No se preservan las fórmulas explícitas de zeta/L, las correlaciones de ceros ni todas las estadísticas cuadráticas. El lema no prueba independencia lógica de Goldbach respecto de RH/GRH/Montgomery. Sí prueba que no existe una inferencia general para pesos no negativos y acotados basada únicamente en las sumas lineales indicadas (con tolerancia GRH) y el conocimiento de la componente simétrica, sin utilizar información adicional que distinga a los pesos primos.

## Consecuencia espectral exacta

Como $P_+c=P_+a$ y $\langle c,J_Nc\rangle=0$, se tiene $\|P_-c\|^2=\|P_+a\|^2$. Mientras tanto $\|P_-a\|^2=\|P_+a\|^2-G(N)$. Por lo tanto, la perturbación aumenta exactamente en G(N) la energía antisimétrica. Cuando la secuencia se restringe a unidades módulo N, el lema 2 identifica esta transformación con la desaparición de la diferencia entre las energías de caracteres pares e impares.

Este es el criterio para descartar futuros intentos: si una estimación no distingue la perturbación (por ejemplo, solo usa el componente simétrico y discrepancias lineales robustas a (6.2)), no basta para demostrar estricta positividad en la clase considerada. Debemos utilizar la información de fase y los pesos de los primos genuinos.
