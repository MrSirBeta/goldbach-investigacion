# 30. Energia de ventanas muestreadas y eliminacion de conductores pequenos

Ronda 14. Este capitulo continua directamente (29.4)--(29.7), conserva el peso exacto w_N y la orientacion de Vaughan de L57. Se supone GRH para todos los caracteres primitivos, incluida zeta. No se requiere Montgomery ni una conjetura sobre correlaciones cruzadas. No se reauditan los capitulos historicos completos.

## L62. Energia de una funcion L con ventanas separadas

Sea chi primitivo de conductor q (q=1 representa zeta), q<=N. Sea g real en C_c^infty((-1/2,1/2)), como en L59. Se permite tambien g' como test, sin exigir su normalizacion. Para u asintoticamente menor que N, u>=1, x en [N/8,7N/8], definimos

$$V_{u,\chi,g}(x)=\sum_{\gamma\in\mathcal T_\chi}\int_0^\infty g((y-x)/u)y^{-1/2+i\gamma}\,dy,$$

donde la subcoleccion finita de ceros T_chi es arbitraria, cuenta multiplicidades y no depende de x. Se puede tomar el corte de L60 y, por convergencia, toda la coleccion. El unico resultado sobre la distribucion de ceros que se utiliza es el conteo local clasico, uniforme:

$$\#\{\gamma: |\gamma-b|\le1\}\ll \log(2q(|b|+2)).\tag{30.1}$$

Para q>1 es consecuencia de Riemann--von Mangoldt para Dirichlet (por ejemplo, Bennett, Martin, O'Bryant y Rechnitzer, *Counting zeros of Dirichlet L-functions*, Math. Comp. 90 (2021), 1455--1482, DOI 10.1090/mcom/3599; el conteo simetrico en altura tambien acota un intervalo de cualquiera de los signos). Para q=1 se usa el conteo clasico de zeta. No se deduce (30.1) de una ley de correlacion.

**Afirmacion.** Uniformemente para u=o(N), q<=N y el corte espectral,

$$\int_{N/5}^{4N/5}|V_{u,\chi,g}(x)|^2dx\ll_g Nu\log^2(2N),\qquad \int_{N/5}^{4N/5}|V'_{u,\chi,g}(x)|^2dx\ll_g (N/u)\log^2(2N).\tag{30.2}$$

**Demostracion.** Ponga h=u/N, x=Nr, con r en un compacto fijo de (0,1) que contiene [1/5,4/5]. Para N grande se puede escoger un corte C_c^infty dentro de [1/8,7/8] igual a 1 en ese intervalo. Escribimos el nucleo exactamente como

$$K_{u,x}(1/2+i\gamma)=uN^{-1/2+i\gamma}r^{i\gamma}A_\gamma(r),$$

$$A_\gamma(r)=\int g(z)(r+hz)^{-1/2}\exp(i\gamma\log(1+hz/r))\,dz.$$

Para cualesquiera enteros a,j>=0, en dicho compacto,

$$|\partial_r^j A_\gamma(r)|\ll_{a,j,g}(1+h|\gamma|)^{-a}.\tag{30.3}$$

En efecto, al diferenciar j veces se obtienen amplitudes de derivadas en z uniformes tras retirar a lo sumo j factores de 1+h|gamma|. Para h|gamma|>=1, la fase en z, dividida por gamma h, tiene primera derivada (r+hz)^(-1) acotada lejos de cero y todas las derivadas necesarias acotadas. Se integra por partes a+j veces sin bordes; para h|gamma|<=1 se usa la integral directa. No se diferencian los pesos aritmeticos w_N ni los cortes en t.

Al integrar el producto de dos nucleos contra el corte fijo en r, y usar dos integraciones por partes en log r con (30.3), obtenemos, para a>=4,

$$|\langle K_\gamma,K_\eta\rangle|\ll_g u^2\frac{(1+h|\gamma|)^{-a}(1+h|\eta|)^{-a}}{(1+|\gamma-\eta|)^2}.$$

Para cada gamma, (30.1) y la suma de (1+|k|)^(-2) log(2q(|gamma|+|k|+3)) en k entero dan

$$\sum_\eta(1+|\gamma-\eta|)^{-2}\ll \log(2q(|\gamma|+2)).$$

Por (30.1) otra vez y agrupacion diadica de |gamma|,

$$\sum_\gamma(1+h|\gamma|)^{-a}\log(2q(|\gamma|+2))\ll h^{-1}\log^2(2N),$$

pues 1/N<=h<=1, q<=N. Resulta la primera cota de (30.2). Para la segunda, diferenciar la ventana da exactamente V'_g=-u^(-1)V_{g'}; se repite el mismo argumento. Todas las cotas valen para subcolecciones porque se estiman sumas absolutas mayoradas por el conjunto de ceros completo. QED.

**Muestreo.** Para x_t=N-ut en [N/4,3N/4] y t entero, los intervalos J_t=[x_t-u/2,x_t+u/2] tienen interiores disjuntos y quedan en [N/5,4N/5] para N suficientemente grande. El teorema fundamental del calculo y Cauchy--Schwarz dan para toda funcion diferenciable V,

