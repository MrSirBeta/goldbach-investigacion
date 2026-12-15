# Inventario de cobertura de los 53 capítulos

Base inspeccionada: versión local 0.20. Se conservan los capítulos originales sin editar. La tabla NO afirma que cada lema de un capítulo haya sido formalizado. Los scripts de prueba Lean son candidatos hasta que el kernel los acepte.

| Capítulo original | Módulos Lean o archivo | Cobertura / deuda |
|---|---|---|
| [Historia reconstruida del programa](../matematica/00-historia.md) | Historial | Conservado literalmente; no es un teorema. |
| [1. Fundamentos y normalización](../matematica/01-fundamentos.md) | Basic, Reflection, Weights, LocalFactors | Identidades y criterios finitos; cota asintótica de potencias e infinito producto pendientes. |
| [2. Fórmulas explícitas y operadores espectrales](../matematica/02-ceros.md) | Spectra, AnalyticStatements | Definiciones de catálogos, acción diagonal, núcleo, Cesàro; fórmula explícita, dominios y autoadjunción infinitos no demostrados. |
| [3. Correlaciones de Dirichlet y momentos](../matematica/03-dirichlet.md) | Characters, AnalyticStatements, Criteria | Núcleo de paridad y correlaciones; Parseval integral, gran criba y Wick no portados por completo. |
| [4. Certificados de positividad y precisión](../matematica/04-certificados.md) | Criteria, Reflection, Basic | Criterios de margen y paso finito; certificado de aproximación y momento superior aún sin prueba Lean completa. |
| [5. Ronda 03: dirección de paridad y covarianza reflejada](../matematica/05-direccion.md) | Characters, RouteStatements | Núcleo de caracteres, covarianza y O1; transporte completo OddParseval y estimaciones bajo GRH pendientes. |
| [6. Ronda 03: obstrucción de perturbación antisimétrica](../matematica/06-obstruccion.md) | Reflection | Álgebra de proyecciones; lema completo de perturbación antisimétrica pendiente. |
| [7. Frontera de investigación y dependencias](../matematica/07-frontera.md) | Criteria, RouteStatements, ComparisonObligations | Mapa de obligaciones y rutas; historial íntegro. |
| [8. Ronda 04: cota unilateral, Montgomery y cocientes de Dirichlet](../matematica/08-cota-unilateral.md) | AnalyticStatements, RouteStatements | Montgomery fuerte y O1 enunciados; deducciones de cocientes y estimación media pendientes. |
| [9. Reconstrucción espectral finita y uniforme mediante una ventana multiplicativa](../matematica/09-espectro-finito.md) | Spectra, AnalyticStatements | Sumas finitas de ceros; construcción específica de ventana y error uniforme pendientes. |
| [10. Un criterio direccional con margen positivo, sin centrar los ceros](../matematica/10-criterio-espectral.md) | RouteStatements, Criteria | O5, peso central y margen suficiente; reducción analítica pendiente. |
| [11. El núcleo finito de Goldbach: Poisson y frecuencias modulares](../matematica/11-alias-modular.md) | RouteStatements | Núcleo Poisson, modos y residuo finito; identidad y cota de cola pendientes. |
| [12. Cotas inferiores por bloques: frecuencias bajas, bandas diagonales y zonas no estacionarias](../matematica/12-bloques-inferiores.md) | RouteStatements, Criteria | Marco de residuo y error; cotas por bloques no portadas. |
| [13. Cota alternativa sin alias modular: solapamiento de soportes](../matematica/13-forma-continua-puntual.md) | RouteStatements | Constantes y formulación de residuo; lema de solapamiento continuo pendiente. |
| [14. Reducción final de esta ronda: una suma de cosenos de ceros positivos](../matematica/14-suma-de-cosenos.md) | RouteStatements | Fase, suma de cosenos y O6; fase estacionaria y error pendientes. |
| [15. Concentración de las interacciones en una banda crítica](../matematica/15-banda-critica.md) | AnalyticStatements, RouteStatements | Modelo de bandas y Montgomery; cotas de energía no portadas. |
| [16. Contribución modular explícita y cota del residuo reflejado](../matematica/16-coherencia-modular.md) | RouteStatements | Constante D y criterio de covarianza; integral exacta y promedio pendientes. |
| [17. Cota modular con peso exacto y error de raíz cuadrada](../matematica/17-peso-exacto.md) | RouteStatements, Criteria | O7 y transferencia genérica; variación del peso y cota explícita pendientes. |
| [18. Margen lineal para casi todos los pares, con exponente de ahorro](../matematica/18-margen-casi-todos.md) | AnalyticStatements | Especificaciones de momentos y arcos; cota excepcional específica no portada. |
| [19. Obstrucción exacta de fase y frontera de las excepciones aisladas](../matematica/19-obstruccion-de-fase.md) | Reflection, Characters | Distinción signo/energía; contraejemplos de fase no formalizados completos. |
| [20. Arcos mayores cuadráticos: reducción del conjunto excepcional](../matematica/20-arcos-cuadraticos.md) | AnalyticStatements | Arcos racionales; estimación cuadrática específica y conjunto excepcional pendientes. |
| [21. Una excepción aislada compatible con la asintótica de todos los demás pares](../matematica/21-excepcion-aislada.md) | Historial | Modelo artificial conservado, no portado todavía. |
| [22. Evaluación uniforme de divisores pequeños: recuperar toda la serie singular](../matematica/22-divisores-pequenos.md) | Vaughan, LocalFactors, RouteStatements | Divisores, funciones aritméticas y término principal; evaluación GRH pendiente. |
| [23. La cola de Möbius y la correlación con primos](../matematica/23-cola-mobius-primos.md) | Vaughan, RouteStatements | Cola y O8; cotas de BV/Mertens pendientes. |
| [24. Identidad de Vaughan: concentración de la correlación en tipo II](../matematica/24-tipo-ii-vaughan.md) | Vaughan | Identidad de Vaughan con dos umbrales en el anillo aritmético; evaluaciones de tipo I y II pendientes. |
| [25. Cotas parciales: diagonal de tipo II y semiprimos desequilibrados](../matematica/25-cotas-dispersion.md) | Vaughan, RouteStatements | Gram fuera de diagonal; cota de criba y factor cruzado completo pendientes. |
| [26. Descomposición de las correlaciones locales en modos de Ramanujan](../matematica/26-ramanujan-local.md) | LocalFactors | Ramanujan y proposición de cola; prueba de expansión y convergencia pendientes. |
| [27. Retirada del fondo de Ramanujan y dispersión en la variable larga](../matematica/27-dispersion-centrada.md) | LocalFactors, RouteStatements | Residuo centrado como parámetro, O10Block; estimaciones firmadas de Mertens pendientes. |
| [28. Dispersión con el Gram local firmado: también en el rango balanceado](../matematica/28-gram-firmado.md) | Characters, RouteStatements | Núcleo y Gram; cotas balanceadas pendientes. |
| [29. Ventanas adaptadas al módulo y correlación espectral de los bloques balanceados](../matematica/29-ventanas-dirichlet.md) | Spectra, Vaughan | Catálogos y bloque bilineal; ventanas de AP, reconstrucción y errores pendientes. |
| [30. Energia de ventanas muestreadas y eliminacion de conductores pequenos](../matematica/30-conductores-pequenos.md) | Spectra | Separación conceptual de catálogos; corte por conductores no portado. |
| [31. Altura polilogaritmica y resonancias discretas en Dirichlet](../matematica/31-truncacion-y-alias-dirichlet.md) | RouteStatements, Spectra | Fases y corte finito; Gevrey y alias discreto completos pendientes. |
| [32. Mejora del Gram local mediante Mertens torcido](../matematica/32-gram-mertens-torcido.md) | LocalFactors, Characters | Ramanujan y núcleo; Mertens torcido y Gram mejorado pendientes. |
| [33. Corte conjunto de alturas y conductores, sin máscara exterior](../matematica/33-altura-conductor.md) | RouteStatements | Residuo y metas; corte conjunto altura-conductor no portado. |
| [34. Diagonales de módulos e inductores; separación de módulos próximos](../matematica/34-diagonales-espectrales.md) | RouteStatements | O14Block, Gram y diagonal; estimaciones cruzadas pendientes. |
| [35. Control oscilatorio discreto y límites de las estimaciones absolutas](../matematica/35-fases-y-barrera-global.md) | RouteStatements | Fase y objetivo colectivo; Van der Corput y auditoría cuantitativa pendientes. |
| [36. Ortogonalidad antes de estimar los errores de la fórmula explícita](../matematica/36-errores-euler-paridad.md) | Characters | Ortogonalidad de paridad; errores de Euler y ceros triviales no portados. |
| [37. Umbrales asimétricos y mejora del error determinista](../matematica/37-umbrales-asimetricos.md) | Vaughan, AnalyticStatements | Identidad y optimización exacta del exponente; cotas analíticas pendientes. |
| [38. Cancelación de Möbius entre módulos con un mismo inductor](../matematica/38-mertens-en-inductores.md) | RouteStatements, Criteria | O16 y presupuesto firmado; agrupamiento de inductores no portado. |
| [39. Cota inferior para el sector rugoso y prueba de la barrera de paridad](../matematica/39-paridad-y-sector-rugoso.md) | Vaughan | Identidad de convolución; sector rugoso y certificado Chen pendientes. |
| [40. Auditoría de cierre: qué mejora y qué permanece abierto](../matematica/40-auditoria-y-proximos-objetivos.md) | Historial, Criteria | Auditoría íntegra preservada; rutas no mezcladas. |
| [41. Una envolvente de Goldbach analoga a RH](../matematica/41-analog-RH-Goldbach.md) | AnalyticStatements, Criteria | Envolvente, residuo impar, LZ y formulación sumatoria; teoremas analíticos como obligaciones. |
| [42. Los ceros dentro de la serie singular](../matematica/42-serie-singular-espectral.md) | LocalFactors, AnalyticStatements, Spectra | Serie singular y transformadas; producto de Euler analítico pendiente. |
| [43. Descomposicion angular del error de Goldbach](../matematica/43-arcos-del-error-normalizado.md) | AnalyticStatements, RouteStatements | Función generadora, arcos y residuo; cota angular pendiente. |
| [44. Tres escalas espectrales: transformadas de Laplace y Mellin](../matematica/44-tres-espectros-Laplace.md) | Spectra, AnalyticStatements | Cuadrado radial y su cota algebraica; expansión, residuos de Abel y Mellin pendientes. |
| [45. Control de arcos ampliados del residuo puntual](../matematica/45-arcos-centrados-ampliados.md) | AnalyticStatements, Criteria | Arcos y transferencia genérica; estimación específica pendiente. |
| [46. Limite de la positividad suavizada y objetivo restante](../matematica/46-obstruccion-y-objetivo-espectral.md) | Criteria | Diferencia entre promedio y coeficiente preservada; modelo de perturbación pendiente. |
| [47. Serie singular torcida: el espectro de los caracteres al cuadrado](../matematica/47-serie-singular-dirichlet.md) | Spectra, AnalyticStatements | L(s,chi^2) reescalada, cociente y expansión enunciada; polos y residuos no certificados. |
| [48. Certificados locales de signo y sus limitaciones](../matematica/48-certificados-racionales.md) | Characters, Spectra | Paridad y cuadrados; clasificación de positividad por clase pendiente. |
| [49. Control colectivo de arcos racionales: denominadores casi de raiz cuadrada](../matematica/49-arcos-racionales-promedio.md) | AnalyticStatements, RouteStatements | Cota de arcos racionales y O19 especificados; prueba integral pendiente. |
| [50. Correlacion mixta de los espectros de un caracter y su cuadrado](../matematica/50-correlaciones-mixtas.md) | Characters, Spectra, ComparisonObligations | Núcleo, momentos mixtos y reescalados; (50.1), (50.4), (50.6), (50.7) como obligaciones analíticas o de transporte. |
| [51. Una comparacion espectral de dos escalas para Goldbach puntual](../matematica/51-comparacion-espectral.md) | Spectra, ComparisonObligations, Criteria | Comparación de dos momentos, transferencia condicional y O20/O21. Cambio de variable integral y cotas requieren pruebas. |
| [52. Proyecciones exactas sobre las fibras de chi -> chi^2](../matematica/52-fibras-cuadraticas.md) | Fibres, RouteStatements | Promedio idempotente, eliminación de funciones dependientes del cuadrado y criterio parcial; dualidad completa y (52.3) pendientes. |

## Identificadores históricos

Los identificadores L, P y O se preservan en las fuentes originales. La migración se considera completa solo cuando cada enunciado seleccionado tenga una prueba aceptada o una especificación pendiente explícita. No se cuenta la tabla como una prueba de los lemas.
