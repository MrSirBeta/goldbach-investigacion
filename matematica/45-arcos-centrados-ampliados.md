# 45. Control de arcos ampliados del residuo puntual

Notacion de 44. Para X>=2 y z=1/X-2pi i alpha, sea 1/X<=h<=1/16 (X suficientemente grande). Se demuestra

$$\int_{-h}^h |\mathcal K(z)|\,d\alpha\ll Xh\log^2(2X)+1\quad\text{bajo RH}.\tag{45.1}$$

Esta cota para el residuo centrado, solo cerca de 0 y 1/2, no se suma a los ahorros de Vaughan ni es una cota de todos los arcos racionales. No requiere GRH.

## 45.1. Parte de ceros

Languasco–Zaccagnini (1011.3198, lema 1, atribuido a Languasco–Perelli) dan bajo RH

$$\int_{-h}^h|\widetilde S(\alpha)-1/z|^2d\alpha\ll Xh\log^2 X,$$

con S tilde = sum Lambda(n)e^-nz. Por Chebyshev, V(x)=sum(Lambda-w)(n)<=O(sqrt(x)) incluso sin RH, ya que theta(sqrt x)=O(sqrt x) y las potencias superiores se acotan por O(x^(1/3)log x). De ahi |sum (Lambda-w)(n)e^-nz|<=sum(Lambda-w)(n)e^-n/X=O(sqrt X), uniformemente en alpha. Retirar 2 cuesta O(1); B(z)-1/z=O(1) en el arco indicado por su expansion analitica. Entonces

$$\int_{-h}^h|A(z)|^2d\alpha\ll Xh\log^2(2X).\tag{45.2}$$

## 45.2. Parte aritmetica: nueva estimacion de Lambert

Usar h(d) del capitulo 42, aqui escrita H_d para no confundirla con la anchura h. Sabemos sum_{d<=Y}H_d<<log(2Y), sum_{d>Y}H_d/d<<1/Y, y sum_d H_d/d=1/C_2. Ademas sum_{d<=Y}d H_d<<Y: del capitulo 42, H_d=(g*f)(d), f(n)=1/n, sum |g(a)|<infinito; sum_{ab<=Y} a|g(a)| <= Y sum|g|.

De (43.1), con variable z,

$$J(z)=4C_2\sum_{d\ge1}dH_d\frac{e^{-2dz}}{(1-e^{-2dz})^2}.$$

Tomar D=floor(1/(16h)), asi D>=1, D~1/h, D<=X/16. Para d<=D y |alpha|<=h, |2dz|<=1/8+pi/4<1. La funcion e^-w/(1-e^-w)^2-w^-2 es holomorfa y acotada en |w|<=1 (singularidad removible en cero). Por tanto

$$J_{\le D}(z)=\frac{C_2}{z^2}\sum_{d\le D}H_d/d+O(D).$$

Como B(z)^2=z^-2+O(1), integrar la diferencia cuesta O(X/D+hD+h)=O(Xh+1), usando integral de |z|^-2 sobre la recta = X/2.

Para d>D, sea r=e^-2d/X. La funcion r/|1-r e(2d alpha)|^2 es positiva y periodica de periodo 1/(2d). Su media en un periodo es r/(1-r^2), por Parseval de la serie geometrica. Cubrir [-h,h] con periodos completos da

$$\int_{-h}^h\frac{r}{|1-r e(2d\alpha)|^2}d\alpha\le (2h+1/d)\frac{r}{1-r^2}\ll h\frac{r}{1-r^2},$$

porque d>D implica dh>1/16. Para d<=X, r/(1-r^2)<<X/d; para d>X, <<exp(-2d/X). Sumar con d H_d y usar las cotas acumuladas anteriores da O(Xh log(2X)) para el primer bloque, O(Xh) para el segundo (sumacion parcial o intervalos diadicos). Concluimos incondicionalmente:

$$\int_{-h}^h |J(z)-B(z)^2|d\alpha\ll Xh\log(2X)+1.\tag{45.3}$$

Unir con (45.2) prueba (45.1). El uso de valores absolutos es legitimo para estos arcos; no para concluir una cota sublineal en todo el circulo.

## 45.3. Transferencia exacta a la cota puntual

K_o esta soportado en pares, asi K(z) es periodica en alpha con periodo 1/2. Sea U_h la union de los arcos de radio h en 0 y 1/2 sobre el circulo. Por inversion, con X=N par,

$$K_o(N)=e\int_{-1/2}^{1/2}\mathcal K(1/N-2\pi i\alpha)e(-N\alpha)d\alpha.$$

Para cualquier B>2 fijo, h=log(2N)^(-B) satisface las restricciones eventualmente. De (45.1) la contribucion absoluta de U_h es O(N/log^(B-2)(2N)). En particular B=3 da O(N/log N). Para N>=6, por (41.3), bajo RH

$$G(N)=N\mathfrak S(N)+e\Re\int_{\mathbb T\setminus U_h}\mathcal K(1/N-2\pi i\alpha)e(-N\alpha)d\alpha+O(N/\log N+\sqrt N\log^2 N).\tag{45.4}$$

Asi una cota unilateral >= -(1-c)N S(N) sobre el integral restante, incluyendo el factor e, con c>0 fijo, prueba Goldbach eventual bajo RH. NO se ha demostrado tal cota. Es una mejora del control angular alrededor de los dos racionales especificados respecto de los arcos de anchura 1/N; no es un nuevo record de arcos mayores ni una mejora global del margen. Para la envolvente fuerte sqrt(N)log^B N, la cota O(N/log N) no basta. Se puede estrechar h para reducir este error, dejando un complemento mayor.

## 45.4. Por que los ceros altos siguen siendo relevantes

Con delta=pi/2-|arg z|, RH y Stirling dan

$$|\Gamma(1/2+i\gamma) z^{-1/2-i\gamma}|=|z|^{-1/2}|\Gamma(1/2+i\gamma)|e^{\gamma\arg z}.$$

Cuando arg z tiende a pi/2, la suma absoluta sobre gamma>0 es asintotica a

$$\frac{|z|^{-1/2}}{\sqrt{2\pi}\,\delta}\log(1/\delta).$$

En efecto |Gamma|~sqrt(2pi) exp(-pi gamma/2) y sum_{gamma>0} exp(-delta gamma)~(2pi delta)^-1 log(1/delta) por integracion de Riemann–von Mangoldt. Para arg z negativo se intercambian signos. En un angulo fijo alpha!=0 y X grande, delta~1/(2pi X |alpha|): las ordenadas de escala X|alpha| ya no estan fuertemente amortiguadas. Esta es una estimacion de magnitudes absolutas, no una cota inferior del modulo de la suma compleja. El pequeno tamano de los modos en t real NO puede extrapolarse uniformemente a la inversion de Fourier.
