# 49. Control colectivo de arcos racionales: denominadores casi de raiz cuadrada

Ronda 19. Se vuelve a la funcion generadora E del capitulo 43, pero en notacion de Laplace. No se aplican asintoticas de modulo fijo (47.4) a modulos crecientes. La parte de Lambert es incondicional; la parte prima usa GRH. Se conservan las rutas anteriores como alternativas, no como ahorros acumulables.

## 49.1. Teorema de esta ronda

Sean X>=2, Q entero positivo, h=H/X, H>=1 y 32HQ^2<=X. Sea U(Q,h) la union en el circulo de los arcos |alpha-a/q|<=h, q<=Q, (a,q)=1. Definir

$$P(\alpha)=\sum_p\log p\,e^{-p/X}e(p\alpha),\quad J(\alpha)=\sum_n n\mathfrak S(n)e^{-n/X}e(n\alpha),\quad \mathcal E=P^2-J.$$

Bajo GRH,

$$\boxed{\int_{U(Q,h)}|\mathcal E(\alpha)|d\alpha\ll Q\sqrt{XH}\log(2X)+HQ^2\log^3(2X).}\tag{49.1}$$

Las constantes son absolutas (bajo la hipotesis indicada). Los arcos no se solapan en su interior con estos parametros; para una cota absoluta bastaria sumar sus integrales aun si hubiera solapamiento. En particular, H=1 y Q=floor(X^(1/2-delta)), delta>0 fijo, permiten retirar todos esos arcos con contribucion o(X). En (43.7) se alcanzaba Q casi X^(1/3). Para Q=floor(X^(1/4)), H=1, la nueva cota es O(X^(3/4)log X+X^(1/2)log^3 X). Tambien se puede tomar Q=floor(sqrt(X)/log^2(2X)), H=1, para X suficientemente grande: error O(X/log X).

## 49.2. Ortogonalidad antes del valor absoluto

En el arco a/q+beta, z=1/X-2pi i beta, M_q=mu(q)/phi(q). Escribimos P=M_q/z+E_a(beta). Para cada caracter chi mod q, el resultado (25), p. 360, de Languasco–Perelli (Mathematika 43, 1996, DOI 10.1112/S0025579300011827) da bajo GRH

$$\int_{-h}^h\left|\sum_n\Lambda(n)\chi(n)e^{-nz}-\delta_\chi/z\right|^2d\beta\ll Xh\log^2(2X),$$

pues h=1/(qR) con q<=R=1/(qh)<=X. Si se exige R entero se toma floor(R), ampliando el arco en un factor a lo sumo dos y conservando las restricciones (q<=floor R). Retirar potencias de primos cuesta O(sqrt X) uniformemente por Chebyshev, tambien para caracteres. Por ortogonalidad en U_q,

$$E_a(\beta)=\frac1{\varphi(q)}\sum_\chi\chi(a)\tau(\overline\chi)E_\chi(\beta)+O(\log(2q)),$$

donde E_chi es ahora la suma de primos menos delta_chi/z; el O corresponde a los primos divisores de q. Parseval multiplicativo da sum_chi |tau(chi)|^2=phi(q)^2 (valido para todos los caracteres, no solo primitivos). Luego

$$\sum_{a\in U_q}\int_{-h}^h|E_a(\beta)|^2d\beta\ll \varphi(q) Xh\log^2(2X).\tag{49.2}$$

Por otro lado sum_a int |M_q/z|^2 <= X mu(q)^2/(2 phi(q)), ya que int_R |z|^-2 d beta=X/2. Cauchy-Schwarz en (a,beta), aplicado a los terminos cruzados, da

$$\sum_a\int_{-h}^h|P(a/q+\beta)^2-M_q^2/z^2|d\beta\ll |\mu(q)| X\sqrt h\log(2X)+qXh\log^2(2X).\tag{49.3}$$

Sumando q<=Q se obtiene el primer termino de (49.1) y HQ^2 log^2 X. No se usa GMC ni se presupone independencia de caracteres. En el capitulo 43 se tomaba la estimacion individual con perdida sqrt(q) antes de sumar a; aqui se evita mediante (49.2).

## 49.3. El error aritmetico de Lambert agregado sobre los numeradores

Escribimos h_d para la funcion multiplicativa h del capitulo 42; reservamos h para la anchura. Sabemos sum_{d<=Y}h_d<<log(2Y), sum_{d<=Y} d h_d<<Y y h_d<<log^2(2d)/d (por Mertens: d h_d<=C (d/phi(d))^2). Tambien C2 sum_{q|2d} h_d/d=M_q^2, por el mismo producto de Euler de (42.3). Definir D=floor(1/(16 q h)); por nuestras hipotesis D>=q, D~1/(qh) y D<=X. La formula exacta es

$$J(a/q+\beta)=4C_2\sum_{d\ge1}d h_d\frac{e(2da/q)e^{-2dz}}{(1-e(2da/q)e^{-2dz})^2}.$$

Dividimos en cuatro estimaciones:

