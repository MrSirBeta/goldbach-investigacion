# Ronda 03 — auditoría bibliográfica, reducción direccional y obstrucción

Fecha: 09-12-2026. Continúa las 12 iteraciones de `archivo/REVISION.md` y `archivo/RONDA-02.md`. Roles simulados A/B; no revisión externa.

## 13. Confrontación bibliográfica

A: desarrollar una correlación conjunta de Dirichlet para controlar errores de Goldbach.
B: Languasco–Perelli (1996) ya formularon GMC(theta) y obtuvieron O(X^epsilon) excepciones en intervalos cortos. Kandhil–Languasco–Moree (2026) conectan correlación de Dirichlet con distribución en progresiones. La idea general no es nueva. S de Li–Liu sigue abierta y R tiene refutación formal reportada. Las fuentes se han comprobado a nivel de resumen/estado, no prueba completa.
A: aceptado; integrar precedentes y reducir objetivos. Mantener RH y GRH como premisas explícitas aunque se hayan anunciado pruebas formales. No basar el proyecto en R.

## 14. Contraste de energías por paridad

A: escoger módulo N, caracteres de todas las paridades. Usar ortogonalidad para extraer m+n=N como congruencia n=-m; proponer (5.1).
B: la expansión conjugada es correcta, pero solo para m,n unidades y con soporte en 1,...,N-1. En pares centrales solo se puede excluir p=N/2 si es primo, caso ya resuelto. La energía par-impar es exactamente la reflexión. No es nueva ni se puede afirmar que la forma cuadrática sea exactamente la de Li–Liu sin cotejar sus definiciones.
A: corregido. L2 aceptado como identidad clásica; preferir la diferencia de energías a la norma de toda la matriz.

## 15. Sustitución de objetivos de norma por covarianza suave

A: tomar módulo fijo q y peso suave W simétrico. Descomponer Lambda restringida a unidades en densidad periódica b_q y fluctuación r_q. Probar término principal N I S_q(N) y reducir el resto a covarianza reflejada.
B: verificar la suma de Riemann por clases, el error de GRH para q fijo, sumación parcial y pérdida por potencias. Todos los pasos son válidos; el módulo fijo no se puede dejar crecer sin nuevas constantes. No confundir S_q con la serie singular completa. La desigualdad pendiente C>=-(2 C_tw I-c)N es una condición suficiente, no una consecuencia probada de GRH.
A: aceptado. L3 demostrado bajo GRH. O1 explícito (5.4). En vez de pedir una ley de ocho ceros en general, estudiar un núcleo concreto con fase, signo y peso controlados.

## 16. Construcción de falsación para estimaciones lineales

A: para cada pareja reflejada, trasladar toda su masa a un miembro elegido aleatoriamente; preservar el componente simétrico mientras se elimina la correlación aditiva.
B: la elección debe conservar el soporte y respetar la esperanza. Elegir con probabilidades proporcionales a los pesos. El centro debe ser cero o se debe contabilizar su pérdida. Para conjunto A, solo contribuyen parejas cruzadas; varianza exactamente a_m a_{N-m}; variable centrada acotada por L. Bernstein y unión permiten controlar simultáneamente familia polinómica de pruebas.
A: L4 demostrado, (6.1) y (6.2). Para pesos primos y centro compuesto, la modificación respeta las sumas lineales a escala GRH y la masa de cada pareja. No preserva los pesos log-primo exactos ni las correlaciones genuinas de ceros. No refuta RH/GRH/Montgomery; refuta una inferencia basada solo en esa información marginal robusta.
B: aceptado con esta limitación. La construcción aumenta la energía antisimétrica exactamente en G(N). El experimento comprobará las identidades y una realización de la cota de Bernstein; no es parte de la prueba universal.

## 17. Revisión de pasos anteriores y cierre

A: conservar las formulaciones útiles y corregir ambigüedades. Restaurar la fórmula de Cesàro normalizada, separar G/R, aclarar los casos no unitarios y el distinto alcance de arcos mayores/menores. Incorporar identidad exacta de suavizado triangular.
B: aceptado. La suma sobre pares de residuos admisibles coincide con la entrada principal de la matriz solo para la integral completa; no necesariamente en arcos menores. La cota por norma sigue válida para la contracción admisible. La reconstrucción truncada de ronda 02 requiere una referencia precisa y queda pendiente. No declarar solucionado ningún problema a partir de un criterio suficiente sin verificarlo.
A: publicar localmente v0.3 y conservar archivos previos. Próximo objetivo O1/O2; comenzar por q=2 y el núcleo suave de la ecuación (5.4), buscar una propiedad de fase independiente. Comparar también con la dirección particular del operador Li–Liu después de consultar su manuscrito íntegro.

**Estado de cierre:** 17 ciclos documentados en total. No se ha probado Goldbach. No se ha verificado la originalidad exhaustiva ni se han reproducido las pruebas externas. No se han ejecutado agentes autónomos. Esta versión no se ha subido al repositorio remoto.
