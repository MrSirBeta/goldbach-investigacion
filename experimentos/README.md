# Experimentos reproducibles

Propósito: verificar ejemplos de la identidad de reflexión, la identidad de caracteres pares/impares para módulos potencia de 2 y la construcción del lema 4. No se utilizan ceros numéricos ni se intenta verificar RH. Los experimentos no demuestran la desigualdad pendiente (5.4).

Requisitos: Python 3 y NumPy. Desde la raíz:

```bash
python -m pip install numpy
python experimentos/verificar.py
```

Opciones: `--n 10000 65536 100000`, `--qmax 30`, `--seed 20261209`. N debe ser par y N/2 no primo para esta realización del lema. Para potencias de 2 se comprueban los caracteres con una FFT sobre el grupo de unidades generado por -1 y 5. Se verifican simultáneamente todos los prefijos de todas las clases de residuos para módulos 1 a qmax, no todos los intervalos posibles. La prueba teórica del lema cubre cualquier familia finita de conjuntos.

Resultados ejecutados en esta sesión: [RESULTADOS.txt](RESULTADOS.txt). Para los tres N se conserva la masa reflejada y se anula la correlación de los pesos modificados; las 5.265.990 comprobaciones de prefijos respetaron la cota teórica de Bernstein en las realizaciones examinadas. Los pesos modificados no son los pesos log-primo originales. La pequeña diferencia numérica de punto flotante en la FFT no es una violación de la identidad.

## Ronda 05

```bash
python experimentos/verificar_ronda05.py
```

[RESULTADOS-RONDA-05.txt](RESULTADOS-RONDA-05.txt) contiene la ejecución de esta versión. Se ensayan el álgebra de (10.2) **antes** de sustituir las sumas cruzadas por sus asintóticas (con Z=b-Lambda como oráculo, no obtenido de ceros), el margen determinista, el contraejemplo sintético al signo, las ventanas discretizadas y la identidad de Poisson numérica para frecuencias sintéticas. Los cálculos usan punto flotante y no aritmética de intervalos. No verifican la reconstrucción a partir de ceros verdaderos, RH, GRH, O5 ni la ausencia de excepciones de Goldbach.

## Ronda 06

Ejecutar `python experimentos/verificar_ronda06.py` (dependencias: `scipy`, `sympy`). El programa comprueba simbólicamente las derivadas, las constantes I y J y los factores del ejemplo cúbico. Ensaya la geometría de soportes para 8.000 centros reales (1.663 solapamientos) y la expansión de fase estacionaria para 39 pares de frecuencias sintéticas, incluyendo puntos estacionarios fuera y en los bordes del soporte. Véase `RESULTADOS-RONDA-06.txt` para la salida efectivamente obtenida. El error escalado de las 39 integrales se informa para comprobar consistencia de los ejemplos, no como constante efectiva universal. No se han calculado los ceros de zeta ni evaluado O5/O6 para un rango aritmético. Las pruebas matemáticas de los lemas están en los capítulos 12–14.

## Ronda 07

Ejecutar `python experimentos/verificar_ronda07.py` desde la raíz; requiere numpy, scipy, sympy. Comprueba la integral exacta de D, el producto de ventanas triangulares, la transformada del peso de Montgomery, la identidad de reflexión y CRT con secuencias sintéticas. Calcula tres promedios aritméticos usando el peso límite d(t) y Mangoldt por una criba finita. No evalúa la ventana finita original ni ceros de Riemann. Los resultados no certifican la cota uniforme de Goldbach. Salida en `RESULTADOS-RONDA-07.txt`.

## Ronda 08

Ejecutar `python experimentos/verificar_ronda08.py` desde la raíz. Usa sólo Python estándar. Valida 1752 grupos de comprobaciones: pesos racionales, identidad exacta de la covarianza, homometría y marginales, energías de intervalos y transferencia de pesos con primos reales finitos. El peso usado en la prueba numérica es el límite d, no la ventana exacta d_N. 21 de las 530 muestras no alcanzaron el umbral R_I>=X/8; se registran explícitamente y no se confunden con contraejemplos a la afirmación asintótica condicionada. Salida en `RESULTADOS-RONDA-08.txt`. No hay cálculo de ceros reales, estimación de constantes de GRH ni prueba universal.

