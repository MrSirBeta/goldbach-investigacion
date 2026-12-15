# v0.21 — Migración inicial a Lean 4

- Conservación de v0.20 y creación de un proyecto Lake/Mathlib.
- Traducción de identidades finitas, funciones aritméticas, reflexión, núcleos de caracteres, fibras y objetivos espectrales.
- Separación de pruebas candidatas, especificaciones analíticas y consecuencias condicionales.
- CI de GitHub y auditoría estática. No se ha compilado Lean ni modificado el repositorio remoto.

---

## 0.20 — 2026-12-11
- Formulas explicitas uniformes para el sector impar y los cuadrados, con correcciones de Euler y triviales explicitas (50).
- Cota mixta O(N^(-1/4) log^2 N) y segundo momento del espectro reescalado bajo GRH.
- Peso emparejado U(t)=2 t^(1/4) W(t) y criterio de comparacion espectral O20 (51); variante con error de transferencia N^(1/3) log^2 N y diagonal exacta (O21).
- Proyeccion exacta por fibras de chi -> chi^2 y criterio parcial O22 (52).
- 11.434 aserciones numericas auxiliares; se conserva el ZIP completo previo. No se estima el residuo O19 ni se resuelve Goldbach. Sin actualizacion remota.

## 0.19 — 2026-12-11
- Factorización de la serie singular torcida mediante caracteres cuadrados, residuos en s=1 y s=2, expansión radial de módulo fijo (47).
- Certificados de signo por reflexión de clases; identificación de formas indefinidas (48).
- Cota colectiva bajo GRH para denominadores hasta casi raíz de X, con parte de Lambert incondicional (49). Complemento pendiente.
- Comparación bibliográfica, incluida la publicación del preprint de Liu del 10 de diciembre de 2026. No se reivindica originalidad.
- Seis ciclos documentados y 55.230 comprobaciones finitas; sin certificación asintótica ni actualización remota.

## 0.18 — 2026-12-11
- Identidad de Laplace y estructura cuadrática bajo RH; positividad suavizada liminf >=1/2, incluso sin RH.
- Separación de las tres escalas y residuos de Abel de la serie de K_o; no se prueba una frontera natural completa.
- Cota angular bajo RH O(Xh log² X+1) para el residuo centrado alrededor de 0 y 1/2; prueba incondicional del componente aritmético de Lambert.
- Obstrucción por transferencia de masa en índices diádicos; no es un modelo de primos ni un contraejemplo a Goldbach.
- 4.129 comprobaciones auxiliares ejecutadas; 8 ceros numéricos y sumas truncadas sobre primos. Se conserva v0.17. Sin publicación remota.

# Historial

## 0.17 — 2026-12-11
- Nueva ruta de envolvente normalizada, capítulos 41–43. Seis pares de desarrollo/revisión documentados.
- Deducción de corrección de cuadrados, centrado por paridad y cota acumulada bajo RH.
- Factorización de la serie singular y media racional; cota de arcos estrechos bajo GRH.
- FFT hasta 2^22, 142 aserciones de muestra. No se demuestra O17 ni Goldbach, no se modificó GitHub.

## 0.16 — 2026-12-10
- 100 ciclos de desarrollo y revisión (131–230), capítulos 36–40. No son 100 teoremas nuevos.
- Identidades de ortogonalidad (36.1), (36.3) reducen el error agregado L1 de factores omitidos y triviales a O(N^ε).
- Reconstrucción lineal (36.7), sin pérdida N/sqrt V, bajo GRH. Umbrales asimétricos: error O(N^(17/20+ε)) con dos potencias; O(N^(5/6+ε)) con V=log² N y U=N^(1/3). Nuevo residuo, no mejora demostrada de su valor.
- Agrupamiento de módulos por inductor y suma parcial de Möbius, nueva cota (38.4) y recorte P33. O16 permanece abierta.
- Alternativa RH+BV con U casi sqrt N; cota inferior incondicional para el sector rugoso (39.2). Obstrucción de paridad (39.4) y certificado de Chen (39.5).
- 63.001 grupos de comprobaciones ejecutadas; todas las aserciones pasaron. Sin cálculo de ceros reales, sin cota global positiva, sin revisión independiente, sin umbral efectivo ni publicación remota.


## 0.15 — 2026-12-10
- 30 ciclos documentados (101–130), capítulos 32–35 y registro RONDA-15.
- Bajo GRH: Mertens torcido y Parseval multiplicativo reducen el principal local firmado O(LS^(3/2)N^ε) a O(LSN^ε).
- Retirada de la máscara exterior por la identidad con pesos primos; nuevo corte adaptativo Q_H por altura, con error lineal O(N^(9/10+ε)).
- En la ruta de energía, se retiran interacciones de módulos cercanos y órbitas primitivas repetidas con error O(LS² N^(-1/10+ε)). Nuevo criterio abierto O14.
- No degeneración uniforme de derivadas de orden 2/3 para módulos alejados; pruebas discretas de Van der Corput y obstrucción de la suma absoluta. Cauchy global tampoco basta (norma de los coeficientes de semiprimos).
- 9.333 grupos de comprobaciones auxiliares, todas las aserciones pasaron. No hay evaluación de ceros reales, prueba de Goldbach, cota inferior global positiva nueva, auditoría independiente ni publicación remota.