$$|V(x_t)|^2\le (2/u)\int_{J_t}|V|^2+2u\int_{J_t}|V'|^2.$$

Se integra la desigualdad |V(x_t)|<=|V(y)|+sqrt(u)(integral_J |V'|^2)^(1/2) respecto de y. Sumando en t y usando (30.2),

$$\boxed{\sum_{t:\,x_t\in[N/4,3N/4]}|V_{u,\chi,g}(x_t)|^2\ll_g N\log^2(2N).}\tag{30.4}$$

Puede retenerse cualquier subconjunto de t, incluido (t,N)=1, y multiplicar cada muestra por un peso uniformemente acotado. No se promedia N. El argumento es una cota de energia de una sola funcion L, no una estimacion de correlaciones entre caracteres. No se aplica la ortogonalidad de Dirichlet a primos de forma indebida.

## L63. Suma sobre caracteres inducidos de conductor pequeno

Sea Z_{<=Q}(t) la parte de (29.4) en que el caracter primitivo inductor tiene conductor q<=Q, con 1<=Q<=S y u en J_S (u comparable a S). Para cada u, el numero de tales caracteres modulo u es

$$n_u(Q)=\sum_{q\mid u,\ q\le Q}\varphi^*(q),$$

donde phi^*(q) cuenta caracteres primitivos (phi^*(1)=1). En efecto, cada caracter modulo u tiene un unico inductor primitivo y cada caracter primitivo de conductor divisor de u induce uno modulo u. Por (30.4), la norma l2 de cada V_{u,chi*,g}, restringida a los t del bloque y multiplicada por el peso w_u(t) y la mascara de coprimalidad, es O_W,g(sqrt(N) log(2N)). Se usa la desigualdad triangular, no se supone cancelacion de mu ni independencia entre caracteres. Como |mu(u) overline(chi(N))|<=1,

$$\|Z_{\le Q}\|_2\ll_{W,g}\sqrt N\log(2N)\sum_{u\in J_S}\frac{n_u(Q)}{\varphi(u)}.$$

Usando phi(u)^(-1) <<_eps S^(-1+eps), phi^*(q)<=phi(q)<=q, y contando multiplos de q en J_S,

$$\sum_{u\in J_S}\frac{n_u(Q)}{\varphi(u)}\ll_\epsilon S^{-1+\epsilon}\sum_{q\le Q}q(S/q+1)\ll_\epsilon QN^\epsilon.$$

Por tanto, bajo GRH,

$$\boxed{\|Z_{\le Q}\|_2\ll_{W,g,\epsilon}Q\sqrt N\,N^\epsilon.}\tag{30.5}$$

La cota incluye todos los ceros de esos conductores, no solamente frecuencias pequenas. Si un mismo caracter primitivo aparece en varios modulos, se cuenta cada aparicion y se conserva su peso; la demostracion no trata esas apariciones como independientes.

## P24. Cota para el residuo firmado de conductores pequenos

Como 0<=beta_V(t)<=log N y L*S es comparable a N, por Cauchy--Schwarz y (30.5),

$$\boxed{\left|\sum_{t\in I_L}\beta_V(t) Z_{\le Q}(t)\right|\ll_{W,g,\epsilon}\frac{QN^{1+\epsilon}}{\sqrt S}.}\tag{30.6}$$

En balance estricto S,L comparables a sqrt(N), tomando Q=floor(N^(1/8)), la cota es O(N^(7/8+eps)). Un corte adaptativo Q=floor(S^(1/4)) en todo el rango S,L >> N^(1/5) da O(N^(19/20+eps)), despues de sumar los O(log^2 N) bloques (epsilon absorbe el coste logaritmico). Asi, (29.7) implica

$$\boxed{G(N)\ge D_NN\mathfrak S(N)-\mathcal Z_N^{>Q}-O_{W,g,\epsilon}(N^{19/20+\epsilon}).}\tag{30.7}$$

Aqui Q depende del bloque; no se agrega un nuevo principal ni se supone una cota para el residuo de conductores grandes. Este error es sublineal, pero mayor que el exponente 9/10 de (29.7). Si se desea conservar ese exponente, puede elegirse en cada bloque Q=max(1,floor(sqrt(S)*N^(-1/10))). Entonces (30.6) da O(N^(9/10+eps)) en todo el rango, y en balance Q es de orden N^(3/20). El rango de conductores que se retira es menor en los bloques con S minimo; para dichos bloques Q puede ser 1. Ambos cortes son alternativas, no ahorros acumulables.

Para la ruta de energia O12, (30.5) da

$$\|Z_{\le Q}\|_2/(\sqrt L S)\ll_\epsilon QN^\epsilon/\sqrt S.$$

Con Q=S^(1/4) el cociente es O(N^(-1/20+eps)). Por tanto O12 (permitiendo reducir sigma) se mantiene como condicion suficiente al reemplazar Z por Z_{>Q} y usar la desigualdad triangular. No se necesita estimar las correlaciones mixtas entre ambos grupos por separado. No se ha acotado Z_{>Q} y no se ha obtenido una mejora de la cota inferior global para Goldbach.
