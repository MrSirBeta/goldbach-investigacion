# Ronda 13 — ciclos 89–94

Roles alternados de desarrollo y verificación, no agentes autónomos ni revisión externa.

| Ciclo | Desarrollo | Objeción y resolución |
|---|---|---|
| 89 | Orientar la dispersión con Möbius en el interior incluso si su variable es más larga. | Se usa la energía del bloque no centrado y la retirada del fondo de (24.8) sólo donde corresponde. L57. |
| 90 | Agrupar los coeficientes firmados en clases módulo r y aplicar Mertens bajo GRH. | Las restricciones (u,N)=1 y el peso b_N(u) se expanden antes de aplicar el resultado uniforme de Ye; Parseval conserva el Gram positivo por cada modo. L58. |
| 91 | Truncar el Gram local y controlar la cola. | Se separa la diagonal antes de usar la serie infinita, y se toma R≈sqrt(S). El resultado es sobre el principal local, no sobre primos reales. P21–P22. |
| 92 | Usar ventanas suaves de radio u/2 para seleccionar la progresión módulo u. | La ventana tiene g(0)=1 e integral 1; el soporte estricto conserva exactamente el objetivo N. L59. |
| 93 | Aplicar la fórmula explícita con corte T_u=(N/u)N^κ. | Se conservan los caracteres no primitivos, sus factores de Euler omitidos, los ceros centrales y ambas ordenadas. La cola se estima por integración por partes, no por cancelación conjetural. L60–L61. |
| 94 | Trasladar la energía residual y el signo original a los ceros. | El error de reconstrucción L2 es sublineal a la escala del bloque; no se confunde esta precisión con una cota de la energía. O11 y O12 permanecen abiertos. P23. |

## Resultado de la revisión

Bajo GRH, (28.5) controla el principal local cruzado firmado por O(LS^(3/2) N^ε). El argumento evita el término R sqrt(N) de la ruta anterior y funciona en el balance. La identidad (28.6) reduce la energía real a una desviación cruzada. La fórmula (29.4) representa el residuo mediante ceros de conductores divisores de u, con altura T_u y error L2 (29.5). La escala del balance es T_u≈N^(1/2+κ). El objetivo de cota superior O12, o el objetivo unilateral de (29.7), sigue abierto. No se ha mejorado el conjunto excepcional P13, la cota inferior global o el umbral finito. No se ha deducido O12 de Montgomery ni de la correlación conjunta de Languasco–Perelli.

## Comprobaciones ejecutadas

`python experimentos/verificar_ronda13.py`: 150 identidades de Gram periódico, 384 modos de Parseval, 1000 ventanas selectivas, 1000 comprobaciones de disjunción y 2503 cotas combinatorias de pares de factores asociados a potencias primas. Total: 5037 grupos de comprobaciones; todas las aserciones implementadas pasaron. Se emplean pesos racionales de ensayo para el Gram, no el peso w_N real. No se han calculado ceros ni probado ninguna cota asintótica numéricamente.

## Próximo paso

Estudiar (29.6) conservando los pesos de Möbius, los caracteres y la dependencia conjunta de u,v,t. Buscar una cota unilateral de (29.7) antes de imponer la condición más fuerte O12. No suponer cancelación entre módulos ni sumar ahorros de rutas alternativas como si fueran independientes.