## 0.14 — 2026-12-09
- Seis ciclos 95–100: L62–L66 y P24–P26.
- Bajo GRH, energia muestreada de una funcion L y eliminacion de conductores pequenos; contribucion firmada O(Q N^(1+epsilon)/sqrt(S)).
- Ventana Gevrey explicita: truncacion O_A((N/u)log^2 N), con error de potencia arbitraria.
- Identificacion de resonancias discretas, incluso con signos opuestos. No se descartan globalmente esas parejas. O13 abierta.
- 3.049 grupos de pruebas auxiliares; todas las aserciones pasaron. Sin calculo de ceros reales, sin cota inferior global nueva, sin auditoria independiente y sin publicacion remota.

## 0.13 — 2026-12-09
- Seis ciclos 89–94: L57–L61, P21–P23, capítulos 28–29.
- Bajo GRH, principal local cruzado firmado O(LS^(3/2) N^ε), incluidos bloques balanceados.
- Ventanas de progresión de ancho u: truncación espectral T_u=(N/u)N^κ bajo GRH, con error L2 (29.5).
- O11/O12 y cota unilateral (29.7) pendientes. No se mejora la cota global ni el conjunto excepcional.
- 5037 grupos de comprobaciones exactas, todas las aserciones pasaron; no se evaluaron ceros reales. Sin auditoría externa, umbral efectivo ni publicación remota.

## 0.12 — 2026-12-09
- Cinco ciclos 84–88: L52–L56, P19–P20, capítulos 26–27.
- Factor local como serie de Ramanujan: cola uniforme para parejas distintas y Gram periódico exacto.
- Retirada firmada del modelo bajo GRH, en ambas orientaciones: O(N^(19/20+ε)) para R=N^(1/20).
- Descomposición de correlaciones mixtas y ahorro de potencia del error de centrado en la variable larga. O10 y bloques balanceados abiertos.
- 7.430 comprobaciones exactas de identidades auxiliares; todas pasaron. No se prueba ninguna asintótica por el experimento.
- Sin mejora global de la cota inferior, sin umbral efectivo, sin auditoría independiente y sin publicación remota.

## 0.11 — 2026-12-09
- Ocho ciclos 76–83: L46–L51/P17–P18; capítulos 24–25.
- Vaughan: bloque de tipo I evaluado bajo RH+BV y opción GRH; residuo con ambos factores mayores que N^1/4 salvo logaritmos en el primer corte.
- Dispersión: diagonal sublineal, factores locales cruzados explícitos y objetivo O9 abierto.
- Criba superior incondicional: cota de la rama de T_Y agrupada por n=pk con p grande y k pequeño; subrama de potencias de exponente >=2 es o(N); para k<=N^delta con delta pequeño, pérdida <= un cuarto del principal.
- 29.943 comprobaciones de identidades contando los tres grupos por caso ponderado; todas las aserciones implementadas pasaron. Peso triangular de ensayo, no d_N.
- No se prueba la cota residual uniforme ni se modifica P13. Sin auditoría externa, sin umbral efectivo ni publicación remota.

## 0.10 — 2026-12-09
- Siete ciclos 69–75: L41–L45/P15–P16; capítulos 22–23.
- Evaluación del bloque de divisores pequeños bajo GRH, con serie singular completa y error O(N^(5/6+epsilon)) para Y=floor(N^(1/3)).
- Variante RH + Bombieri–Vinogradov con Y=floor(sqrt N/log^B N), error O_A(N/log^A N) en el bloque pequeño.
- Cota del fondo de la cola bajo RH: O_epsilon(N^(1+epsilon)/sqrt Y). Nuevo residuo firmado Z_Y con factores complementarios impares coprimos con N. O8 abierto.
- Pruebas: 3000 coeficientes de Euler exactos, 11999 identidades de Möbius en punto flotante y 48 casos de descomposición con 24 N pares; todas las aserciones implementadas pasaron. Uso del peso límite d, no d_N.
- Sin mejora de la cota universal o excepcional, sin umbral efectivo ni publicación remota. No se reauditan todas las pruebas históricas.

## 0.9 — 2026-12-09
- Ocho ciclos 61–68: L35–L40/P13–P14.
- Bajo GRH, arco mayor cuadrático y mejora de la cota excepcional para el peso central a O(X^1/2 log^7 X), con margen N/2000 y D_N exacto.
- Modelo artificial de criba creciente con una excepción aislada y asintótica uniforme en todos los demás objetivos del intervalo.
- Verificación de 80 módulos, 240 vectores complejos, 300 ventanas y una instancia artificial de 105001 objetivos pares; no son verificaciones de los ceros ni de Goldbach.
- Sin cota universal, sin umbral efectivo y sin publicación remota.

