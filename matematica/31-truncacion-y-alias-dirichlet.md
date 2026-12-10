# 31. Altura polilogaritmica y resonancias discretas en Dirichlet

Ronda 14. Se usa L59--L61 y L62--P24. Los resultados de truncacion son condicionales a GRH; las identidades de fase son algebraicas. La palabra "resonancia" se refiere a una propiedad del nucleo de sumacion, no a una afirmacion de que los ceros reales la satisfagan.

## L64. Una ventana fija con decaimiento exponencial en la raiz de la altura

Se elige un test especifico para L59. Defina b(z)=exp(1-1/(1-16z^2)) si |z|<1/4 y cero fuera, y

$$g(z)=b(z)(1+Bz^2),\qquad B=\frac{1-\int b}{\int z^2b}.$$

Como 0<=b<=1, b(0)=1 y su soporte tiene longitud 1/2, B>0; g>=0, g(0)=1, integral g=1. Su soporte [-1/4,1/4] es compacto dentro de (-1/2,1/2). La regularidad C^infty se justifica en la prueba de (31.1).

Sea m=N-ut en el soporte del peso, h=u/m=o(1), y use el cambio de variable y=h^(-1) log(x/m). Exactamente,

$$K_{u,t}(1/2+i\gamma)=u m^{-1/2+i\gamma}\int A_h(y)e^{i\gamma h y}\,dy,$$

$$A_h(y)=g((e^{hy}-1)/h)e^{hy/2}.$$

El soporte de A_h queda en un compacto fijo de la recta, y existe una constante C_0 independiente de h (0<h<=1/4) tal que, para j>=0,

$$\|A_h^{(j)}\|_1\ll C_0^j(j!)^2.\tag{31.1}$$

**Prueba de (31.1).** Dentro del soporte ponga z=(e^{hy}-1)/h real y delta=1/4-|z|>0. En el disco complejo alrededor de y de radio c delta, la aplicacion z(y) tiene derivada uniformemente acotada y desplaza z a lo sumo Cc delta. Se escoge c fijo suficientemente pequeno. Entonces 1-16z(w)^2 permanece en un disco de radio a lo sumo la mitad de su valor real positivo en y; ese valor es comparable a delta. En particular Re(1/(1-16z(w)^2))>=c'/delta. Los factores polinomiales y exponenciales restantes estan uniformemente acotados en ese disco. La formula de Cauchy para derivadas da

$$|A_h^{(j)}(y)|\ll j!(c\delta)^{-j}e^{-c'/\delta}\ll C_1^j(j!)^2.$$

Para la ultima desigualdad, el maximo de delta^(-j)exp(-c'/delta) es <=(j/(ec'))^j, y (j/e)^j<=j!; j=0 se trata directamente. Para cada j las cotas con delta explicita tienden a cero al borde, lo que justifica la extension C^infty por cero. Integrar en el soporte de longitud O(1) prueba (31.1). Se trata de la regularidad Gevrey de orden dos del test, con constantes uniformes en h.

Por j integraciones por partes en y y (31.1), para omega=|gamma|h,

$$\left|\int A_h(y)e^{i\gamma hy}dy\right|\ll \min_{j\ge0} C_0^j(j!)^2\omega^{-j}\ll e^{-c_0\sqrt\omega}.$$

Para omega grande se toma j=floor(a sqrt(omega)) con a>0 suficientemente pequeno y se usa j!<=j^j; para omega acotado se usa j=0 y se aumenta la constante. Con m comparable a N, resulta bajo GRH

$$\boxed{|K_{u,t}(1/2+i\gamma)|\ll \frac{u}{\sqrt N}\exp(-c_1\sqrt{u|\gamma|/N}).}\tag{31.2}$$

## P25. Corte mejorado de todos los espectros

Por (30.1), agrupando |gamma| en bandas diadicas a partir de T=(N/u)R, R>=1, y usando q<=u<=N, (31.2) da para cada caracter primitivo

$$\sum_{|\gamma|>(N/u)R}|K_{u,t}(1/2+i\gamma)|\ll \sqrt N\,(1+R)^C\log(2N)\, e^{-c_2\sqrt R},\tag{31.3}$$

para ciertas constantes absolutas C,c_2>0 (dependientes del test fijo). En efecto, la banda 2^j T a 2^(j+1)T tiene a lo sumo O(2^j (N/u)R log(2q(2^j(N/u)R+2))) ceros y cada nucleo es O((u/sqrt N)exp(-c_1 sqrt(2^j R))). La serie en j se absorbe en el polinomio y en una constante exponencial c_2 menor. Esto tambien cubre q=1 y alturas centrales; los ceros centrales no pertenecen a la cola.

Elija R=C_A log^2(2N) con C_A suficientemente grande para cualquier A>0. Entonces la cola es O_A(N^(-A)) uniformemente, antes y despues del promedio normalizado en caracteres de (29.2). Por tanto,

$$\boxed{T_u=C_A(N/u)\log^2(2N)}\tag{31.4}$$

sustituye el corte (N/u)N^kappa de L60 para esta ventana fija. En balance estricto el nuevo corte es O_A(sqrt N log^2 N). Se mantienen los terminos de ceros triviales, imprimitivez y potencias de primos de L61: solo se mejora la cola de ceros no triviales. La cota (30.5) sigue siendo valida, pues no depende de la altura de corte y g es fijo. No se acota el numero total de ceros de toda la familia, ni se reduce la energia de los conductores grandes a partir de esta truncacion.

