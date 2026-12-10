# Ronda 09 — ciclos 61–68 (revisión local)

Roles simulados A (desarrollo) y B (verificación), no agentes autónomos ni auditoría externa. Cada ciclo corresponde a un paso identificable de los capítulos 20–21. Se conservan las versiones previas.

| Ciclo | A: desarrollo | B: objeción y resolución |
|---|---|---|
| 61 | Sustituir la cota puntual de cada carácter por energía de intervalos cortos. | No atribuir una ley de correlación conjunta a Montgomery ordinaria. Derivar (20.1) directamente de GRH, conteo local y fórmula explícita. |
| 62 | Separar alturas en T=X/h. | Controlar la cola infinita en L2, multiplicidades, términos triviales, caracteres inducidos y potencias primas. Los argumentos de Schur, Minkowski y masa (20.3) cierran L35. |
| 63 | Convertir la energía en arcos cortos. | El corte en extremos del intervalo puede crear errores. Se utiliza un peso compacto fijo y se prueba Gallagher por Plancherel; se justifica el rango xi pequeño y Poisson para el término principal. L36 aceptado. |
| 64 | Sumar en numeradores de los arcos. | No usar la identidad de Gauss primitiva para todos los caracteres. Parseval aditivo da el máximo sqrt(q) y la ortogonalidad multiplicativa da (20.5), incluso para inducidos. L37 aceptado. |
| 65 | Ampliar P a sqrt(X)/log²X. | Cauchy debe aplicarse globalmente después de (20.6); las pérdidas son o(X). Verificar disjunción, aproximación de Dirichlet y máximo de arcos menores. L38 aceptado. |
| 66 | Transferir a la covarianza original. | Conservar el peso exacto D_N y asegurar el margen sin ocultar los errores. Meseta 13X/120, umbral X/400 y d_* dan 0.00065536N en R_c^p. P13 mejora la cuenta excepcional a O(X^1/2 log^7 X) bajo GRH. |
| 67 | ¿Una única excepción podría forzarse por acoplamiento reflejado? | Construcción L39: verificar la ausencia del punto fijo, independencia sólo cuando N no es X y corrección de la diagonal. Es un modelo artificial, no un contraejemplo a las hipótesis de ceros. |
| 68 | Concentración simultánea y recuperación de la serie singular. | Verificar cuántos términos cambian por pareja, la unión sobre O(X^4) consultas, el primorial creciente y la cola de factores locales. Se acepta P14 como obstrucción abstracta a extrapolar promedios; no se acepta como prueba de independencia lógica. |

## Resultado

Bajo GRH, se demuestra para nuestro peso central $C_2^c(N)+2D_N N\ge N/2000$ salvo $O(X^{1/2}\log^7X)$ pares en $[X,2X]$. Es una mejora respecto de v0.8, no un récord sobre Goldbach. O7 y la cota puntual universal siguen abiertas.

El experimento de esta ronda comprueba identidades de caracteres, el solapamiento de ventanas rectangulares, las constantes racionales y una instancia finita del modelo de reflexión. No se calculan ceros reales ni se certifican teoremas asintóticos mediante el programa.

## Próxima frontera

Intentar un control de fase sobre los objetivos excepcionales, preferiblemente una estimación uniforme unilateral de la contribución de arcos menores o un argumento aritmético que excluya el acoplamiento reflejado extremo de P14. No continuar acumulando estimaciones de distribución o energía sin demostrar que inciden en el objetivo puntual. Las constantes efectivas y la cobertura del rango finito quedan pendientes. No se ha actualizado GitHub.
