# Ronda 08 — ciclos 41 a 60

Revisión alternada A (desarrollo) / B (verificación) en una sola sesión, no dos agentes autónomos. Se registran veinte microciclos de trabajo y control; algunos son lemas, otros auditorías de pasos de una misma prueba o intentos descartados. No son veinte demostraciones independientes. Estado tras cierre: Goldbach sigue abierta. No se modifica GitHub.

| Ciclo | A: propuesta o derivación | B: comprobación / objeción | Cierre |
|---|---|---|---|
| 41 | Evitar sustituir d_N por su límite d. | Se necesita variación uniforme del peso dependiente de N; la convergencia uniforme sola no la da. | Probar L25, no asumirla. |
| 42 | Usar derivada débil de la convolución f*f. | f tiene variación <=2 por convolución con probabilidad, y normalización >=1/(16N). | g es O(N)-Lipschitz uniformemente en k. |
| 43 | Cambiar centro a Nt+y para d_N(Nt). | Los argumentos logarítmicos tienen derivadas O(1/N) en t; soporte fijo en y; extremos fuera del centro no contribuyen. | Variación de w_N acotada, L25. |
| 44 | Extraer la masa determinista exacta D_N. | Verificar el factor 4 en ambos términos y contar impares con paso 2/N; no perder las potencias de 2. | Identidad (17.2), error RH de raíz cuadrada en (17.3). |
| 45 | Proponer margen N^(1/2+delta) en vez de cN. | Acotar suma de pesos de potencias primas mediante theta(sqrt N), no multiplicar por log N innecesariamente. D_N no se reemplaza por D. | L27 y O7 suficiente; antecedente abierto. |
| 46 | Atacar el conjunto con margen insuficiente mediante un intervalo de primos fijo. | Elegir I_X y rango de N para mantener el peso central estrictamente positivo y que ambas variables estén en I_X. | I_X=[5X/12,7X/12], N en [X,25X/24]. |
| 47 | Expandir la suma exponencial con caracteres. | No usar cota para Gauss de caracteres primitivos sobre todos los caracteres. Parseval finito controla la suma de módulos. | (18.2) bajo GRH, L28. |
| 48 | Escoger P cercano a X^(1/3). | Disjunción de arcos exige 4P²<X; la aproximación de Dirichlet debe cubrir el toro también junto a 0. | P=X^(1/3)/log⁴X y ancho 2P/(qX). |
| 49 | Acotar sup S en arcos menores con (18.2). | Dirichlet con Q=floor(X/P) da P<q<=Q, X|beta|<=2; no usar RH ordinaria en vez de GRH. | O(X P^(-1/2) log²X), L29. |
| 50 | Usar Parseval para el error de los arcos menores. | El error es real por simetría; Parseval sólo controla suma de cuadrados, no el máximo sublineal. | (18.3), O(X^(8/3) log⁹X). |
| 51 | Integrar el término cruzado de los arcos mayores. | El sup global del error desperdicia demasiadas potencias de P; integrar min(X,1/|beta|)(1+X|beta|) por q. | O(sqrt X P^(3/2) log²X)=o(X). |
| 52 | Integrar el error al cuadrado. | Revisar el factor phi(q) de arcos y cambio t=X|beta|; queda sum 1/q. | O(P³ log⁵X)=o(X). |
| 53 | Completar la serie singular e integral real. | El límite debe ser uniforme en N, incluso si tiene muchos divisores. Usar |c_q(N)|<=gcd(q,N), sólo q libres de cuadrados. | L31; cola o(X) y (18.4). |
| 54 | Extraer una cota inferior para R_I de (18.4). | Umbral |E|<=X/100, error de mayores <=X/100, S(N)>1.3; 1.3/8−.02>1/8. | R_I>=X/8 salvo O(X^(2/3)log⁹X) valores. |
| 55 | Transferir el margen a C_2^c. | Verificar W(t), min(t,1−t), límite d_N, coeficientes y recubrimiento por intervalos geométricos; no confundir casi todos con todos. | P11: (18.6), margen N/2000 fuera de excepciones. |
| 56 | Intentar deducir la positividad únicamente del espectro de potencia. | Factorización polinómica permite dos secuencias con misma energía exacta y distinta suma objetivo. | L32; inferencia abstracta descartada. |
| 57 | Preservar también paridad y residuos para un número arbitrario de módulos fijos. | Expandir bloques de tamaño h múltiplo del mcm; revisar ausencia de colisiones, extremos y acarreo. | L33, diferencia lineal N/29 con mismas autocorrelaciones. |
| 58 | Añadir todas las energías de intervalos deslizantes. | Son combinación triangular exacta de las diferencias, por lo que el mismo contraejemplo las preserva. No son exactamente la ley de Montgomery para ceros. | L34; no implica independencia lógica de RH+MC. |
| 59 | Usar momentos superiores combinando el máximo trivial con (18.3). | Una sola excepción de orden X cabe en esa cota; el exponente de los momentos interpolados es 2k+2/3, insuficiente. | P12; vía de momentos sin nueva cancelación descartada. |
| 60 | Cerrar con proyección de fase y auditoría. | La condición de energía real de P12 es equivalente a la cota deseada, no una prueba. Separar lo demostrado, lo condicionado y lo pendiente. | O7 abierto; P11 casi todos; constantes efectivas y caso puntual restante abiertos. |

## Balance

La mejora del error determinista es uniforme bajo RH (cap. 17); no se ha recuperado un margen estrictamente positivo para todo N. La cota con margen lineal del capítulo 18 requiere GRH y falla como garantía en un conjunto de tamaño superior permitido O(X^(2/3) log⁹X). Se trata de una adaptación de herramientas clásicas, no de un nuevo récord de conjunto excepcional. Los contraejemplos del capítulo 19 son de secuencias artificiales: no refutan las hipótesis sobre ceros reales. Las pruebas computacionales verifican sólo identidades, constantes y ejemplos finitos.

Próximo objetivo: mejorar puntualmente la cota O7 de la covarianza exacta, o descartar las excepciones restantes de P11 mediante una estimación de fase que no se deduzca meramente de Parseval. No afirmar que sesenta ciclos de revisión signifiquen estar cerca de una demostración; la barrera principal sigue abierta.
