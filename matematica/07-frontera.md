# 7. Frontera de investigación y dependencias

Estado actualizado al 10-12-2026. La última sección contiene las prioridades vigentes. No hay una demostración universal en este repositorio.

## Contraste con literatura reciente

- El anuncio de Alpöge del 20-11-2026 incluye RH y GRH de Dirichlet; se reportan comprobaciones independientes de Lean. Clay (04-12-2026) reconoció el anuncio y describió un proceso de comprensión y evaluación aún en curso. No se ha reproducido la comprobación en este proyecto. Mantener RH y GRH explícitamente como premisas de las reducciones.
- Li–Liu (13-11-2026) proponen, bajo GRH y una hipótesis espectral adicional, positividad eventual de un conteo central suave. Usan caracteres impares módulo N y un operador residual en Hardy; su método no es nuestro operador diagonal construido a partir de los ceros. La nota institucional establece el alcance del resultado, no una verificación propia de todo el manuscrito.
- Fu reporta refutación formal de la hipótesis fuerte R, y deja abierta S. La comunidad `goldbach-spectral-bridge` informa de reducciones adicionales y criterios de norma. No se han auditado sus archivos Lean ni la equivalencia exacta de todas sus definiciones. No volver a proponer R como si estuviera abierta.
- Languasco–Perelli (1996) ya obtuvieron, condicionalmente a una hipótesis cruzada de correlación de Dirichlet, $O_\epsilon(X^\epsilon)$ excepciones en intervalos de longitud $X^{2\theta}$. Por muy pequeño que sea epsilon fijo positivo, esta cota no excluye una sola excepción. No confundir $X^\epsilon$ con una cantidad que tiende a 0.
- Kandhil–Languasco–Moree (13-02-2026) deducen, bajo GRH y una conjetura de correlación cruzada de Dirichlet, mejoras en el error del teorema de los primos en progresiones y Elliott–Halberstam. No anuncian una demostración de Goldbach. La distribución en progresiones, incluso muy fuerte, no equivale a la correlación binaria puntual.

## Mapa de resultados

| ID | Enunciado | Estado |
|---|---|---|
| L1 | Error por potencias primas $O(\sqrt N\log^2N)$ | Demostración elemental |
| I1 | Fórmula explícita y reconstrucción de saltos | Identidad clásica, hipótesis RH para frecuencias en 1/2 |
| I2 | Reflexión, traza PSD, proyecciones | Identidad elemental, no positividad estricta |
| I3 | Serie singular local positiva | Demostración elemental |
| I4 | Matriz de caracteres y Fourier | Identidades y cotas de norma |
| I5 | Parseval para momentos y convolución | Identidades clásicas |
| P1 | Cuarto momento unilateral suficiente | Implicación condicional |
| P2 | Certificado mediante aproximación euclídea | Implicación demostrada; precisión uniforme no auditada |
| L2 | Contraste par/impar de caracteres módulo N | Identidad de ortogonalidad clásica |
| L3 | Reducción a covarianza suave, ecuación (5.2) | Demostrada bajo GRH y módulo fijo |
| L4 | Perturbación de pesos con pares nulos, (6.1) | Demostración probabilística por Bernstein |
| O1 | Cota unilateral uniforme (5.4) | ABIERTA |
| O2 | Transferir correlaciones de ceros ponderadas a O1 | ABIERTA |
| O3 | Cota efectiva y cobertura de casos finitos | ABIERTA, depende de O1/O2 |

## Próximos objetivos, en orden