## Ronda 09

Ejecutar `python experimentos/verificar_ronda09.py` desde la raíz. Requiere NumPy y SymPy. Semilla fija 20261209. Comprueba caracteres para q=1,...,80 (incluidos módulos no libres de cuadrados), la identidad de Gauss y ortogonalidad (20.5), 300 ventanas rectangulares y constantes racionales. El modelo artificial usa Q=210 y X=420000; una FFT redondeada controla todos los objetivos pares del intervalo y se contrasta con cinco productos escalares directos. Se usa el conteo sin peso para esa prueba, no d_N. Resultados en `RESULTADOS-RONDA-09.txt`. No se calculan ceros de zeta ni se verifica la conjetura mediante esta prueba.


## Ronda 10

Ejecutar `python experimentos/verificar_ronda10.py` desde la raíz (sólo biblioteca estándar). Se comprueban 3000 identidades racionales exactas de coeficientes del producto de Euler, 11999 identidades de Möbius para von Mangoldt (punto flotante), 24 N pares hasta 220000 y dos cortes de divisores por cada N. Se contrastan tres órdenes de sumación, la identidad de covarianza, la exclusión de factores no coprimos y la sustracción del fondo. Se utiliza el peso límite d, no el peso exacto d_N; la serie singular numérica se aproxima mediante primos hasta 240000. Las razones P_Y/(D*N*S(N)) son diagnósticas y no constituyen una prueba de un error asintótico. [Resultados](RESULTADOS-RONDA-10.txt). No se calculan ceros de zeta ni se verifica O8.


## Ronda 11

Ejecutar `python3 experimentos/verificar_ronda11.py` desde la raíz. No requiere paquetes externos. La salida está en `experimentos/RESULTADOS-RONDA-11.txt`. Verifica la identidad de Vaughan, la corrección racional de phi, el Mertens restringido, los factores locales de pares de formas, la identidad por n=pk, y las identidades ponderadas y Gram con primos reales. Se usa un peso triangular central de prueba; no se calcula la ventana espectral exacta ni ceros de zeta. No se prueban las cotas asintóticas, RH, GRH ni Goldbach.


## Ronda 12

Ejecute `python experimentos/verificar_ronda12.py` desde la raíz. Sólo usa la biblioteca estándar. La salida se conserva en `RESULTADOS-RONDA-12.txt`. Las pruebas son exactas mediante Fraction; validan los factores locales, el Gram finito y los coeficientes de las correlaciones mixtas, no GRH ni la cota para dos primos.


## Ronda 13

`python experimentos/verificar_ronda13.py` (desde la raíz; sólo biblioteca estándar). Resultado en `RESULTADOS-RONDA-13.txt`. Usa 150 Gram periódicos firmados, 384 grupos por modo de Parseval, 1000 comprobaciones de selección de progresión, 1000 de ventanas disjuntas y 2503 cotas combinatorias para potencias primas: 5037 grupos, todos con aserciones satisfechas. Son comprobaciones de identidades auxiliares y geometría discreta, no de GRH, los ceros, O11/O12 ni cotas asintóticas. Pesos racionales de ensayo, no w_N.


## Ronda 14

Ejecutar `python experimentos/verificar_ronda14.py` (SciPy requerido). Comprueba cuentas de conductores, derivadas y alias racionales, desigualdad de muestreo para funciones afines y normalizacion/cambio logaritmico con frecuencias sinteticas. Salida: `RESULTADOS-RONDA-14.txt`. No certifica GRH ni las estimaciones asintoticas.


## Ronda 15