1. **d<=D, resonantes q|2d.** Como |2dz|<=1/8+pi/(4q)<1, se puede sustituir el factor exponencial por (2dz)^-2 con error O(1), usando la expansion analitica. Sumando e integrando sobre a, el error es O(qhD)=O(1). El coeficiente principal truncado se extiende a todos los d resonantes: la cola satisface sum_{d>D,q|2d}h_d/d<<log^2(2D)/(q'D), q'=q/(q,2), por sumacion sobre multiplos de q' y D>=q'. Multiplicar por la integral de |z|^-2 y por phi(q) cuesta O(q Xh log^2(2X)).

2. **d<=D, no resonantes.** Escribimos g=(2d,q), r=q/g>1. Como (a,q)=1, 2da/q mod 1 no es cero y sus fracciones reducidas con denominador r tienen multiplicidad a lo sumo g. |2d beta|<=1/(8q), de modo que la distancia de esas fracciones al entero mas proximo no se reduce por un factor mayor que 8/7. Con |1-u e(v)|^2=(1-u)^2+4u sin^2(pi v), u=e^-2d/X, tenemos sum_a u/|1-u e(2da/q+2d beta)|^2 << g r^2 <= q^2 (sumar las inversas de los cuadrados de las distancias). El error integrado es O(h q^2 sum_{d<=D} d h_d)=O(q).

3. **D<d<=X.** Se puede sumar sobre todos los a mod q por positividad del nucleo absoluto. La identidad exacta del nucleo de Poisson es

$$\sum_{a\bmod q}\frac{u}{|1-u e(2da/q+2d\beta)|^2}=\frac{q u}{1-u^2}\frac{1-u^{2r}}{|1-u^r e(2dr\beta)|^2},\quad r=q/(2d,q).\tag{49.4}$$

Se obtiene de la expansion de Fourier del nucleo geometrico, en la que sobreviven solamente los multiplos de r. La ultima fraccion tiene media 1 en cada periodo de longitud 1/(2dr). Sobre [-h,h] la integral es <=2h+1/(2dr), al cubrir con periodos completos. Como u/(1-u^2)<<X/d, al multiplicar por d h_d y sumar d, queda

$$\ll q Xh\sum_{D<d<=X}h_d+X\sum_{d>D}\frac{(2d,q)h_d}{d}.$$

Para la segunda suma usamos (2d,q)<=2(d,q)<=2 sum_{k|q,k|d} k. D>=q implica, para cada k|q, sum_{d>D,k|d} log^2(2d)/d^2 << log^2(2D)/(kD). Por tanto el segundo termino es O(X tau(q) log^2(2D)/D)=O(q Xh tau(q) log^2(2X)). El primero es O(q Xh log(2X)).

4. **d>X.** Aplicamos (49.4) y 1/(2dr)<=h (porque h>=1/X). Ahora u/(1-u^2)<<e^-2d/X. La cota sum_{d<=Y}d h_d<<Y da sum_{d>X} d h_d e^-2d/X<<X. El error es O(q Xh).

Concluimos incondicionalmente

$$\sum_{a\in U_q}\int_{-h}^h |J(a/q+\beta)-M_q^2/z^2|d\beta\ll qXh\tau(q)\log^2(2X).\tag{49.5}$$

Finalmente sum_{q<=Q}q tau(q)<<Q^2 log(2Q), por contar multiplos de divisores. Combinando (49.3) y (49.5) se prueba (49.1). La cota no depende de una expansion no uniforme como (47.4).

## 49.4. Consecuencia puntual y frontera que permanece

Tomando X=N par, por extraccion exacta de Fourier,

$$G(N)-N\mathfrak S(N)=e\operatorname{Re}\int_\mathbb T \mathcal E(\alpha)e(-N\alpha)d\alpha.$$

Con Q=floor(sqrt(N)/log^2(2N)) y h=1/N, (49.1) da

$$\boxed{G(N)=N\mathfrak S(N)+\mathcal R_{19}(N)+O(N/\log(2N)),\quad \mathcal R_{19}(N)=e\operatorname{Re}\int_{\mathbb T\setminus U(Q,h)}\mathcal E(\alpha)e(-N\alpha)d\alpha.}\tag{49.6}$$

Basta una cota unilateral R_19(N)>=-(1-c)N S(N), c>0 fijo, o una cota absoluta o(N). No se ha demostrado ninguna de ellas. La longitud de la union es O(Q^2 h)=O(log^-4 N), asi que aun se deja casi todo el circulo fuera. Aumentar H con Q de modo que HQ^2 sea del orden de X no conserva el ahorro de (49.1). Esto impide presentar el resultado como cobertura de los arcos de Farey completos o como aproximacion a una prueba de Goldbach medida por porcentaje de arcos. Tampoco prueba una envolvente de escala sqrt(N). La via futura debe conservar el signo y las fases entre arcos, no aplicar valores absolutos a todo el circulo. Los capitulos 47 y 48 ofrecen estructura para modulos fijos; la cota uniforme de este capitulo no procede de extrapolar dicha estructura.

No se reivindica novedad de esta estimacion frente a toda la literatura de arcos mayores. Pintz (2023) y Bhowmik–Grimmelt (2026) obtienen formulas explicitas y resultados mucho mas generales sobre arcos mayores. La comparacion aqui es con (43.7), una estimacion anterior del proyecto para la funcion de error exacta con pesos exponenciales.