1. **Objetivo principal (O1):** para W simétrica suave fija y q par fijo, derivar (5.4) de una propiedad espectral más tratable que la conclusión. Comenzar con q=2; la singularidad local ya tiene cota positiva. Si se necesita una propiedad nueva, indicar explícitamente si es más fuerte, más débil o no comparable con Goldbach cuantitativa.
2. **Transferencia de fase (O2):** escribir los términos de (5.2) con fórmula explícita truncada y todas las correcciones para Dirichlet. Estimar por separado el error de truncación y la covarianza reflejada; no tomar absolutos antes de identificar el contraste de fases. Comparar con los núcleos de Languasco–Perelli y con el promedio ponderado por paridad de Li–Liu. Una estimación de varianza o un promedio en N no es suficiente.
3. **Ruta alternativa:** estudiar una forma cuadrática en la dirección particular de Li–Liu en vez de la norma de todo su operador. Para transferir un lema, reproducir las definiciones del operador, el vector y las constantes desde el original; verificar que no se está suponiendo de forma circular una versión cuantitativa de Goldbach. La comparación sigue pendiente.
4. **Prueba de falsación:** aplicar la perturbación L4 a todo argumento basado solo en discrepancias lineales, energía simétrica o distribución modular. Si el argumento también concluiría positividad para esos pesos perturbados, localizar dónde usa una propiedad exclusiva de primos. No descartar una ruta que sí use la información de fase genuina.
5. **Umbral:** si se consigue una estimación eventual, obtener constantes efectivas. Verificar independientemente que el rango finito restante esté cubierto por una comprobación publicada o una nueva comprobación certificada. No sustituir esto por ejemplos numéricos pequeños.

Las simulaciones y la verificación algebraica no reemplazan una revisión matemática independiente. No se han auditado exhaustivamente las referencias; los objetivos son falsables, no afirmaciones de originalidad.

## Actualización v0.4

Ver [capítulo 08](08-cota-unilateral.md): L5 demuestra una cota promedio bajo RH y Montgomery fuerte; P3 establece O1 condicional a la conjetura adicional RC_D mediante el resultado de Gou–Wang–Xu. O1 y O2 siguen abiertos bajo las hipótesis iniciales. O4 (estimación integrada con signo de paridad, ecuación (3.12) del preprint) es el nuevo objetivo específico. No se afirma novedad de los argumentos ni se ha auditado completamente el artículo.

## Actualización v0.5 — separación de truncación y correlación

| ID | Enunciado | Estado |
|---|---|---|
| L6 | Ventana de masa estable con transformada no negativa | Demostrada |
| L7 | Reconstrucción uniforme con T=O_A(N log N), error O_A(N^-A) | Demostrada bajo RH |
| L8 | Descomposición de R en Q más contribución determinista y error | Demostrada bajo GRH, RH basta para q=2 |
| P4 | Q >= -IN/20 suficiente para Goldbach eventual | Implicación bajo RH; antecedente abierto |
| L9 | Poisson con máscara residual | Identidad demostrada |
| L10 | Truncación a O_q(log N) modos; cola O_q,W(log^4 N) | Demostrada para el peso fijo |
| P5 | G(N) >= U_N + IN/10 - O(sqrt(N) log^2 N + log^4 N) | Demostrada bajo RH |
| O5 | Q o U con cota inferior -IN/20 uniforme | ABIERTA (cualquiera de las dos cotas basta; no se afirma equivalencia literal sin margen de error) |

La parte de truncación de O2 se considera resuelta con L7 para el núcleo concreto del proyecto. La parte de correlación sigue abierta. El objetivo principal operativo es U_N >= -IN/20, con U_N definido en capítulo 11. No se exige resolver O1, que era más fuerte de lo necesario. O4 permanece como ruta alternativa basada en cocientes de funciones L.

Prioridad para futuras revisiones: estimar conjuntamente las fases de los pares de ceros en los modos conservados, y no solo su proyección gamma-eta. Separar regiones no estacionarias, estacionarias ordinarias y degeneradas; evaluar la interacción ponderada con los factores h y c_{q,N}. No se ha obtenido una cota suficiente en esas regiones. Las estadísticas de promedios, la positividad de h y Cauchy–Schwarz no son una demostración del objetivo. Si se obtiene una cota eventual, resolver también O3.

## Actualización v0.6 — nuevas cotas inferiores

| ID | Enunciado | Estado |
|---|---|---|
| L11 | Frecuencias bajas: contribución O(N/log^{3/2}N) | Demostrada bajo RH |
| L12 | Cota uniforme individual por van der Corput de órdenes 2 y 3 | Demostrada |
| L13 | Bandas diagonales con aporte O(N/log²N) | Demostrada para este núcleo |
| L14 | Zonas no estacionarias con margen Y: O(log^{31}N) | Demostrada |
| P6 | U_N=U_N^*+o(N) | Demostrada bajo RH |
| L15–L17 | Soportes y fórmula de la ruta continua, beta_N→1/8 | Demostradas bajo RH para la reconstrucción y el término cruzado |
| L18 | Fase estacionaria uniforme O(S^-3/2 log S) | Demostrada |
| L19 | V_N=F_N+o(N) | Demostrada bajo RH |
| P7 | G(N)>=F_N+JN/64-o(N) | Demostrada bajo RH |
| O6 | F_N>=-JN/128, o cualquier margen lineal equivalente suficiente | ABIERTA |

