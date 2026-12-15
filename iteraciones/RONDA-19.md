# Ronda 19 — Racionales, espectro de caracteres al cuadrado y estimacion colectiva

11 de diciembre de 2026. Seis ciclos de desarrollo y revision por dos roles simulados (no agentes autonomos ni certificacion externa). Se conservan los 47 capitulos de v0.18. El objetivo de esta ronda es comprobar la estructura local de signo y extender el control angular, no acumular hipótesis equivalentes a Goldbach.

| Ciclo | Investigador | Verificador y conclusion |
|---|---|---|
| 1. Antecedentes | Contrastar las tres escalas y certificados con literatura. | Languasco–Perelli (1996), Languasco–Zaccagnini (2015), Goldston–Suriajaya (2021), Pintz (2023) y Bhowmik–Grimmelt (2026) ya estudian componentes centrales. El preprint de T. Z. Liu (10 dic. 2026, Hexagon 2612.01049v1) describe una relacion condicional con el factor de forma de caracteres impares. La ruta de paridad del capitulo 05 no debe presentarse como nueva. No se ha auditado ese preprint linea por linea. |
| 2. Factorizacion torcida | Agrupar la serie singular por gcd y usar caracteres. | Revisar el factor f_d, el primo 2 y los caracteres inducidos: se obtiene (47.1)-(47.2). Los ceros de L(2s,chi^2) dan posibles polos en rho/2. No se supone que sean polos efectivos. |
| 3. Residuos secundarios | Evaluar los polos en 1 y 2 para cada racional. | Los principales im-primitivos con modulo r>1 tienen L(0,chi)=0, que cancela el polo en 1. Solo queda d=Q; sus factores locales se cancelan. El residuo -1/2 es independiente del racional. La expansion (47.4) requiere q fijo; sin GRH el desplazamiento es a 1/2+epsilon, no a 1/4+epsilon. |
| 4. Certificados | Extender el cuadrado de v0.18 a los racionales. | En general el cuadrado es complejo y no un modulo cuadrado. Tras DFT inversa, la reflexion de clases produce autovalores de ambos signos. Clasificacion exacta de casos semidefinidos positivos: no debe haber dos unidades distintas cuya suma sea r. Ejemplos q=4,r=2 y q=6,r=2,4. Es informacion radial, no puntual. |
| 5. Cota uniforme | Ampliar los arcos usando ortogonalidad multiplicativa y el nucleo de Poisson. | Se consulta ecuacion (25), p. 360, del articulo original de Languasco–Perelli y se comprueba el rango q<=R<=X. Para la parte de Lambert se separan d resonantes/no resonantes y d<=D, D<d<=X, d>X. Se conserva el factor gcd(2d,q) en el promedio de numeradores. La cota (49.1) mejora (43.7) y permite Q casi sqrt(X). No cubre todo el circulo. |
| 6. Comprobacion y cierre | Ejecutar pruebas reproducibles y consolidar los objetivos. | Se ejecutaron 55.230 comprobaciones finitas: 55.198 identidades/propiedades algebraicas o pruebas numericas de identidades, 32 evaluaciones radiales de finitud. La expansion radial se ilustra para 8 denominadores y 4 escalas X, sin certificar tasas asintoticas ni ceros. La contribucion angular residual continua abierta. |

## Resultado aceptado y resultado pendiente

Los nuevos resultados son (47.2), (47.3), (48.1)-(48.3) y (49.1). Para N par, bajo GRH, tomando Q=floor(sqrt(N)/log^2(2N)), H=1, se tiene (49.6):

$$G(N)=N\mathfrak S(N)+\mathcal R_{19}(N)+O(N/\log(2N)).$$

La cota unilateral R_19(N)>=-(1-c)N S(N) para c>0 fijo sigue abierta. No se ha probado una mejora del margen global de Goldbach ni la envolvente de raiz cuadrada. La longitud de la union retirada es O(log^-4 N), de modo que la mejora en denominadores no implica cobertura de casi todo el circulo. No se acumula con los recortes de Vaughan de las rondas anteriores.

## Prioridad de la siguiente ronda

1. Comparar cuidadosamente los factores de forma de caracteres impares del preprint de Liu con la identidad exacta de reflexion de los capitulos 05 y 48. Usar una ventana de soporte dentro de (0,N) para mantener las parejas m+n=N, no sus multiplos.
2. Investigar si una cota superior unilateral de la energia de caracteres impares (en lugar de una asintotica completa del factor de forma) se deduce de una estimacion firmada de ceros. Las correlaciones de diferencias y las formulas promediadas no bastan por si solas.
3. Explorar la suma firmada de contribuciones angulares de (49.6), manteniendo e(-N alpha) y evitando tomar valores absolutos de todas las interacciones.
4. Contrastar la factorizacion de la serie singular torcida con literatura especializada de series de Estermann y productos de Euler torcidos. No se afirma originalidad bibliografica de (47.4) por ausencia de coincidencias en una busqueda limitada.
