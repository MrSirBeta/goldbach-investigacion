# Ronda 17: envolvente analoga a Riemann

Fecha: 2026-12-11. Continuacion de v0.16. El nuevo trabajo se organiza en seis pares desarrollo/revision; no se afirma haber ejecutado agentes autonomos ni se revalida de forma independiente el registro anterior de 230 ciclos.

| Investigador | Verificador | Resolucion |
|---|---|---|
| Proponer una envolvente normalizada de raiz cuadrada | Distinguir G y R y comprobar que la nueva hipotesis no se deduce de RH | (41.1) implica RH por la equivalencia acumulada y Goldbach eventual; no se afirma el reciproco. |
| Restar las potencias de primos | La correccion de cuadrados es del mismo orden que las oscilaciones acumuladas de ceros | Deduccion exacta de (41.2), correccion -4/3 X^(3/2). |
| Centrar por paridad y extraer los ceros simples | Revisar el factor 4 y el caso 2+2 | Identidad (41.3), expansion (41.4) para N>=6; criterio O17. |
| Aplicar la formula acumulada al nuevo residuo | No diferenciar un O ni confundir promedio ponderado con promedio de cocientes | Cota (41.5), promedio (41.6); resultados clasicos de ventanas log^2 son mas fuertes. |
| Factorizar la serie singular y sus frecuencias | No declarar polos si pueden existir cancelaciones | (42.2) y (42.3); posibles polos rho/2 de la serie ponderada, antecedente Goldston-Suriajaya. |
| Estimar la funcion de error en arcos racionales | Verificar ortogonalidad, longitud y suma sobre numeradores; no extender la cota al complemento | (43.7), ahorro para Q<N^(1/3) por una potencia; el complemento firmado queda abierto. |

Comprobaciones: script de FFT hasta 2^22, 142 aserciones directas en muestras; coeficiente de cuadrados y medias racionales para q=1..12. Se documentan los valores desfavorables al supuesto de una constante fija pequena: crecen el maximo y el RMS normalizados por sqrt(N)log N. No se calculan ceros reales en esta ronda. No se han estimado constantes efectivas ni auditado la originalidad de las deducciones ni la totalidad de capitulos historicos.

Siguiente problema preciso: prolongar (43.7) a arcos mas anchos mediante correlaciones con fase de Dirichlet o evaluar unilateralmente el complemento. Una cota puntual O17 y el criterio O17-angular son objetivos distintos; ninguno se ha demostrado. No confundir la mejora del error auxiliar con una mejora del margen global de Goldbach.
