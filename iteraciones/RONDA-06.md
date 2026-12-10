# Ronda 06 — ciclos 28 a 34

Fecha: 09-12-2026. Revisión alternada de dos roles simulados; las notas documentan argumentos y objeciones, no una ejecución de agentes autónomos. Prioridad: cotas inferiores de los bloques restantes de U_N de v0.5.

## Ciclo 28: frecuencias bajas
A: Intentar estimar cada frecuencia baja por módulo. B: El número de ceros podría hacer que esa cota fuese superlineal. A: usar la norma ponderada, Poisson para diferencias y el conteo local de ceros. L11 obtiene O(Y log²Y) en energía y O(N/log^{3/2}N) para todas las parejas con al menos una altura baja. B: verificar isometría de la reflexión y la cota de energía del espectro completo mediante L7. Aceptado bajo RH, sin usar Montgomery.

## Ciclo 29: fase cúbica y bandas
A: separar signos iguales y opuestos. B: en v0.5 hay que comprobar el signo en phi''' y la posible anulación de phi''. A: las derivadas correctas dan orden dos para signos iguales y orden tres para signos opuestos. L12–L13 eliminan dos bandas de anchuras N^{1/2}/log^9 N y N^{1/3}/log^8 N. B: contar multiplicidades y todos los modos, sin asumir espaciamiento mínimo. Aceptado. No elimina toda la región cúbica ni permite atribuirle signo.

## Ciclo 30: bloque no estacionario
A: integrar dos veces donde min |phi'|>=Y. B: incluir la pérdida por las derivadas superiores de tamaño T y el factor O(log N) de modos. A: O(log^31 N) en conjunto. Se obtiene U_N=U_N^*+o(N). B: una cota con el mismo margen en U_N^* no implica literalmente la misma cota en U_N; basta para positividad, pero una desigualdad literal exige margen extra. Aceptado con la distinción de P6.

## Ciclo 31: eliminar alias sin perder la suma exacta
A: conservar solo el modo continuo ell=0. B: no se puede quitar los otros modos de U_N sin una estimación, pues podrían ser lineales. A: construir R_c con el peso de Mangoldt suavizado en centros reales, de soporte menor que 1/2; el solapamiento obliga a n+r=N. L15–L16 producen una ruta independiente. B: revisar la masa n B'_N y el factor e^{-3u/2} del jacobiano, no usar erróneamente B_N exacto. El error de masas es O(N^-2) y se incluye. Aceptado bajo RH; no se afirma equivalencia de los dos umbrales cuantitativos.

## Ciclo 32: obtener las constantes inferiores reales
A: evaluar J y la masa de la ventana. B: no confundir el margen de positividad deseado con una cota probada. A: L17 demuestra beta_N→1/8 por concentración de la convolución estrecha, y (13.7) fija la cota inferior que realmente se conoce. La contribución determinista puede cancelarse toda. B: ambos coeficientes (U_N y V_N) tienen normalizaciones diferentes. Aceptado.

## Ciclo 33: quitar las integrales de la ruta continua
A: aplicar fase estacionaria a gamma,eta positivos; para los signos opuestos ell=0 no es estacionario. B: exigir error sumable uniforme incluso cuando el punto estacionario cruza los extremos de W; W es C^1 y no C^infinito. A: cambio exacto de fase y transformada de la amplitud O((1+|xi|)^-3), porque su segunda derivada tiene variación acotada. L18 da error O(S^-3/2 log(2S)). B: signo de Fresnel, factor 2 de conjugación y parejas ordenadas. L19 obtiene la suma explícita F_N, error o(N). Aceptado; se puede verificar numéricamente el núcleo, no demostrar su cota global con esa verificación.

## Ciclo 34: nueva desigualdad y falsación
A: la meta de F_N es -JN/128; la cota ya demostrada es -(J/64+o(1))N. B: la última permite cancelación total, por lo que no se ha resuelto Goldbach. Eliminar bandas locales tampoco prueba que una conjetura de Montgomery fuerte no tenga consecuencias adicionales. A: registrar O6, mantener O5 y formular el problema de estimación bilineal con derivadas de fase explícitas. No reclamar novedad bibliográfica ni resultados de auditoría no realizados. Aceptado como avance de reducción.

## Dictamen

L11–L19: cotas y reducciones desarrolladas en esta ronda (bajo RH cuando se usa reconstrucción de primos). P6, P7: implicaciones condicionales. O5 y O6 siguen abiertos. No hay estimación efectiva nueva del intervalo finito ni prueba universal. La ruta alternativa de capítulo 14 requiere una sola suma real sin modos modulares, no un promedio de N; el margen de positividad sigue siendo el obstáculo. Se revisan signos, constantes, factores de conjugación y cotas asintóticas; no hay certificación Lean ni revisión independiente.

**Comprobación ejecutada:** `experimentos/verificar_ronda06.py`, salida en `experimentos/RESULTADOS-RONDA-06.txt`. Las identidades simbólicas, 8.000 centros reales y 39 núcleos sintéticos pasaron las comprobaciones implementadas. Los ensayos no certifican RH, la cota de F_N, ni las constantes de los errores asintóticos.