Desde la raíz: `python3 experimentos/verificar_ronda15.py`. Sólo biblioteca estándar. Semilla fija. Resultado: 9.333 grupos de comprobaciones, todas las aserciones pasaron. Incluye Parseval multiplicativo y Gram local (complejo en punto flotante, Gram exacto entero), coprimalidad con primos reales, conteo de inductores por inversión, identidades de inclusión-exclusión de matrices Gram sintéticas, derivadas racionales exactas, presupuesto de exponentes de corte y coeficientes de Vaughan en semiprimos reales. La salida reproducible se conserva en `RESULTADOS-RONDA-15.txt`. No evalúa ceros reales ni prueba GRH, la cota global, O14 o Goldbach. Los datos sintéticos no representan estadísticas de funciones L reales.


## Ronda 16 — 100 ciclos (131–230)

```bash
python experimentos/verificar_ronda16.py
```

Salida: [RESULTADOS-RONDA-16.txt](RESULTADOS-RONDA-16.txt). 63.001 grupos de comprobación ejecutados, todas las aserciones pasaron. Se usan caracteres de módulos libres de cuadrados, raíces de unidad en coma flotante con tolerancia, fracciones exactas para factores locales y exponentes, siete identidades vectoriales de Vaughan hasta n=30.000, 280 convoluciones ponderadas con un mismo N, y comprobaciones de λ y coeficientes rugosos. La ventana sintética de la prueba de factores omitidos no es la ventana Gevrey de la teoría: sólo prueba la identidad de ortogonalidad. Los pesos triangulares de la convolución comprueban la identidad para un peso de soporte central, no la evaluación asintótica con w_N. Se conserva la salida real del script. No hay cálculo de ceros reales ni verificación de RH, GRH, O14 u O16.

## Ronda 17
Ejecutar `OPENBLAS_NUM_THREADS=1 python experimentos/verificar_ronda17.py` (NumPy, SciPy). El script usa FFT de pesos primos y von Mangoldt y compara 142 valores con sumas directas. La serie singular se evalúa con una aproximación numérica fija de C2. No es aritmética de intervalos ni una prueba rigurosa de los coeficientes por FFT. La tabla incluye el máximo y RMS de los errores normalizados, sin ajustar exponentes.

## Ronda 18

`python experimentos/verificar_ronda18.py` (numpy, scipy, mpmath). Usa una criba hasta 48*65536, coeficientes finitos de convolucion, evaluacion de las ocho primeras ordenadas mediante mpmath y cuadratura de un nucleo periodico. Resultados en `RESULTADOS-RONDA-18.txt`. Las sumas de Laplace se truncan en 48X y se calculan en doble precision; las aproximaciones de ceros no son certificadas. No es una prueba numerica de la envolvente puntual.


## Ronda 19

Ejecutar `python experimentos/verificar_ronda19.py` desde la raíz (requiere NumPy). Comprueba identidades de Euler, residuos locales racionales, descomposición por gcd, proyecciones DFT, signos de reflexión y núcleo de Poisson. Evalúa t*(J_a/q-M_q²/t²) truncando en n=40X para X hasta 65.536, q=1,2,3,4,5,6,8,12. 55.230 comprobaciones, de las cuales 32 son finitud de evaluaciones radiales. Las otras son identidades o pruebas de signo finitas, varias en aritmética racional exacta. Los datos ilustran la fórmula, no certifican tasas asintóticas, constantes efectivas, GRH ni Goldbach.


## Ronda 20

```bash
python -m pip install numpy sympy
OPENBLAS_NUM_THREADS=1 python experimentos/verificar_ronda20.py
```

[RESULTADOS-RONDA-20.txt](RESULTADOS-RONDA-20.txt). Se construyen las tablas completas de caracteres mediante CRT para los modulos pares de 4 a 512. Se verifica la ortogonalidad impar, las correcciones de cuadrados, las fibras del mapa de cuadrado y el peso emparejado mediante cuadratura independiente. Se ensayan comparadores **aritmeticos**, no espectros calculados a partir de ceros, en 143 muestras hasta 2^20; se registra su error absoluto frente al conteo de primos ponderado. Las 11.434 aserciones numericas fueron aprobadas. No se certifican las cotas asintoticas ni se verifica GRH. Los errores observados no son monotonos ni garantizan positividad para todos los N.