Cota inferior disponible: F_N>=-(J/64+o(1))N, J=124/2835. No alcanza O6. La nueva ruta es alternativa a O5, no una prueba de esa desigualdad. La prioridad es obtener cancelación con signo en la suma de (14.2). Ver [capítulo 14](14-suma-de-cosenos.md) para las derivadas de fase, los bloques excluidos y la cota absoluta insuficiente. No se declara resuelta la parte de correlación de O2.

## Actualización v0.7 — banda crítica y contribución modular

| ID | Enunciado | Estado |
|---|---|---|
| L20 | Energía de bandas mediante el peso de Montgomery y g'' de norma O(N) | Demostrada; rango bajo adicional condicionado a MC fuerte |
| L21 | Interacciones lejanas O(log³ N) | Demostrada |
| P8 | F_N=F_N^crit+O(N/sqrt(log N)) | Demostrada bajo RH, corte inferior mejor bajo RH+MC fuerte |
| L22 | Peso límite de solapamiento y D explícita | Demostrada |
| L23 | Separación de contribución modular de F_N^crit | Demostrada bajo RH para q=2; GRH para cota cuantitativa en q fijo |
| P9 | C_2^c(N)>=−(2D−c)N para algún c>0 fijo | ABIERTA; suficiente para Goldbach eventual |
| L24 | Promedio ponderado de F_N^crit/N → 2D−J/64 | Demostrada bajo RH |

El bloque crítico bajo RH tiene alturas entre N/log^{5/2}N y N sqrt(log N) (redondeadas a potencias de dos); con MC fuerte se retiran también alturas hasta N/log^{3/2}N. El coeficiente de la cota inferior de F_N^crit no ha mejorado. Se debe probar un margen positivo sobre −2DN para la covarianza reflejada continua, o controlar el signo de las fases del bloque crítico. El promedio positivo no excluye excepciones. No se ha probado O5, O6 ni la validez de RH o MC.

## Actualización v0.8 — precisión del fondo y cotas con excepciones

| ID | Resultado | Estado |
|---|---|---|
| L25–L27 | Variación uniforme de d_N; fondo exacto 2D_N N con error O(sqrt N log² N), menor coste de potencias | Demostrados; RH en el error del PNT |
| P10/O7 | C_2^c >= -2D_N N + N^(1/2+delta), 0<delta<1/2 | Implicación bajo RH; antecedente ABIERTO |
| L28–L31/P11 | C_2^c >= -2D N + N/2000, salvo O(X^(2/3) log⁹ X) pares en [X,2X] | Demostrado bajo GRH; no uniforme sin excepciones |
| L32–L34 | Contraejemplos homométricos, incluso con marginales modulares fijas | Demostrado para secuencias artificiales |
| P12 | Cota de energía y momentos interpolados no excluye un coeficiente excepcional de orden X | Obstrucción a ese argumento, no independencia de RH+MC |

Prioridad: O7 o una estimación de fase sobre los N excepcionales de P11. No se ha conseguido ninguna mejora positiva uniforme para todos los pares. Se requiere todavía una prueba efectiva y una verificación finita si se obtiene un resultado eventual.

## Ronda 09: arcos cuadráticos y excepción aislada

| ID | Resultado | Estado |
|---|---|---|
| L35–L38 | Intervalos cortos en L2 bajo GRH, arcos cortos y ortogonalidad en numeradores; energía menor O(X^5/2 log^7 X) | Deducción bajo GRH |
| P13 | C_2^c(N)+2D_N N >= N/2000 salvo O(X^1/2 log^7 X) pares en [X,2X] | Bajo GRH; mejora de P11, no récord clásico |
| L39–L40/P14 | Modelo cribado con una excepción y asintótica en todos los restantes pares del intervalo | Demostrado para pesos artificiales; no independencia lógica |

O7 sigue abierto. El próximo objetivo debe excluir excepciones aisladas mediante información de fase específica de primos o ceros, no extrapolar (20.8). No se cuenta con una constante efectiva ni verificación del rango finito.


