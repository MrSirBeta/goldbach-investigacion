# Registro de revisión A/B

## 1. Wick y cumulantes
A: intentar reducir ocho factores espectrales a covarianzas mediante Wick.
B: Wick exige gaussianidad conjunta, no se deduce de la correlación de pares. Contraejemplo: una variable Rademacher y una normal estándar tienen media cero y varianza uno, pero momentos cuartos 1 y 3. Incluso una ley determinantal de puntos no implica gaussianidad de sus estadísticas lineales.
A: se retira la factorización exacta. Para una variable real centrada Y, E[Y^4]=3 Var(Y)^2+kappa_4(Y). Si Y es el error centrado bajo muestreo uniforme de pares en [X/2,X], varianza O(X^(1+e)), cuarto cumulante O(X^(2+2e)) y media O(X^((1+e)/2)) darían suma de cuartas potencias O(X^(3+2e)).
B: válido para e<1/2, pero las cotas son nuevas hipótesis sobre errores aritméticos, no consecuencias de Wick. El promedio debe ser sobre N, no sobre alturas de ceros.

## 2. Proyección modular
A: usar caracteres para obtener una matriz de errores de arcos menores y controlar su norma.
B: para un módulo fijo, el cambio de base de caracteres a residuos es unitario (con normalización 1/sqrt(phi(q))). La matriz transformada es phi(q) veces la matriz de errores por clases de residuos. Cambiar de base no produce cancelación por sí mismo. La gran criba controla energía, no signos de coeficientes individuales.
A: basta controlar la contracción correspondiente a las parejas admisibles; no se exige toda la norma. Para q fijo, las representaciones excluidas por primos divisores de q aportan O(omega(q) log^2 N). Para q creciente debe mantenerse esa cota explícita.
B: aceptado. No se obtiene una nueva estimación sublineal.

## 3. Momentos y pérdida de fase
A: f_X=1_minor S_X^2; E_X(N)=Fourier(f_X)(N). Parseval da sum |E_X|^4=||f_X*f_X||_2^2. Intentar usar Young.
B: Young da ||f*f||_2 <= ||f||_1 ||f||_2. Con ||f||_1<=O(X log X) y ||f||_2^2<=M_X^2 O(X log X), se obtiene O(M_X^2 X^3 log^3 X), insuficiente. La fase es indispensable.
A: aceptado. No se atribuye una mejora a la desigualdad.

## 4. Barrera de resonancias
A: suponer que todas las resonancias de cuatro frecuencias no diagonales son despreciables.
B: para M frecuencias en [0,T], sus M^2 sumas están en [0,2T]. Dividir en L=ceil(2T/d)+1 intervalos de ancho d. Cauchy-Schwarz da al menos M^4/L cuádruplas ordenadas con diferencia de sumas <=d. Las diagonales aportan como máximo 2M^2 (contando índices). Con M~T log T y d fijo, las casi-resonancias no diagonales superan ampliamente las diagonales. La repulsión local no las elimina.
A: se descarta el argumento de ausencia de resonancias; se requieren cancelaciones ponderadas, no solo conteo.

## 5. Criterio de positividad mediante certificado dual
A: para cada N, elegir pesos reales w_N(m) con 0<=w<=1. Entonces G(N)>=sum w_N(m)a(m)a(N-m). Buscar un peso suave que conserve término principal positivo y reduzca el error espectral.
B: válido, pero suavizar m no suaviza N. Un promedio en N no certifica el N individual. Un peso elegido usando una pareja prima conocida sería circular.
A: conservar como posible línea, sin afirmar una cota.

## 6. Control de potencias primas
A: R(N)=sum Lambda(m)Lambda(N-m). Diferencia con G(N) no negativa y O(sqrt(N) log^2 N).
B: aceptado: número de potencias de exponente >=2 es O(sqrt(N)), pues los exponentes >=3 aportan O(N^(1/3) log N); cada producto <=log^2 N. No es la barrera.

## 7. Cierre de auditoría
A: formular criterio unilateral de README.
B: implicación correcta, pero no prueba la hipótesis. No se ha verificado originalidad ni revisado literatura exhaustivamente. RH y GRH se mantienen como supuestos, no como teoremas confirmados. Montgomery ordinario tampoco da tasas uniformes para núcleos dependientes de N y caracteres.
A: aceptar bloqueo. Próximo objetivo independiente: estimación cuantitativa de cumulantes de errores aditivos con pesos modulares y fase preservada, o certificado dual no circular. No seguir aumentando el orden de correlación sin una desigualdad que produzca una ganancia verificable.
