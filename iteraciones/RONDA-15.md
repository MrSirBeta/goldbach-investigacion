# Ronda 15 — 30 ciclos de investigación y verificación (101–130)

Fecha: 2026-12-10. Investigador A y Verificador B son dos roles alternados por el mismo asistente. No son dos agentes autónomos ni una revisión por pares. Cada fila documenta un paso concreto de la deducción o una falsación, no 30 descubrimientos independientes. Se parte de la versión 0.14, se conservan sus archivos y no se publica en GitHub.

| Ciclo | Investigador A: desarrollo | Verificador B: objeción, corrección y resultado |
|---|---|---|
| 101 | Fijar el objetivo unilateral de (30.7). | Se exige no perder el signo de μ y no sustituir D_N por su límite. Se conserva el peso exacto y se distingue el objetivo lineal de la ruta cuadrática. |
| 102 | Auditar las escalas de Vaughan. | U=V=N^(1/5) implica LS~N, S,L>>N^(1/5), u,t=o(N). Se mantiene esta elección y no se usa una escala N² para el Gram. |
| 103 | Reusar la serie de Ramanujan local. | (26.2) se verifica sólo para u≠v; c_r(0)=φ(r), por lo que la serie infinita no puede usarse en la diagonal. Conservar R finito en esta última. |
| 104 | Sustituir Mertens por su versión torcida. | La uniformidad en el módulo es necesaria. Se contrasta Gao–Zhao y Ye; se usa la consecuencia de GRH (32.1) sólo en rango polinómico de conductores y x. |
| 105 | Obtener (32.1) por Perron y 1/L. | El carácter principal no crea un polo en 1/L. Extremos semienteros, altura N^(2C+2), factores inducidos de Euler y parámetros pequeños permiten la cota. L67 aceptado condicionado a GRH. |
| 106 | Insertar divisibilidad h y coprimalidad con N. | No se puede multiplicar μ(hm)=μ(h)μ(m) sin (h,m)=1. Se introduce un carácter principal para imponer la condición; la progresión sigue con conductor polinómico. (32.2) aceptado. |
| 107 | Estimar la transformada multiplicativa de A_r. | Expandir u/φ(u), no estimarlo antes de la suma. La serie ∑1/(φ(h)√h) converge. Se obtiene el mismo ahorro para todos los caracteres, incluidos inducidos. |
| 108 | Usar Parseval en el grupo de unidades. | La normalización correcta es 1/φ(r), no 1/r. El caso r=1 se interpreta como un término. (32.3) aceptado; se elimina el factor r de la estimación anterior. |
| 109 | Aplicar Parseval aditivo y sumar todos los modos. | Q_r<=r∑|A_r|², r no r². Al ponderar por 1/φ(r)² el coste es armónico; P_R=O(LS N^ε) uniformemente. No se introduce una segunda serie singular. |
| 110 | Optimizar la cola local y el error de dispersión. | Tomar R~S y θ cercano a 1 en (26.2); separar diagonal y absorber epsilons auxiliares. (32.6)–(32.7) aceptadas. Es error de modelo, no cota superior del Gram de primos. |
| 111 | Retirar la máscara (t,N)=1. | Si un primo divide t y N, divide N−ut, pero es <=t<N/4<=N−ut. El peso primo es cero. No es lícito retirar la condición para Λ sin controlar potencias. L69 conserva la identidad exacta de F. |
| 112 | Extender la reconstrucción a las clases prohibidas. | Reexaminar (29.5): polo, factores omitidos, potencias y ceros triviales no requieren la máscara. Se obtiene (33.1), no una igualdad de cada término de ceros por separado. |
| 113 | Usar un corte espectral común en cada bloque. | u~S y L~N/S hacen suficiente C L log²N. El corte no depende de t y cuenta multiplicidades; se conserva la cola Gevrey. No se recortan ceros centralmente por presunta simplicidad. |
| 114 | Estimar el Gram integral de una banda H. | La cantidad de ceros es O(H log N), no O((N/u)log N) para bandas bajas; el núcleo de diferencia tiene suma local O(log N). Se obtiene u²H con decaimiento en H/L. |
| 115 | Trasladar la estimación a muestras de paso u. | La media continua sola no controla muestras. Se aplica también al test g' y se usa la desigualdad de muestreo (30.4). (33.2) aceptada para subcolecciones independientes de t. |
| 116 | Sumar conductores por banda. | Un carácter primitivo puede inducirse varias veces: ∑_u n_u(Q)/φ(u)<<Q N^ε, conservando todos sus pesos. Se prueba (33.3) con Cauchy, no suponiendo cancelación. |
| 117 | Elegir el corte óptimo bajo el presupuesto N^(9/10). | Q_H=min(max J, max(1,floor(N^.4/√H (1+H/L)^2))). El redondeo a 1 cuesta a lo sumo N/√S, permitido. No se presenta como un óptimo absoluto; es una elección factible. |
| 118 | Examinar bandas bajas balanceadas y desequilibradas. | Exponente balanceado .4−b/2, ejemplo b=1/8 -> 27/80. En S<=N^.3,H<=N^.2 se pueden retirar todos los conductores. El corte no elimina las bandas altas ni todos los módulos grandes. |
| 119 | Reensamblar el residuo firmado. | Sumar bloques/bandas cuesta sólo logaritmos. Conservar el signo menos de Z en F=-Z+E. (33.4) aceptada bajo GRH, la nueva desigualdad sigue abierta. |
| 120 | Separar la diagonal de módulos. | La fórmula explícita completa por u da norma² sumada O(LS N^ε) por la cota trivial de Λ. No se puede alegar que recortar ceros disminuye siempre la norma. (34.1) aceptada. |
| 121 | Controlar la diagonal tras el recorte de conductores. | ∑(n_u/φ(u))²<<Q²/S N^ε usando máximo y suma. Por banda la energía retirada es O(N^.8+ε), y la diagonal restante O(N^1+ε). L71 aceptado. |
| 122 | Agrupar los inductores idénticos repetidos entre módulos. | Se conserva la conjugación de caracteres; el número de módulos múltiplos de q es O(S/q). La suma absoluta de normas por órbita es O(√N/q N^ε); sumar cuadrados sobre órbitas cuesta log N. (34.3) aceptada. |
| 123 | Retirar las dos diagonales. | Incluir–excluir la intersección módulo/órbita. (34.4) es exacta para parejas ordenadas. Distintos inductores pueden tener igual conductor; no se afirma que este sector se haya retirado. |
| 124 | Retirar también módulos próximos. | Por 2ab<=a²+b² y máximo 2D+1 vecinos, el error es O((1+D)N^1+ε); las mismas órbitas se restan con (34.3). Tomar D=S N^(-.1) da (34.7). |
| 125 | Formular el nuevo criterio cuadrático. | Requiere cota SUPERIOR de C(D), no la inferior que da positividad del cuadrado. Con 0<σ<1/20 el error de cercanía y (33.4) son compatibles. O14 aceptado como implicación, no demostrado. |
| 126 | Demostrar no degeneración de fases con módulos alejados. | Se mantienen los desplazamientos z,z': D>>S²/N porque L>>N^.2. Identidades de derivadas (35.2) producen (35.3); no se sustituye la fase exacta por la de los centros. |
| 127 | Aplicar pruebas discretas de segunda/tercera derivada. | Dividir en niveles diádicos y signos con número de componentes controlado por ecuaciones polinómicas. Verificar los exponentes de Van der Corput en las notas de Elkies. La cota (35.5) sobrevive a los alias de primer orden. |
| 128 | Intentar sumar las cotas individuales sobre todos los ceros. | Rechazado como solución: el recuento absoluto en balance sigue del orden N²S N^(-1/60), no NS N^(-2σ). El ahorro individual no demuestra ahorro global; se registra la obstrucción. |
| 129 | Buscar una cota global por Cauchy en los coeficientes de Vaughan. | Los semiprimos balanceados tienen coeficiente −log n y dan ∑|b|²>>N log N por PNT, incluso sin recurrir a Goldbach. Esta ruta sólo con las dos normas no proporciona o(N). L77 aceptado, no se afirma imposibilidad general. |
| 130 | Auditar la relación con GMC y la conclusión. | Languasco–Perelli controla un conjunto excepcional, no demuestra O14. Clay reconoce anuncio de RH, no se usa como prueba propia de GRH. Se conservan ambos objetivos abiertos, sin umbral efectivo ni certificación independiente. |

## Resultados aceptados y alcance

- L67–L68, P27: reducción del principal local de LS^(3/2) a LS, con N^ε, bajo GRH.
- L69–L70, P28–P29: retirada de la máscara, corte conjunto q/altura, reconstrucción unilateral con error N^(9/10+ε).
- L71–L73, P30–P31: exclusión de módulos próximos y órbitas primitivas repetidas; nuevo objetivo O14 sobre los cruces alejados.
- L74–L78: no degeneración, cotas individuales de núcleos discretos y límites demostrados de las estimaciones empleadas.

Los experimentos de `experimentos/verificar_ronda15.py` validan identidades finitas y desigualdades combinatorias, no GRH ni los ceros reales, ni las cotas asintóticas. La salida exacta se conserva en `RESULTADOS-RONDA-15.txt`: 9.333 grupos de comprobaciones, todas las aserciones pasaron, incluidos 2.360 casos exteriores prohibidos con primos reales.

El trabajo queda en 130 ciclos acumulados **documentados**. El número no cuantifica la proximidad a una demostración. Las cotas auxiliares de la ronda son más fuertes; la cota inferior global de Goldbach sigue sin una mejora positiva uniforme y la demostración permanece abierta.
