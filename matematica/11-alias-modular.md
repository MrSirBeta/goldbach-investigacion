# 11. El núcleo finito de Goldbach: Poisson y frecuencias modulares

Ronda 05. Continuación de (10.1). Objetivo: aislar las interacciones concretas que hay que estimar, sin perder las fases por una cota absoluta prematura.

## L9. Identidad de Poisson con máscara de residuos

Con q fijo, escriba $c_{q,N}(\ell)=\sum_{a\in\mathcal A_q(N)}e^{2\pi i\ell a/q}$. En q=2, $c_{2,N}(\ell)=(-1)^\ell$. Para cada par de frecuencias gamma, eta reales, defina

$$K_{q,N}(\gamma,\eta)=\sum_{m=1}^{N-1}W(m/N)M_q(m,N)\sqrt{m(N-m)}e^{i(\gamma\log m+\eta\log(N-m))}.$$

Como el peso está soportado dentro de (0,1), aplicamos Poisson a la función de x que extiende el sumando sin M por cero fuera de (0,N), en cada progresión a+qZ. Su transformada con convención $\widehat F(\xi)=\int F(x)e^{-2\pi i\xi x}dx$, tras x=Nt, es

$$\widehat F(\ell/q)=N^{2+i(\gamma+\eta)}\mathcal I_\ell(\gamma,\eta),$$
$$\mathcal I_\ell(\gamma,\eta)=\int_0^1 W(t)\sqrt{t(1-t)}\exp\{i[\gamma\log t+\eta\log(1-t)-2\pi\ell Nt/q]\}\,dt.$$

Por tanto

$$\boxed{K_{q,N}(\gamma,\eta)=\frac{N^{2+i(\gamma+\eta)}}q\sum_{\ell\in\mathbb Z}c_{q,N}(\ell)\mathcal I_\ell(\gamma,\eta).}\tag{11.1}$$

El peso específico de 8.1 es C^1 con segunda derivada débil integrable. Basta para convergencia absoluta de la serie de Poisson de cada pareja de frecuencias. En particular no se sustituye la suma discreta por una integral continua: los términos con ell distinto de cero contienen información modular y de muestreo. Con un peso C infinito se pueden obtener cotas de cola de orden arbitrario.

La fórmula (10.1) y la suma finita de L7 dan exactamente

$$Q_{q,N}=\sum_{|\gamma|,|\eta|\le T}h(\gamma)h(\eta)K_{q,N}(\gamma,\eta),\tag{11.2}$$

incluyendo multiplicidades y ambos signos. Todos los intercambios de las sumas sobre ceros son finitos. El resultado es real por conjugación de (gamma,eta,ell). Si q es compuesto, los coeficientes c pueden calcularse exactamente por el teorema chino del resto; no son necesariamente no negativos.

## L10. Solo O_q(log N) modos de Poisson son necesarios

Fijamos $L_N=\lceil4qT/N\rceil$ y $|\gamma|,|\eta|\le T$. En el soporte [1/3,2/3], la derivada de la fase de la integral es

$$\phi'(t)=\gamma/t-\eta/(1-t)-2\pi\ell N/q.$$

Si |ell|>L_N, la parte logarítmica tiene módulo <=6T, y el término lineal tiene módulo >8 pi T; por tanto $|\phi'|\gg_q N|\ell|$. Las derivadas segunda y tercera de phi están acotadas por constantes por T, luego por $O_q(N|\ell|)$; la primera no se anula. Integrar por partes dos veces con el operador $(i\phi')^{-1}d/dt$ (en su forma adjunta sobre la amplitud) da

$$|\mathcal I_\ell|\ll_{q,W}(N|\ell|)^{-2}.$$

