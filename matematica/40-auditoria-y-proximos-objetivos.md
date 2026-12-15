# 40. Auditoría de cierre: qué mejora y qué permanece abierto

Ronda 16, ciclos 221–230. No se ha demostrado Goldbach. No se han computado ceros reales de funciones L. Los dos roles son simulados, no una revisión independiente. Los 100 ciclos de esta ronda son unidades de desarrollo, objeción y comprobación; no son 100 nuevos teoremas ni una medida de distancia a la solución.

## Dependencias activas

1. Identidad aritmética (24.1) y soporte del peso (17.1) → descomposición (24.2).
2. RH + PNT en progresiones bajo GRH, L42 y L47 → evaluación de P_U−J en P32.
3. Fórmula explícita de caracteres, L59/L60 y Gevrey L64 → representación finita. La ortogonalidad en los factores omitidos (36.1) y en los ceros triviales (36.3) da las nuevas cotas agregadas (36.5); Mertens y eliminación de potencias → (36.7). GRH sigue siendo hipótesis.
4. Combinar 2–3 sin Cauchy → (37.2) con U=N^(1/3), V=log² N; no se conserva el Z anterior, sino un residuo con nuevos umbrales.
5. L70 y L87, aplicados por banda común → corte P33 y (38.5). El ahorro sólo afecta términos auxiliares; la nueva desigualdad O16 es una hipótesis abierta.
6. Ruta alternativa con RH+BV → (37.5); criba superior incondicional → (39.2). No se combina este recorte con la ruta 4, pues U y V cambian.

## Revisión de límites y criterios

- No se deduce O16 de la cota de truncación, ni de (38.6), ni de la correlación de Montgomery. La hipótesis GMC(θ) de Languasco–Perelli (Mathematika 43, 1996, pp. 349–361) se formula con un mismo módulo q y produce un conjunto excepcional O_ε(X^ε) en intervalos de longitud X^(2θ), bajo GRH y GMC. Ese resultado no significa cero excepciones y no estima directamente el residuo con módulos distintos, pesos μ y entero N fijo.
- Una cota con margen lineal positivo para el nuevo residuo sigue siendo suficiente. La mejora de exponente 9/10 a 5/6 es una mejora del error **en la ruta espectral de Vaughan**, no una cota nueva sobre el valor del residuo. El exponente 5/6 ya había aparecido en v0.10 con otra descomposición. No se declara un récord.
- El criterio cuadrático O14 de v0.15 se conserva con sus propios umbrales y rango. En particular no se usan sus estimaciones que dependen de t≥N^(1/5) en los bloques de t polilogarítmico de v0.16.
- El resultado eventual condicionado a O16 exige después un umbral efectivo y verificar el intervalo finito. RH/GRH/Montgomery se mantienen como hipótesis; los anuncios/preprints históricos del proyecto no se tratan como teoremas certificados. Esta ronda no reaudita todos los documentos históricos ni la originalidad de cada lema.

## Prioridad concreta de próxima ronda

Para el residuo de (38.5), separar la parte de conductores grandes con alturas H≈L y calcular una cota **firmada** después de sumar sobre caracteres distintos, no valores absolutos de los ceros. Buscar una estimación uniforme de tipo II que controle la fase conjunta en ese rango. Como contraste, para la ruta BV de capítulo 39 estudiar el coeficiente de Vaughan agrupado por divisor primo más pequeño cuando n tiene al menos un factor ≤U. Antes de aceptar una mejora, especificar si es una cota inferior del residuo completo o un error auxiliar y si los parámetros se mantienen. No suponer Chowla sobre primos desplazados, Hardy–Littlewood o una versión equivalente a la conclusión sin etiquetarla.

## Fuentes y comprobaciones

La prueba del teorema de criba utilizado se contrastó con las páginas 19–20 de las notas de Kevin Ford. El resumen institucional de Languasco–Perelli se verificó para distinguir el resultado de excepciones de una afirmación universal. La referencia Ford–Maynard y el artículo de Mangerel se utilizan como contexto, sin atribuirles una solución de Goldbach. El script `experimentos/verificar_ronda16.py` ejecuta identidades finitas, no estimaciones de ceros ni constantes asintóticas. Su salida se guarda sin editar en `experimentos/RESULTADOS-RONDA-16.txt`.
