# Ronda 05 — ciclos 22 a 27

Fecha: 09-12-2026. Se alternan los roles A (desarrollo) y B (verificación) en esta revisión; no son procesos independientes. Este registro resume los argumentos realmente desarrollados en los capítulos 09–11.

## Ciclo 22 — Corregir el objetivo cuantitativo

A: El término principal de (5.2) para q=2 es 2IN. Podemos pedir C >= -(2I-c)N, más débil que O1.
B: No afirmar que se ha probado O1 si se consigue solo el nuevo objetivo. No equivale a Goldbach sin margen y sin eliminación de potencias.
A: Se registra (10.4) y se preserva O1 como meta histórica. Aceptado.

## Ciclo 23 — Regularización en escala logarítmica

A: Aislar un entero con un spline de soporte logarítmico 1/(4N). La convolución de cajas repetidas da decaimiento de orden creciente.
B: Una ventana normalizada de una única convolución puede perder masa al crecer el orden. Además se necesita transformada no negativa para separar los signos de la forma.
A: Se convoluciona una caja de tamaño fijo con las cajas estrechas y se toma autocorrelación normalizada. Cauchy–Schwarz garantiza masa entre Delta/2 y Delta y transformada no negativa. L6 aceptado; no se atribuye positividad a la correlación resultante.

## Ciclo 24 — Truncación de ceros

A: Aplicar Mellin a la ventana y usar RH; el peso h es común a todos los enteros. T=32kN con k del orden de log N.
B: Incluir ceros negativos, multiplicidades, ceros triviales y soporte. La estimación debe ser uniforme, no una reconstrucción de valores medios.
A: Se conserva d_m, se aísla cada entero y se acota el resto por coronas diádicas usando Riemann–von Mangoldt. (9.2) aceptada bajo RH. La verificación numérica de ceros exactos no se hizo. Queda resuelto el problema auxiliar de truncación de O2, no su parte de correlación.

## Ciclo 25 — Separar una contribución positiva

A: Escribir los productos de Mangoldt a partir de Z_N y su término de polo. Los términos lineales se evalúan por suma parcial en progresiones.
B: Exigir q fijo, conservar máscara de residuos de ambos sumandos y no confundir Λ con indicadores de primos. Controlar beta_N aunque cambie la ventana con N.
A: L8 y P4 prueban que basta Q_{2,N}>=-IN/20, con margen uniforme I/10 en el término determinista y pérdida por potencias primas de orden sublineal. No se prueba esa nueva cota. El ejemplo de frecuencias simétricas con cosenos de signos opuestos descarta una demostración automática por h>=0. Aceptado como reducción, no como cierre.

## Ciclo 26 — Recuperar estructura discreta y modular

A: Expresar el núcleo de dos ceros por Poisson en cada clase residual. Intentar reducir todos los modos a uno continuo.
B: Las alturas llegan a O(N log N), por lo que puede haber fase estacionaria en modos distintos de cero; con signos opuestos incluso se anula la segunda derivada. Eliminar esos modos sin prueba no es válido.
A: L9 conserva los coeficientes modulares. L10 elimina rigurosamente solo los modos |ell|>ceil(4qT/N), con error O(log^4 N) para el peso anterior y q fijo. Se incluye el ejemplo cúbico. Aceptado; no se elimina el bloque estacionario.

## Ciclo 27 — Integración, falsación y siguiente objetivo

A: P5 deja la condición finita U_N>=-IN/20; se propone ensayar una cota unilateral con información de fase en el bloque de modos retenido.
B: P5 sigue siendo una reformulación fuerte de la positividad, no una prueba de que Montgomery la implica. La no negatividad de coeficientes, la cota de norma por Cauchy y la estimación promediada de L5 no dan esa condición. No extrapolar de comprobaciones sintéticas a ceros verdaderos.
A: Se verifica el álgebra y el núcleo en ejemplos reproducibles, no se reclama cierre. O4 (cocientes) queda como ruta alternativa, y el objetivo nuevo queda definido en (11.3). Aceptado como frontera de esta ronda.

## Dictamen

Demostrado condicionalmente a RH: reconstrucción uniforme (9.2), reducción P4 para q=2. Demostrado algebraicamente: L6 y Poisson; cota de cola L10 bajo las condiciones de regularidad y altura indicadas. Pendiente: estimación del bloque finito U_N, transferencia de Montgomery, hipótesis de cocientes, umbral efectivo y prueba universal. No se ha certificado ninguna de las nuevas deducciones en Lean ni obtenido una revisión externa. No se declara novedad científica.
