# Ronda 07 — Concentración espectral y coherencia modular

09-12-2026. Seis ciclos nuevos (35–40). Investigador A y verificador B son roles alternados de revisión, no dos agentes autónomos ni una certificación independiente. Se conserva la notación de v0.6. No se presupone que RH, GRH o MC hayan sido resueltas.

## Ciclo 35. Aprovechar la energía de Montgomery sin perder la ventana

- A: usar la identidad de Fourier del peso 4/(4+d²) para pasar de la correlación de pares a la energía de cada banda. Se pretende retirar la cola alta sin MC fuerte.
- B: no basta multiplicar una suma acotada en L² por h(γ) si varía con γ; la suma parcial con variación de h podría perder un factor R/N. Tampoco es lícito usar el rango conjetural como teorema.
- A: representar h mediante g y, a alturas altas, mediante -γ^-2 g'' transformada. La ventana satisface ||g''||_1=O(N) uniformemente en k porque f' es diferencia de dos densidades de probabilidad y g''=f'*f'/||f||². Aplicar Minkowski, traslaciones acotadas en L² y Abel solo al peso monótono γ^-2. Usar Montgomery–Goldston en N<=U<=N²; MC fuerte solo para sqrt(N)<=U<=N.
- B: la cota (15.1) sigue; incluir las alturas negativas por conjugación. Resultado aceptado L20 bajo las premisas respectivas.

## Ciclo 36. Evitar Cauchy–Schwarz contra toda la energía

- A: descomponer V_N en bandas diádicas. Pretende eliminar las bajas con su propia energía, no con la energía total O(N log N).
- B: la forma reflejada no es diagonal en altura; hay que controlar interacciones con bandas retenidas y ambos signos.
- A: para bandas cuyos índices difieren al menos tres, la razón de magnitudes es >=4; la fase no tiene estacionarios en [1/3,2/3]. Dos integraciones por partes dan M^-2. Suma por bloque máximo con conteo O(R² log²R) y N² h h=O(1) da O(log³N). Las bandas vecinas se estiman con 2ab<=a²+b² y grado acotado.
- B: no se necesita una ortogonalidad falsa entre bandas. L21 aceptado.

## Ciclo 37. Determinar la banda crítica y su error inferior

- A: equilibrar los errores O(A_N log²N) de la cola baja y O(N⁴ log N/(B_N^*)³) de la alta. Elegir A_N~N/log^{5/2}N y B_N^*~N log^{1/2}N. Con MC fuerte, sustituir A_N~N/log^{3/2}N.
- B: los cortes deben coincidir con límites de bandas o introducir subdivisiones; se redondea a potencias de dos. Las bandas vecinas de los extremos amplían los cortes por un factor absoluto. Debe transferirse el resultado a la suma de cosenos, no solo a V_N.
- A: se usa la uniformidad de las cotas de capítulo 14 para subconjuntos de parejas. Se obtiene F_N=F_N^crit+O(N/sqrt(log N)).
- B: P8 aceptado. Esto no mejora el coeficiente de la cota inferior lineal del bloque retenido. No afirmar que O6 esté demostrado.

## Ciclo 38. Recuperar el peso de solapamiento exacto

- A: usar la masa triangular límite para cada par de enteros, a fin de recuperar las contribuciones modulares del núcleo continuo. Calcular d(t) y D.
- B: no sustituir el producto continuo por una media de N vecinos; demostrar la aproximación uniforme y verificar el factor de normalización.
- A: el soporte menor que la unidad da (16.1) exacta; el límite triangular se obtiene en norma sup a partir de la aproximación L1 de f y la normalización por ∫f². Integrar el producto de triángulos con radios min(t,1-t)/8 y max(t,1-t)/8. D=9989/6480−(32/3)log 2+(16/3)log 3.
- B: L22 aceptado. El valor D no coincide con J/64; ambos aparecen por razones diferentes. Se valida simbólica y numéricamente en el script de esta ronda.

## Ciclo 39. Separar coherencia modular y buscar mejora unilateral

- A: reemplazar el fondo continuo por la densidad de Mangoldt en cada residuo reducido de un q fijo. Propone que la componente determinista en F_N^crit sea positiva.
- B: incluir los términos cruzados y las potencias de los primos que dividen q; una cota inferior del producto original no es una cota estricta. No tomar q creciente sin error uniforme.
- A: el producto de las densidades discretas y la integral cruzada tienen ambos principal N S_q D. Se restan las contribuciones del fondo continuo JN/64. Resultado F_N^crit=(S_q D−J/64)N+C_q^c+O_q(N/sqrt(log N)). Para q=2, principal 0.013732497...N.
- B: L23/P9 aceptados con q fijo y las premisas explícitas. La cota trivial C_q^c>=−N S_q D−o(N) solo reproduce la frontera previa. No hay mejora lineal. Cualquier mejora lineal c>0 sobre esa cota para q=2 bastaría para Goldbach eventual; para recuperar O6 literal se requiere margen c>J/128.

## Ciclo 40. Contraste de la nueva constante y revisión final

- A: calcular el promedio diádico de F_N^crit/N para comprobar si la contribución determinista es la esperada. Usar el PNT en dos variables, sin conjeturar independencia de los errores puntuales.
- B: debe mantenerse el peso N y la paridad; el promedio no se puede convertir en mínimo.
- A: la medida de Mangoldt impar escalada converge a Lebesgue, y el producto de dos medidas converge en rectángulos. Integrar d(t) en la región 1<=u+v<=2, con jacobiano u+v. Se obtiene ∑Rc=(3D/2)X²+o(X²) y ∑N~(3/4)X² para N par. Así ∑Fcrit/∑N→2D−J/64.
- B: L24 aceptado, solo promedio. Se conserva O5/O6 como objetivos abiertos, con nueva banda y nueva covarianza. Se ejecutan pruebas algebraicas, de integración y de promedio discreto; ninguna es una prueba sobre ceros reales. No se reclama originalidad ni se ha verificado un umbral efectivo.

## Balance

Se obtienen cotas inferiores sublineales adicionales para bloques retirados y una descomposición modular con constante explícita positiva. El único bloque crítico restante de esta ruta sigue pudiendo cancelar completamente el término positivo. No se ha deducido Goldbach de RH ni de RH+MC. La próxima tarea es un control direccional del residuo C_2^c o de F_N^crit, no añadir una hipótesis de positividad sin demostrarla.
