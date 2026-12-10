# Ronda 14. Ciclos 95--100 (roles simulados)

Fecha: 2026-12-09. Objetivo: reducir las correlaciones residuales de (29.6) y la suma unilateral (29.7), sin convertir otra condicion equivalente en demostracion. Las siguientes son revisiones del mismo asistente bajo dos roles, no dictamen externo ni agentes independientes.

| Ciclo | Investigador | Verificador y respuesta |
|---|---|---|
| 95 | Estimar la energia de una sola funcion L en una ventana de ancho u. | No basta una media continua para muestras separadas. Se usa (30.3), conteo local, y la desigualdad de muestreo con energia de la derivada. L62 aceptado bajo GRH. |
| 96 | Agrupar caracteres por su conductor primitivo. | Un inductor puede repetirse en varios modulos. Se conserva cada aparicion y se cuentan multiplos; desigualdad triangular, sin independencia. L63 aceptado. |
| 97 | Retirar conductores pequenos del residuo firmado y de O12. | La escala de referencia es sqrt(L)S, no sqrt(LS). Con Q=S^(1/4) el error global crece de N^0.9 a N^0.95; se registra alternativa adaptativa que preserva N^0.9. P24 aceptado; no mejora la cota global. |
| 98 | Sustituir el corte N^kappa por log^2 N. | C^infty por si solo no implica decaimiento Gevrey. Se fija un bump explicito y se prueban constantes uniformes tras el cambio logaritmico; soporte estrictamente interior y masa 1. L64/P25 aceptados bajo GRH. |
| 99 | Examinar fase continua de signos opuestos y estacionariedad. | El nucleo exacto incluye desplazamientos de ventana; se conservan. El peso w_N solo tiene Lipschitz uniforme, no se presupone control de derivadas superiores. Se demuestra (31.5) para un nucleo individual sin mascara y altura pequena. No se extrapola a una cota global. |
| 100 | Intentar retirar todas las parejas de signos opuestos. | Rechazado: la fase de Poisson puede ser estacionaria en un modo no nulo. Se construye un ejemplo sintetico exacto y se incluye el paso j de la mascara. L66 y O13 documentan la frontera. |

## Pruebas

`python experimentos/verificar_ronda14.py` (Python 3 y SciPy). Se ejecutaron 3.049 grupos de comprobaciones: 1.000 cuentas de conductores por inversion, 1.000 grupos racionales de fases y derivadas, 1.000 desigualdades de muestreo para funciones afines, 1 normalizacion y 48 cambios logaritmicos numericos. Todas las aserciones pasaron. La discrepancia maxima del cambio de variable fue 1.467e-12. No se evaluaron ceros reales de ninguna funcion L; la demostracion de las cotas es analitica, no una consecuencia del experimento.

## Estado

Se han reducido dos dimensiones de la suma residual (conductor y altura), pero no se ha probado O13 ni las cotas anteriores O7--O12. No se reauditan aqui las 94 iteraciones historicas, no hay constantes efectivas para la positividad global y no se ha publicado esta version en GitHub. No se reclama originalidad bibliografica. Siguiente objetivo: estudiar la cancelacion firmada entre conductores grandes en el nucleo discreto, tomando en cuenta los modos (31.6) y sin sustituir el error puntual por una media sobre N.