## Actualización v0.10 — interacción aritmética residual

| ID | Resultado | Estado |
|---|---|---|
| L41 | $R_\star=P_Y+T_Y$ por inversión de Möbius | Exacto |
| L42 | Sumas de $\mu(d)/\varphi(d)$ con límite 0 y derivada de signo negativo $-\mathfrak S(N)$; uniformidad en N | Bajo RH |
| L43/P15 | $P_Y=D_N N\mathfrak S(N)+O(N^{5/6+\epsilon})$ para Y=floor(N^(1/3)) | Bajo GRH; sólo bloque pequeño |
| L44 | Corte casi sqrt N y error $O_A(N/\log^A N)$ | Bajo RH y BV incondicional |
| L45 | $T_Y-Z_Y=O(N^{1+\epsilon}/\sqrt Y)$ | Bajo RH; sólo fondo de la cola |
| P16/O8 | $Z_Y\ge-D_NN\mathfrak S(N)+N^{5/6+\eta}$, 0<eta<1/6 | ABIERTA; suficiente bajo GRH |

No se obtiene una mejora de la cota inferior global para O7. Se aísla la posible cancelación en una correlación firmada entre Möbius y primos. Investigar (23.3) en bloques diádicos y tratar de probar O8 para los N excepcionales de P13, sin asumir independencia de las fases ni de los factores aritméticos. El corte de BV no da una estimación para la cola. Se mantienen las rutas espectrales anteriores y la necesidad de constantes efectivas y verificación finita.


## Actualización v0.11 — tipo II y presupuesto parcial de cancelación

| ID | Resultado | Estado |
|---|---|---|
| L46 | Identidad de Vaughan con dos umbrales y peso beta no negativo | Exacta |
| L47 | Corrección para phi(ab) y estimación del segundo tipo I | RH para el fondo; BV o GRH para progresiones |
| L48 | Centrado de la suma en clases coprimas con N | RH para el error |
| P17 | Serie singular completa más residuo de tipo II | RH+BV o GRH según el corte |
| L49 | Diagonal de dispersión con ahorro de potencia | Incondicional para los parámetros indicados |
| L50 | Cociente exacto de factores locales cruzados | Exacto; no es asintótica de dos primos |
| O9 | Cota superior firmada de los términos cruzados en cada bloque | ABIERTA |
| L51/P18 | Cota inferior de una rama de T_Y por p grande y cofactor pequeño | Incondicional; transferencia a G bajo GRH |

Prioridad: mejorar la cota de la región balanceada (24.7) o del resto de (25.9) con una propiedad aritmética que conserve el signo. La diagonal no puede reemplazar los términos cruzados. El ahorro de la rama pequeña no puede sumarse al de la reorganización de Vaughan, pues corresponden al mismo residuo. No se ha demostrado O7, O8 u O9, no se ha mejorado el conjunto excepcional P13, y no se cuenta con un umbral efectivo. La cota inferior de la rama pequeña sí es nueva en el desarrollo del proyecto; no se reivindica novedad en la literatura.


## Actualización v0.12 — fondo de Ramanujan y dispersión orientada

| ID | Resultado | Estado |
|---|---|---|
| L52–L53 | Serie local, truncación uniforme R^(-θ) N^ε (θ<1), Gram exacto | Incondicional; fuera de diagonal para cola |
| L54/P19 | Retirada del fondo firmado de ambos modelos con error O(N^(19/20+ε)) | Bajo GRH |
| L55–L56 | Correlaciones mixtas: centrado (27.7) con error O(N^ε(R sqrt N + R² + L/sqrt R)) | Bajo GRH; no acota la desviación real |
| P20 | Orientar el promedio por la variable larga y ahorrar potencia en el error de centrado si L≥N^(1/2+δ) | Bajo GRH |
| O10 | Cota superior firmada de desviaciones reales de parejas primas | ABIERTA |

La prioridad es O10 en los bloques largos y una estimación cuadrática de los errores mixtos en la región balanceada. No confundir la resta del modelo con una cota inferior del residuo. Los objetivos O7–O9 y el umbral efectivo siguen pendientes; no cambia P13.


## Actualización v0.13 — Gram firmado y núcleos de Dirichlet

