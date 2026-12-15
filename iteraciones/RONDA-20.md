# Ronda 20 - desarrollo y revision

11 diciembre 2026. Seis ciclos de trabajo de investigador y verificador simulados en la misma sesion, no agentes independientes. La fuente de partida es el ZIP completo de v0.19, leidos los capitulos 05 y 47-49. Se mantiene la pregunta de positividad puntual, sin pretender estimar el complemento angular por el mero hecho de cambiar de formulacion.

| Ciclo | Desarrollo | Revision y resultado |
|---|---|---|
| 1 | Retomar caracteres impares y conectar cuadrados con los posibles polos reescalados. | La identidad impar ya es conocida, tambien en el preprint de T. Z. Liu. No atribuirla al proyecto. La aparicion de los ceros de chi^2/2 procede de W(m^2/N), no de igualar ordenadas entre funciones L. |
| 2 | Escribir el producto bilineal impar entre la suma de Mangoldt y los cuadrados. | La reflexion tiene signo menos, y la diagonal es D_b si W=V. El soporte de cuadrados y Jacobi controlan las contribuciones cruzadas. Obtener (50.1)-(50.3). |
| 3 | Aplicar formula explicita a ambas sumas. | Mantener delta de chi^2, que puede ser principal aun si chi es impar; distinguir el cero trivial de los factores Euler omitidos. Comprobar el contorno -1/2 y el factor 1/k del peso. Los caracteres cuadraticos son escasos; tratar su producto separadamente, no imponer una cota individual pequena falsa. Se deducen (50.6)-(50.7). |
| 4 | Buscar una referencia espectral con la misma escala log N que la energia original. | Elegir U(t)=2t^(1/4)W(t); por cambio de variable coinciden ambos coeficientes, incluido el constante. Verificar que el error final N^(-1/4) es mayor que el de (51.1). Aceptar (51.3) como reformulacion, no como avance en la desigualdad global. |
| 5 | Retirar cuadrados explicitamente y proyectar sobre fibras del mapa de cuadrado. | La eliminacion de potencias pares deja potencias impares >=3, de coste N^(1/3) log^2. Mantener diagonal exacta. La proyeccion es sobre H=G^2<-1>, no sobre G^2 necesariamente; H es estable por reflexion. Si H=G la variante es vacia. Se obtienen (51.4) y (52.1)-(52.3). |
| 6 | Ejecutar pruebas reproducibles y revisar alcance. | 11.434 comprobaciones numericas pasaron. Se usaron tablas completas de caracteres para 255 modulos y 143 muestras mayores. No se evaluaron ceros; no confundir los proxies aritmeticos con evaluaciones espectrales independientes. Se preservan los archivos previos y se separan los objetivos O19, O20, O21 y O22. |

## Frontera

El nuevo objetivo principal O20 es una comparacion unilateral de energias de orden log N con precision suficiente para mantener una diferencia positiva. Los resultados de esta ronda no demuestran dicha comparacion, ni la cota inferior universal de Goldbach. El error del sector mixto es sublineal y el sector de cuadrados tiene un segundo momento explicito; queda el deficit de energia de los ceros originales, a escala constante tras normalizar por N. Las dos rutas anteriores se conservan, no se acumulan los ahorros. Faltan una cota uniforme, un umbral efectivo y auditoria matematica externa. No se ha publicado nada en GitHub.
