# 46. Limite de la positividad suavizada y objetivo restante

## 46.1. Una prueba de insuficiencia de las tres escalas suavizadas

Dada la secuencia G(n) de primos reales, construir una secuencia artificial G*(n) eliminando el coeficiente en N_j=2^j (j>=3) y transfiriendo su masa al coeficiente N_j+2. Los pares de indices son disjuntos y G*>=0, pero G*(N_j)=0. No es una convolucion de pesos primos; NO es un contraejemplo a Goldbach ni a RH.

Para G(N)<=N log^2 N y t real positivo,

$$|\sum_n(G^*(n)-G(n))e^{-nt}|\le (1-e^{-2t})\sum_j G(N_j)e^{-N_jt}=O(\log^2(2/t)).$$

Prueba: separar N_j<=1/t y N_j>1/t; el primero es una serie geometrica ponderada por j^2, O(t^-1 log^2(2/t)); el segundo tiene amortiguacion exponencial diadica y la misma cota. Multiplicar por 1-e^-2t<=2t. Esto es o(t^-1/4), incluso menor que las tres escalas del capitulo 44. Una cota asintotica de la transformada real con estos errores no puede detectar necesariamente los coeficientes anulados. La perturbacion no conserva la identidad de convolucion, de modo que la prueba solo descarta el razonamiento que usa exclusivamente ese tipo de informacion suavizada; no prueba independencia logica de RH y Goldbach.

## 46.2. Objetivos para la siguiente ronda

- O18-angular: demostrar la cota firmada del complemento en (45.4), con c>0 fijo. La mejora (45.1) deja como frontera la region fuera de los arcos de radio log^-3 N alrededor de 0 y 1/2. El resto de racionales y los arcos menores requieren estructura modular y control de fase.
- O17-fuerte: demostrar |K_o(N)|/S(N)<<sqrt(N)log^B N. No se deduce de (44.7). La condicion mas debil O17 sigue suficiente bajo RH.
- Explorar el analogo de (45.2) cerca de a/q con caracteres de Dirichlet; controlar conjuntamente los errores y la parte determinista de Lambert, evitando sumar normas que pierdan la fase. Se necesita uniformidad en q y h.

La ronda demuestra un margen de positividad SOLO para el promedio exponencial de K_o (la cota liminf >=1/2 es incluso incondicional), y una cota auxiliar angular bajo RH. No demuestra margen puntual positivo ni la conjetura. No hay umbral efectivo ni auditoria externa de los capitulos anteriores.
