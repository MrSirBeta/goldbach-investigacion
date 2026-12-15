# 43. Descomposicion angular del error de Goldbach

Usar $G$ sin suavizar y con pesos de primos. La nueva ruta es independiente de los residuos de Vaughan de v0.16. En este capitulo se requiere GRH para todas las L de Dirichlet, no solo RH.

Sea $P(z)=\sum_{m\ge1}w(m)z^m$, $J(z)=\sum_{n\ge1}n\mathfrak S(n)z^n$, $\mathcal E(z)=P(z)^2-J(z)$ para |z|<1. Todos los intercambios siguientes son absolutos dentro del disco. De (42.1),

$$J(z)=4C_2\sum_{d\ge1}d\,h(d)\frac{z^{2d}}{(1-z^{2d})^2}.\tag{43.1}$$

Por Cauchy/Fourier, con r=exp(-1/X),

$$G(N)-N\mathfrak S(N)=e^{N/X}\int_{-1/2}^{1/2}\mathcal E(re(\alpha))e(-N\alpha)d\alpha.\tag{43.2}$$

La analogia con RH no equivale a estimar la funcion solamente en z real. La extraccion exige el circulo completo.

## 43.3. Cota de GRH en arcos racionales estrechos

Bajo GRH, la formula explicita da uniformemente para cada caracter mod q:

$$\sum_{m\le x}w(m)\chi(m)=\delta_\chi x+O(\sqrt x\log^2(2qx)).$$

Se obtiene de la cota de psi(x,chi) bajo GRH retirando potencias de primos. Para el caracter principal tambien se retiran primos divisores de q, absorbidos por el error. Descomponer e(am/q) en caracteres de Dirichlet sobre unidades, con coeficientes c_chi = (1/phi(q)) sum_{b unidad} e(ab/q) conj(chi(b)). Por Parseval en el grupo de unidades, $\sum |c_\chi|^2=1$ y $\sum |c_\chi|\le\sqrt{\varphi(q)}$; $c_{\chi_0}=\mu(q)/\varphi(q)$ por Ramanujan. Primos divisores de q aportan a lo sumo log q. Luego

$$\sum_{m\le x}w(m)e(am/q)=\frac{\mu(q)}{\varphi(q)}x+O(\sqrt{qx}\log^2(2qx)).\tag{43.3}$$

Tomar $z=r e(a/q+\beta)$, r=exp(-1/X), $s=1/X-2\pi i\beta$, |beta|<=1/X. Por sumacion parcial exponencial de (43.3), |s|=O(1/X),

$$P(z)=\frac{\mu(q)}{\varphi(q)s}+O(\sqrt{qX}\log^2(2qX)).\tag{43.4}$$

En efecto, integrar el error con |s| exp(-x/X) da esa cota. Por (42.3), integrar con la derivada de x exp(-sx) da

$$J(z)=\frac{\mu(q)^2}{\varphi(q)^2s^2}+O(qX\log(2X)).\tag{43.5}$$

Se cancela exactamente el termino principal al tomar P(z)^2-J(z). Al expandir el cuadrado:

$$|\mathcal E(z)|\ll \frac{|\mu(q)|\sqrt q}{\varphi(q)} X^{3/2}\log^2(2qX)+qX\log^4(2qX).\tag{43.6}$$

Esta es una cota uniforme de la funcion generadora, no una estimacion puntual de su coeficiente.

## 43.7. Retirada de frecuencias racionales pequenas

Para X=N, sea $\mathcal A_Q$ la union (en el circulo) de arcos |alpha-a/q|<=1/X, 1<=q<=Q, (a,q)=1. Integrar (43.6) en su union, estimando por la suma de integrales (los solapamientos no causan problema para la cota absoluta). Como hay phi(q) numeradores y la longitud de cada arco es 2/X, para Q<=X se obtiene

$$\int_{\mathcal A_Q}|\mathcal E(re(\alpha))|d\alpha\ll \sqrt X Q^{3/2}\log^2(2X)+Q^3\log^4(2X).\tag{43.7}$$

Para $Q=X^{1/3-\delta}$, 0<delta<1/3 fijo, ambos terminos son o(X). En particular Q=floor(X^(1/4)) da $O(X^{7/8}\log^2 X+X^{3/4}\log^4 X)$, uniforme. Por (43.2), la contribucion de estos arcos estrechos al ERROR de Goldbach es sublineal bajo GRH; el termino principal ya se ha restado. No son todos los arcos mayores habituales y esta estimacion no cubre arcos mas anchos.

El objetivo pendiente O17-angular es controlar la contribucion firmada del complemento:

$$\operatorname{Re}\left[e\int_{\mathbb T\setminus\mathcal A_Q}\mathcal E(e^{-1/N}e(\alpha))e(-N\alpha)d\alpha\right]\ge -(1-c)N\mathfrak S(N)$$

con c>0 fijo, uniformemente en pares. Si se consiguiera, (43.7) implicaria Goldbach eventual bajo GRH. Una cota absoluta o(N) seria mas fuerte. No se ha obtenido ninguna de ellas. Para una cota de raiz cuadrada se necesita mas que (43.7) cuando Q crece. La estructura exacta de 43.2 y las cotas para arcos estrechos son el avance; no hay una prueba de positividad puntual.

## 43.8. Limites de la estrategia y siguientes pasos

El resultado de Languasco-Perelli (Mathematika 43, 1996, DOI y ficha https://www.research.unipd.it/handle/11577/122141?mode=complete) bajo GRH+GMC controla excepciones, no la fase firmada de (43.2). La formula de Pintz de Acta Arithmetica 210 (2023) 53-94, DOI 10.4064/aa220728-31-3, estima la contribucion de arcos mayores mediante ceros de Dirichlet; no afirmar que cubre todos los coeficientes puntuales. La ruta nueva puede utilizar esos metodos en los hombros de los arcos racionales. Los arcos restantes requieren una estimacion coherente en fase, no una mera correlacion de diferencias. Un error aislado de magnitud X es compatible con la cota acumulada (41.5). Mantener esto como prueba de insuficiencia de la cota, no de independencia logica de RH y Goldbach.
