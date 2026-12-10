# Ronda 10 — ciclos 69–75

Fecha: 9 de diciembre de 2026. Dos roles de revisión simulados, no procesos autónomos ni auditoría externa. Objetivo: buscar información específica de los primos que pueda impedir una excepción aislada sin repetir la estimación promedio del capítulo 20.

| Ciclo | Investigador | Verificador y resultado |
|---|---|---|
| 69 | Introducir la identidad de Möbius en un factor de Mangoldt, mantener el otro estrictamente primo. | Expansión finita exacta, k=1 nulo. Los divisores pequeños no coprimos con N no aportan por el soporte central y Y<N/4. L41 aceptado. |
| 70 | Evaluar las sumas de $\mu(d)/\varphi(d)$ y su derivada mediante Euler. | Exigir uniformidad en N; factorizar por $1/\zeta(1+s)$ y controlar la norma absoluta ponderada de $h_N$. El signo de la suma con log d es negativo. L42 aceptado bajo RH. |
| 71 | Insertar las estimaciones de primos en progresiones. | El error por módulo incluye la variación logarítmica de la amplitud. No atribuir cancelación adicional a los signos de μ. L43 aceptado bajo GRH. |
| 72 | Optimizar Y para obtener ahorro de potencia uniforme. | Y=N^(1/3) equilibra los errores; el exponente 5/6+epsilon es del bloque pequeño, no de la correlación prima-prima. P15 aceptado. |
| 73 | Aumentar Y casi hasta sqrt N usando BV. | Usar forma maximal de theta y aumentar B para las potencias. El error es logarítmico, no de potencia. RH basta para el producto de Euler. L44 aceptado. |
| 74 | Centrar el residuo en la densidad k/phi(k). | Eliminar k no coprimos con N por divisibilidad, incluido k par. Controlar todo el fondo de la cola por Mertens y variación uniforme; la correlación restante no desaparece. L45 aceptado bajo RH. |
| 75 | Formular un criterio suficiente para las excepciones de P13. | Verificar transferencia al conteo prima-prima y a C_2^c, errores y signo. P16 es una implicación válida; O8 queda abierto y no se confunde con una mejora de la cota inferior global. Se ejecutan comprobaciones reproducibles de las identidades finitas. |

## Intentos descartados

- Sustituir el factor primo por su densidad media dentro de la suma firmada con μ sin demostrar una correlación: las cotas de primer orden no justifican el producto.
- Usar el término principal de P_Y como si fuera el conteo total: T_Y puede cancelarlo.
- Aplicar el error de GRH en cada módulo hasta Y=√N y seguir obteniendo ahorro de potencia: la suma de errores no lo permite.
- Inferir un control de todos los coeficientes de Möbius a partir de la simplicidad de ceros de zeta: RH no implica simplicidad; además no ofrece las cotas requeridas de residuos del recíproco.
- Presentar un resultado sobre excepciones de una correlación conjunta de Dirichlet como una prueba puntual. El antecedente de Languasco–Perelli no elimina todas las excepciones.

## Balance

Se obtiene un término principal completo de Hardy–Littlewood para el bloque de divisores pequeños y una cota sublineal para el fondo de la cola. La correlación firmada Z_Y entre Möbius y primos continúa sin la cota inferior requerida. No se ha mejorado la cota universal de O7 ni el exponente excepcional de P13. El registro conserva las versiones anteriores sin certificarlas de nuevo. No se han evaluado ceros reales ni publicado en GitHub.
