# Ronda 12 — ciclos 84–88

Revisión alternada por roles simulados; no son dos agentes independientes. Se conserva todo el historial y no se afirma una auditoría externa de los capítulos anteriores.

| Ciclo | Investigador | Verificador | Resolución |
|---|---|---|---|
| 84 | Expandir el factor local conjunto en series de Ramanujan. | ¿Converge uniformemente cuando los coeficientes están cerca? ¿Y en la diagonal? | L52: para u≠v se obtiene cola O(R^(−θ) N^ε) para θ<1; en diagonal sólo se usa corte finito. |
| 85 | Realizar el factor como Gram de un modelo periódico. | El corte por módulos no es una criba positiva; las raíces coincidentes no son independientes. | L53: Gram exacto por CRT, media uno y semidefinitud positiva; no se atribuye positividad al modelo individual. |
| 86 | Retirar la contribución del modelo antes de Cauchy. | El módulo y los factores coprimos con N cambian; en la orientación invertida también b_N(d) varía. | L54 y P19: Mertens en progresiones bajo GRH (Ye, teorema 1.1); expansión de d/phi(d), inclusión-exclusión y suma parcial controlan ambas orientaciones. O(N^(19/20+ε)) con R=N^(1/20). |
| 87 | Evaluar las correlaciones mixtas de una forma prima y un modelo. | No aplicar GRH a dos primos simultáneos; las clases no reducidas deben excluirse. | L55–L56: progresiones módulo uh y cálculo exacto de factores; centrado (27.7) con error O(N^ε(R sqrt N + R² + L/sqrt R)). Diagonal por BT. |
| 88 | Orientar Cauchy según la variable más larga. | Los pesos de Möbius y beta no son intercambiables sin prueba; la zona balanceada no gana potencia. | P20: L54 autoriza ambas orientaciones; ahorro del error de centrado para L≥N^(1/2+δ). O10 sigue abierta, al igual que los bloques balanceados y la positividad global. |

## Pruebas ejecutadas

`experimentos/verificar_ronda12.py` usa fracciones exactas y semilla fija. Las 7.430 aserciones de grupos comprueban productos de Euler finitos, medias y Gram por CRT, coeficientes mixtos de progresiones, y formas cuadráticas del Gram. Todas pasaron. No se calculan ceros, no se verifican las cotas asintóticas ni se evalúa la desviación de parejas primas reales en el límite.

## Frontera

Estudiar O10 en los bloques no balanceados, con el signo de los coeficientes conservado. Para el rango balanceado se necesita una estimación promedio de las correlaciones mixtas más precisa que sumar el error GRH de cada progresión. No se ha mejorado el conjunto excepcional ni la cota inferior de la suma total. El resultado nuevo es una extracción explícita del componente modular, y no es una demostración de Goldbach, ni siquiera suponiendo GRH. No se ha publicado remotamente.