| ID | Resultado | Estado |
|---|---|---|
| L57–L58/P21 | Principal local cruzado firmado O(LS^(3/2) N^ε) | Bajo GRH, uniforme incluso en balance |
| P22/O11 | Cota superior firmada de las desviaciones reales | ABIERTA |
| L59–L61 | Ventana de progresión exacta; reconstrucción finita y error de energía (29.5) | Identidad exacta; truncación y error agregado bajo GRH |
| P23/O12 | Cota superior de la energía de Z(t) | ABIERTA |
| (29.7) | Criterio unilateral para la suma espectral firmada | Reducción bajo GRH; cota suficiente aún ABIERTA |

La prioridad es analizar el núcleo cruzado (29.6) para módulos distintos o trabajar directamente con el signo de (29.7). No se puede inferir la cota de energía a partir de una representación precisa del residuo. No se ha resuelto O7–O12, ni mejorado la cota inferior global, ni obtenido un umbral efectivo.


## Actualizacion v0.14 — conductores y alturas

| ID | Resultado | Estado |
|---|---|---|
| L62 | Energia muestreada O(N log^2 N) por funcion L y ventana de progresion | Bajo GRH |
| L63/P24 | Retirada de conductores q<=Q con error O(Q N^(1+epsilon)/sqrt(S)) | Bajo GRH |
| L64/P25 | Ventana Gevrey con truncacion O_A((N/u)log^2 N) | Bajo GRH |
| L65/L66 | Estacionariedad exacta, cota de un nucleo de baja altura sin mascara y alias discretos | Identidades y cota individual; no cota global |
| P26/O13 | Cota unilateral de Z_N de conductores grandes | ABIERTA |

Prioridad: analizar la suma discreta firmada sobre q>Q y alturas del corte (31.4), con la estacionariedad (31.6). No se puede usar solamente la fase continua ni descartar todos los signos opuestos. La eliminacion de conductores pequenos reduce el residuo pero no proporciona margen de positividad uniforme. No se cambia P13.


## Actualización v0.15 — 30 ciclos de desarrollo y revisión

| ID | Resultado | Estado |
|---|---|---|
| L67–L68/P27 | Fondo local firmado y error Gram O(LSN^ε) | Bajo GRH; no acota el Gram real |
| L69–L70/P28 | Retirada de máscara exterior; corte común T y corte Q_H por banda | Identidad aritmética; energía y errores bajo GRH |
| P29 | G >= D_N N S(N) − Z^rest − O(N^(9/10+ε)) | Bajo GRH; cota suficiente de Z^rest ABIERTA |
| L71–L73/P30 | Eliminación de misma órbita primitiva y módulos cercanos de la energía | Bajo GRH |
| P31/O14 | Cota superior de C(D) en escala LS² N^(-2σ), 0<σ<1/20 | ABIERTA |
| L74–L76 | Derivadas exactas y cota discreta individual; conteo absoluto insuficiente | Demostraciones auxiliares, no control colectivo |
| L77 | Norma L2 de coeficientes de Vaughan ≥ c N log N al cuadrado | Incondicional; explica limitación de Cauchy global |
| L78 | Contraste GMC / Clay | Revisión de alcance; no certifica GRH |

Prioridad: trabajar directamente sobre el signo de (33.4), o controlar O14 para los módulos alejados y órbitas primitivas distintas. No volver a tomar valores absolutos de cada pareja de ceros esperando un ahorro suficiente: L76 cuantifica el coste de esa operación. No se necesita mejorar el conjunto excepcional antes de abordar la cota puntual. La solución de la desigualdad, su umbral efectivo y la revisión independiente siguen abiertas. Las afirmaciones históricas se mantienen identificadas como tales, no se supone que toda su literatura o cada prueba haya sido revalidada en esta ronda.


## Actualización v0.16 — ruta lineal y 100 ciclos de revisión