## 0.8 — 2026-12-09
- Veinte microciclos 41–60: L25–L27/P10, L28–L31/P11, L32–L34/P12.
- Error determinista exacto O(sqrt N log² N) bajo RH; objetivo sublineal O7.
- Margen N/2000 en la covarianza salvo O(X^(2/3) log⁹ X) pares de [X,2X] bajo GRH.
- Contraejemplos homométricos de fase con marginales modulares y energías iguales.
- 1752 grupos de pruebas auxiliares; 21 de 530 muestras no alcanzaron el umbral R_I>=X/8 (no se consideran fallos de implementación ni contraejemplos a un teorema asintótico).
- Sin prueba universal, sin umbral efectivo y sin publicación remota.

## 0.7 — 2026-12-09
- Seis ciclos nuevos (35–40). Se conservan todos los documentos previos.
- L20–L21/P8: cotas de energía ponderada de Montgomery, interacciones lejanas y colas bajas/altas; banda crítica más estrecha y error O(N/sqrt(log N)).
- L22–L24/P9: peso de solapamiento límite, constante D exacta, contribución determinista modular y promedio diádico.
- 201 pruebas de triángulos y simetría, 40 transformadas del peso de Montgomery, 564 identidades de reflexión y CRT, integración simbólica y tres promedios discretos.
- Sin mejora lineal del bloque crítico, sin demostración de O5/O6 ni umbral efectivo, sin publicación remota.

## 0.6 — 2026-12-09
- Siete ciclos nuevos (28–34), sin eliminar formulaciones históricas.
- L11–L14: cotas sublineales de frecuencias bajas, bandas diagonales, regiones no estacionarias; P6 reduce U_N a U_N^*.
- L15–L17: ruta continua de soportes que conserva n+r=N y cotas inferiores con constantes límite.
- L18–L19: fase estacionaria uniforme y reducción a la suma de cosenos F_N. P7 y O6: margen positivo suficiente, todavía no demostrado.
- Corrección de signo en la tercera derivada de la fase de capítulo 11 (el valor del ejemplo cúbico se conserva).
- Pruebas ejecutadas: derivadas y constantes simbólicas, 8.000 centros reales y 39 integrales sintéticas; salida reproducible en `experimentos/RESULTADOS-RONDA-06.txt`.
- Sin demostración de O5/O6, sin umbral efectivo, sin publicación en GitHub.

## 0.5 — 2026-12-09
- Seis ciclos nuevos (22–27). Se preserva íntegramente el contenido matemático histórico de 0.4.
- L6–L7: ventana multiplicativa con transformada no negativa, truncación hasta O_A(N log N) y error uniforme O_A(N^-A) bajo RH.
- L8, P4: separación de una contribución positiva, módulo fijo, y criterio suficiente direccional para q=2.
- L9–L10, P5: identidad de Poisson con máscara modular y reducción a O_q(log N) modos; la cola es O_q,W(log^4 N).
- Objeciones: los coeficientes positivos no garantizan positividad; los modos no nulos pueden presentar fases estacionarias cúbicas.
- Experimentos reproducibles de la ronda 05: 3.286 comprobaciones algebraicas, 4 ventanas y 20 núcleos sintéticos. No se han calculado ceros reales.
- Pendiente: cota de U_N, transferencia desde Montgomery y umbral efectivo. Sin publicación remota.

## 0.4 — 2026-12-09
- Cuatro ciclos de investigación y revisión (18–21).
- L5: cota promediada de la covarianza bajo RH y Montgomery fuerte.
- P3: transferencia puntual de (5.4) bajo GRH y RC_D, con margen explícito c=I/2.
- Extensión a módulo primorial fijo y tolerancia negativa arbitraria bajo RC_D.
- O4: objetivo de error integrado de derivadas logarítmicas firmadas por paridad.
- Se conserva abierta la deducción desde las hipótesis iniciales y el umbral finito.

## 0.3 — 2026-12-09
- Consolidación desde el planteamiento original, con notación homogénea y 8 capítulos.
- Preservación íntegra de los documentos locales v0.1/v0.2 en `archivo/`.
- Auditoría bibliográfica de precedentes sobre correlación conjunta y estado de las hipótesis Li–Liu.
- Cinco ciclos nuevos: contraste de paridad, reducción escalar suave, obstrucción de perturbación, auditoría y objetivos verificables.
- Experimento reproducible para L2/L4, con resultados registrados.
- Correcciones de alcance: correlación de arcos menores, peso de Cesàro, soporte coprimo, precisión de truncaciones y umbral finito.
- Pendiente: desigualdad (5.4) y transferencia espectral no circular. Publicación remota pendiente.