En efecto, la amplitud y su primera derivada se anulan en los extremos del soporte; su segunda derivada débil es integrable. Las derivadas de $1/\phi'$ de orden 0,1,2 son $O_q((N|\ell|)^{-1})$ por las cotas anteriores, de modo que todos los términos después de dos integraciones tienen ese decaimiento cuadrático. Para W de clase C infinito el mismo argumento da cualquier potencia fija de $(N|\ell|)^{-1}$.

Por L6 y el conteo de ceros,

$$\sum_{|\gamma|\le T}h(\gamma)\ll \Delta T\log(2T)\ll \log^2 N,$$

y $|c_{q,N}(\ell)|\le q$. Así, truncar (11.1) en (11.2) a |ell|<=L_N cuesta como máximo

$$\ll_{q,W} N^2\log^4 N\sum_{|\ell|>L_N}(N|\ell|)^{-2}\ll_{q,W}\log^4 N=o(N).$$

Hemos obtenido una reducción explícita a O_q(log N) modos de Poisson y O(N log^2 N) ceros, cada uno con coeficiente conocido. La cota es para el peso fijo y módulo fijo; no se afirma para q creciente. Los modos restantes no tienen necesariamente signo positivo.

## P5. Formulación finita de la frontera

Definimos

$$U_N=\frac{N^2}2\operatorname{Re}\sum_{|\gamma|,|\eta|\le T}h(\gamma)h(\eta)N^{i(\gamma+\eta)}\sum_{|\ell|\le L_N}(-1)^\ell\mathcal I_\ell(\gamma,\eta),$$

con q=2 en la integral y L_N. Por L10, $Q_{2,N}=U_N+O_W(\log^4 N)$. P4 implica, bajo RH,

$$\boxed{G(N)\ge U_N+\frac{I}{10}N-O_W(\sqrt N\log^2 N+\log^4 N).}\tag{11.3}$$

Basta por ejemplo demostrar $U_N\ge-IN/20$ uniformemente para N par grande. Con el peso de 8.1, I/20=2/225. Esta es una condición suficiente **abierta**, no una estimación obtenida de las hipótesis iniciales. La constante del error no está hecha efectiva en este repositorio. El tamaño del conjunto de ceros y modos está acotado; no se ha demostrado que la suma pueda estimarse eficientemente.

## Auditoría de la fase estacionaria

La condición de fase estacionaria en un modo ell es

$$\gamma/t-\eta/(1-t)=2\pi\ell N/q.$$

No basta la relación gamma-eta de Montgomery. Aun si se consiguiera una cota para ell=0, no se seguiría la misma cota para ell distinto de cero. Ejemplo geométrico, no una afirmación de que existan ceros con estas alturas exactas: q=2, gamma=pi N/2, eta=-pi N/2, ell=2. En t=1/2, $\phi'=0$ y $\phi''=-\gamma/t^2-\eta/(1-t)^2=0$, pero $\phi'''=2\gamma/t^3-2\eta/(1-t)^3=16\pi N\ne0$. (Signo de la tercera derivada revisado en ronda 06; la evaluación del ejemplo no cambia.) Es un punto estacionario cúbico. Las cotas basadas solo en una segunda derivada no nula no cubren todas las regiones. No se ha estimado la contribución conjunta de estas regiones en el espectro verdadero.

## Lo que se conserva de Montgomery y de los cocientes

Languasco–Perelli, 1996 (https://research.unipd.it/handle/11577/122141), condicionan una cota de excepciones subpolinomial en ventanas cortas a correlaciones cruzadas de ceros de Dirichlet. No eliminan cada excepción por esa vía. Gou–Wang–Xu, arXiv:2611.18825, anuncian una asintótica de Goldbach bajo GRH y la conjetura adicional de cocientes de funciones L. No hemos demostrado esa conjetura. Nuestra reducción P5 es independiente de ella, pero el objetivo O5/11.3 no se ha deducido de Montgomery. No se reivindica originalidad de Poisson, la fórmula explícita o las cotas no estacionarias; el aporte aquí es ensamblarlas y delimitar una suma finita concreta para el proyecto.