## L65. Fase exacta y puntos estacionarios con desplazamientos

Dentro de las ventanas, sean z,z' los desplazamientos reales en el soporte de g, A=N+uz, B=N+vz', x=A-ut>0, y=B-vt>0. La fase exacta del producto de integrandos de (29.6) es

$$\Phi(t)=\gamma\log(A-ut)-\eta\log(B-vt).$$

En el soporte x,y son comparables a N. Se obtiene

$$\Phi'(t)=\frac{\eta v A-\gamma uB+uv(\gamma-\eta)t}{xy}.$$

Para gamma!=eta, un punto estacionario continuo de modo cero solo puede ocurrir en

$$t_* = \frac{\gamma u B-\eta v A}{uv(\gamma-\eta)}.$$

Debe comprobarse que este en el soporte, no solamente que sea real. Si gamma,eta son no nulos de signos opuestos no hay punto de modo cero. En un punto de modo cero de signos iguales, P=gamma u/x=eta v/y y

$$\Phi''(t_*)=P^2(1/\eta-1/\gamma).$$

Si gamma=eta!=0, la derivada no se anula salvo cuando vA=uB, caso en el cual la fase es constante. Las ventanas pueden desplazar la condicion de degeneracion respecto de la fase central z=z'=0, por lo que no se descartan esas parejas por el solo hecho de que u!=v. Si ambos ceros tienen altura cero la fase es constante.

**Una cota puntual de nucleo sin mascara.** Para signos opuestos y H=|gamma|+|eta|<=cL, c suficientemente pequeno, la derivada tiene signo constante, es monotona y satisface |Phi'| comparable a H/L y <=pi sobre cualquier intervalo de solapamiento. La suma exponencial sobre t entero se acota por O(min(L,L/H)) para H>0, por el lema de primera derivada para sumas (o sumacion telescopica de e^(iPhi(t+1))-e^(iPhi(t)) y monotonia de los incrementos). El caso H=0 se acota trivialmente. La amplitud w_u(t)w_v(t)/sqrt(xy) tiene supremo y variacion O_W(1/N) por (17.1) y positividad de x,y. La sumacion parcial, seguida de integracion contra u v g(z)g(z'), da

$$\left|\sum_{t\in I_L}w_u(t)w_v(t)K_{u,t}(1/2+i\gamma)\overline{K_{v,t}(1/2+i\eta)}\right|\ll_{W,g}\frac{uv}{N}\frac{L}{1+H}.\tag{31.5}$$

Se omite la mascara (t,N)=1 exclusivamente en este enunciado. El lema se aplica a intervalos de positividad de x,y y del soporte central de los pesos; los pesos se extienden por cero y no se requiere diferenciabilidad de alto orden de w_N. Esta cota individual no produce, al sumar absolutamente sobre todos los ceros y modulos, un ahorro suficiente para O12. El caso de mascara original requiere otro argumento.

## L66. Por que no basta la fase continua: modos de muestreo

En una suma de Poisson sobre t entero, los modos relevantes tienen fase Phi(t)-2 pi m t, m entero. Si se introduce la coprimalidad mediante 1_{(t,N)=1}=sum_{j|N, j|t}mu(j), el paso es j y las frecuencias son 2 pi m/j. Por tanto la ecuacion de estacionariedad real es

$$\eta v A-\gamma uB+uv(\gamma-\eta)t=\frac{2\pi m}{j}(A-ut)(B-vt).\tag{31.6}$$

Esta es cuadratica para m!=0. Incluso cuando gamma>0 y eta<0, se puede elegir un t0 interior, gamma=pi x(t0)/u, eta=-pi y(t0)/v. Entonces Phi'(t0)=-2pi, de modo que el modo m=-1,j=1 es estacionario. Las alturas son de orden L, justamente dentro de la banda que (31.4) conserva. Esto es un ejemplo con frecuencias sinteticas, no una pareja de ceros reales. No se deduce que exista una resonancia exacta de ceros ni se usa el ejemplo como contraejemplo a GRH. Demuestra que el signo de la derivada continua no excluye por si solo las resonancias discretas. Para j grande pueden aparecer alias incluso a alturas menores. Una aplicacion de Poisson requeriria regularizar el corte en t o justificar el tratamiento de bordes; (31.6) identifica las frecuencias, no afirma tal expansion con error global.

## P26. Frontera refinada

Combinando (30.7) y (31.4), la suma firmada pendiente solo contiene conductores q>Q (segun el bloque), q|u, y ceros |gamma|<=C_A(N/u)log^2(2N). Se conserva la condicion suficiente

$$\mathcal Z_N^{>Q}\le(1-c)D_NN\mathfrak S(N),\qquad 0<c<1,\tag{O13}$$

uniformemente para N par grande. O13 sigue abierta; no ha sido deducida de GRH ni de Montgomery. En la ruta cuadratica deben tenerse en cuenta los modos de (31.6) o trabajar directamente con la suma discreta sin Poisson. La cota del nucleo individual y el conteo local de ceros no controlan sus fases conjuntas. No se ha mejorado la cota inferior global ni el conjunto excepcional, y el umbral finito sigue pendiente. Los nuevos resultados reducen el espectro y el rango de conductores que necesitan una estimacion conjunta. No se reivindica novedad en la literatura.
