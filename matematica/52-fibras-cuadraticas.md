# 52. Proyecciones exactas sobre las fibras de chi -> chi^2

Ronda 20. Deduccion algebraica adicional; no se reivindica originalidad. Todas las identidades de proyeccion son incondicionales. GRH solo se usa en las ultimas estimaciones espectrales y de densidad.

Sea G=(Z/NZ)^x con N>2 par, H=G^2 < -1 > el subgrupo generado por los cuadrados y -1, K={kappa: kappa^2=1, kappa(-1)=1}. K es precisamente el dual de G/H, porque un caracter que se anula en el cociente de cuadrados tiene orden divisor de dos y la condicion par lo hace trivial en -1. Sea d=|K|=[G:H].

## 52.1. Identidad de proyeccion

Dos caracteres impares tienen el mismo cuadrado si y solo si difieren por un elemento de K. Todas las fibras no vacias de la aplicacion chi -> chi^2 sobre caracteres impares tienen d elementos. Sea Pi la proyeccion ortogonal en el espacio de vectores sobre caracteres impares con la norma de 50, que reemplaza cada componente por la media sobre su fibra. Para una sucesion real f en las unidades de [1,N-1], F_chi=sum_n f(n)chi(n), tenemos exactamente

$$\boxed{(\Pi F)_\chi=\frac1d\sum_{\kappa\in K}F_{\chi\kappa}=\sum_{n\bmod N\in H} f(n)\chi(n).}\tag{52.1}$$

La prueba es la ortogonalidad de K sobre G/H. Asi I-Pi captura las unidades fuera de H. Como H es estable por n -> -n, no hay productos cruzados en la reflexion entre H y su complemento:

$$G_f=G_{f1_H}+G_{f1_{G\setminus H}}.$$

Cualquier vector dependiente solo de chi^2 (incluyendo B^V, Y^V, el termino principal, correcciones triviales y de Euler del sector de cuadrados) es fijo por Pi. Por tanto

$$\boxed{(I-\Pi)B^V=(I-\Pi)Y^V=0.}\tag{52.2}$$

La primera igualdad tiene sentido incondicionalmente, la segunda tambien para las sumas de ceros definidas bajo GRH. No hay necesidad de promediar la fase ni de estimar el producto mixto para conseguir esta eliminacion exacta. El costo es restringir las parejas primas a clases fuera de H. Si H=G, el complemento es vacio y este certificado no aporta nada. Si 8|N, H es propio: su imagen modulo 8 esta contenida en {1,7}, mientras que las unidades modulo 8 tambien contienen 3 y 5; la reduccion de unidades es sobreyectiva. En particular hay una familia infinita de N para la que el complemento es no vacio. Esto no demuestra que exista una pareja de primos en dicho complemento.

## 52.2. Criterio parcial en el complemento

Sea a=a_W, D_out=sum_{n mod N fuera H}a(n)^2. En el complemento no hay potencias pares de primos, por lo que la diferencia entre G_{a1_out} y el correspondiente conteo de primos G_{W,out} es O_W(N^{1/3}log^2(2N)). Para chi impar, escribir Zcorr=Z^W+E_{1,chi}^W(N)/sqrt(N). Por (50.4), A=-sqrt(N)Zcorr+O_W(N^{-1/2}log(2N)). La proyeccion es contractiva; por (50.1), la norma de A es O_W(sqrt(N log N)). De aqui

$$\boxed{G_{W,\mathrm{out}}(N)=D_{\mathrm{out}}-N\|(I-\Pi)Z^{\rm corr}\|_-^2+O_W(N^{1/3}\log^2(2N)).}\tag{52.3}$$

D_out se puede mantener exacta. Bajo GRH, si se desea su asintotica, la indicadora de H en unidades es d^{-1}sum_{kappa in K}kappa(n). Aplicar la estimacion uniforme de GRH para theta(x,kappa), seguida de sumacion parcial con log x W(x/N)^2, y promediar por d. Tras retirar las potencias de primos (o acotarlas directamente) se obtiene

$$D_{\mathrm{out}}=(1-d^{-1})N(I_0\log N+I_1)+O_W(\sqrt N\log^3(2N)).$$

No hay perdida de d en el error porque se toma un promedio; las constantes son uniformes para conductores <=N. Este desarrollo no debe sustituir D_out si se necesita conservar el error de N^{1/3} de (52.3). El objetivo parcial O22, para N con H propio, es una diferencia positiva entre D_out y la energia proyectada, con un margen que domine el error. El hecho de que el complemento tenga muchos primos por GRH no implica que tenga una pareja reflejada. Para H=G se necesita O20/O21 u otra ruta.

## 52.3. Auditoria de alcance

No se deduce que las fibras sean estadisticamente independientes ni que los espectros de chi y chi^2 tengan ordenadas relacionadas por division entre dos. Las fases reescaladas son consecuencia de Mellin. La proyeccion quita todos los terminos de cuadrados porque esa sucesion esta soportada en cuadrados; no elimina las interacciones entre ceros originales dentro del complemento. Es un certificado parcial, no una prueba de Goldbach ni una cota para R_19. La comparacion de energias de 51 sigue siendo la direccion prioritaria para todos los N pares.