| ID | Resultado | Estado |
|---|---|---|
| L79–L81 | Factores Euler y ceros triviales: identidad y error agregado O(N^ε) | Incondicional para las correcciones indicadas |
| L82/P32 | Reconstrucción firmada, sin pérdida N/√V | Bajo GRH |
| L83/O15 | Umbrales asimétricos y error N^(5/6+ε), o N^(17/20+ε) con dos potencias | Reducción bajo GRH; desigualdad pendiente |
| L84–L85 | Bloques pequeños de μ y variante de BV | Cotas parciales bajo GRH o RH+BV según opción |
| L86–L88/P33 | Agrupamiento por inductor y corte conjunto | Bajo GRH; no acota banda alta |
| O16 | Z_nuevo <= D_N N S(N) − N^(5/6+η), 0<η<1/6 | ABIERTA |
| L89/P34 | Cota inferior sublineal del sector rugoso para U casi √N | Incondicional; resto mixto abierto |
| L90–L91 | Modelos de paridad y certificado para candidatos de Chen | Identidades; (39.4) bajo RH; no concluye Goldbach |

Prioridad: cota firmada de correlaciones entre caracteres grandes de la banda H≈L, bajo los nuevos parámetros, o cota del resto mixto en la variante RH+BV. O14 se mantiene como alternativa con los parámetros anteriores. No sumar las ganancias de rutas que reorganizan el mismo residuo. No confundir el menor error determinista con una mejora de la cota inferior total. El registro RONDA-16 contiene los ciclos 131–230, incluidos los intentos fallidos. Sin umbral efectivo, ni solución, ni auditoría integral independiente.

## Ruta paralela de v0.17
Consultar capítulos 41–43 para la envolvente de raíz cuadrada, el criterio O17 y la contribución angular bajo GRH. La cota inferior puntual del residuo sigue abierta. No combinar los errores de esta ruta y de O16.

## Actualización v0.18

El capítulo 44 da la forma cuadrática de la transformada real de K_o bajo RH, una cota liminf tK(t)>=1/2 (incluso incondicional), y residuos de Abel con modo cero positivo. El capítulo 45 retira del error puntual la contribución de los arcos 0 y 1/2 de radio log^-3 N, O(N/log N) bajo RH. El capítulo 46 muestra que las escalas suavizadas no detectan necesariamente excepciones aisladas. Sigue abierto el complemento firmado de (45.4) y la envolvente fuerte O17. No combinar estos ahorros con O16.


## Frontera de la ronda 19

Los capítulos [47](47-serie-singular-dirichlet.md), [48](48-certificados-racionales.md) y [49](49-arcos-racionales-promedio.md) conectan las frecuencias reescaladas con caracteres cuadrados y mejoran el control colectivo de los arcos racionales. Bajo GRH, con Q=floor(sqrt(N)/log²(2N)), h=1/N, se tiene G(N)=N S(N)+R_19(N)+O(N/log N). Objetivo O19: demostrar R_19(N)>=-(1-c)N S(N) uniformemente con c>0 fijo. Sigue abierto. La longitud de los arcos retirados es O(log^-4 N); no se ha demostrado una mejora del margen global. No extrapolar las expansiones radiales de módulo fijo a módulos crecientes ni sumar ahorros de otras rutas. Comparar con el preprint de Liu (2026) sobre factores de forma de caracteres impares.


## Ronda 20: comparacion de dos espectros

| Resultado | Estado |
|---|---|
| (50.1), (50.2), (50.3) | Identidades incondicionales y cota de cuadrados por divisores |
| (50.4) | Formula explicita uniforme de pesos compuestos, con correcciones Euler y triviales |
| (50.6), (50.7) | Correlacion mixta y segundo momento reescalado bajo GRH |
| (51.3), O20 | Identidad comparativa bajo GRH; cota inferior de Delta_W ABIERTA |
| (51.4), O21 | Variante con diagonal exacta y error N^(1/3) log^2 N; margen ABIERTO |
| (52.1), (52.2) | Proyeccion exacta sobre el subgrupo de cuadrados y -1 |
| (52.3), O22 | Criterio parcial para complemento no vacio; positividad ABIERTA |

Prioridad: obtener una comparacion direccional entre los factores de forma impares originales y los reescalados con pesos emparejados, para todos los N pares (O20). La cota mixta no controla el deficit de segundo orden. El error normalizado de (51.3) es mayor que el de (51.1), y la ventaja es una referencia espectral explicita. No acumular los ahorros de O19 y O20. Los ceros de chi^2 no son los ceros de chi divididos por dos, y la contribucion de polos en 47 no tiene los mismos coeficientes Mellin. No se ha establecido un umbral efectivo ni se ha realizado auditoria independiente.
