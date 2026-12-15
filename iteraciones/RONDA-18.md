# Ronda 18 — Tres frecuencias, desarrollo y revision

Fecha 2026-12-11. Seis pares de trabajo alternando los roles de investigador y verificador simulados, no agentes independientes. Se preserva el registro previo.

| Investigador | Verificador | Resolucion |
|---|---|---|
| Llevar las tres familias a Laplace/Mellin | Distinguir G_o, K_o, J, pesos de prime powers y polos posibles | 44.1–44.3, residuo -1/2 de la serie singular ponderada. |
| Factorizar la suma doble de ceros como cuadrado | Confirmar a=sqrt(pi)/2, signos, simetria y convergencia; distinguir eje real y plano complejo | 44.4. El margen suavizado >=1/2 resulta incluso incondicional al desplazar J a Re s>1/2. |
| Agrupar frecuencias y proponer un modo cero positivo | No asumir simplicidad ni independencia; no confundir residuo radial con polo aislado | 44.5–44.7, D_K no es holomorfa en s=1. |
| Transferir control angular mediante energia de Languasco–Perelli | Verificar el error de Lambert sin asumir cancelacion; comprobar multiplicidades de periodos | 45.1–45.3, cota O(Xh log² X+1) bajo RH; arcos log^-3 N. |
| Usar la amortiguacion de Gamma para truncar en el circulo | Examinar el limite arg z -> pi/2 y contar ceros | 45.4, crece la suma de magnitudes; no extrapolar truncacion del eje real. |
| Intentar deducir positividad puntual de los tres espectros | Construir una secuencia artificial no negativa con ceros aislados y la misma precision suavizada | 46.1, obstruccion; 46.2, objetivo puntual permanece abierto. |

Pruebas: 4.129 aserciones, incluidas 4.096 identidades de coeficientes, 8 identidades de Gamma con ordenadas numericas, 5 comparaciones del cuadrado y 20 integrales de periodo. Sumas con primos hasta 48*65536; se evalua K(1/X)/X con truncacion y doble precision. La comparacion con F_8 es ilustrativa; no se afirma que las ocho ordenadas certifiquen el espectro completo. No se certifican asintoticas ni la hipotesis RH.

Se verifica el alcance de la literatura citada, no toda la originalidad ni los 44 capitulos previos. Sin cota uniforme en el complemento, sin umbral efectivo y sin demostracion de Goldbach.
