# 44. Tres escalas espectrales: transformadas de Laplace y Mellin

Ronda 18. Continuacion de 41–43. Se supone RH cuando se indica; no se supone Goldbach, simplicidad ni independencia lineal de ceros. Se usan los pesos de primos impares y el residuo exacto K_o del capitulo 41. No se reivindica originalidad bibliografica.

## 44.1. Identidad exacta

Para Re z>0 escribir P(z)=sum_{p>2} log(p)e^{-pz}, B(z)=1/sinh(z)=sum_{m impar}2e^{-mz}, A(z)=P(z)-B(z) y J(z)=sum_n n S(n)e^{-nz}, donde S(n) es la serie singular (cero en impares). El capitulo 41 implica, por convergencia absoluta,

$$\mathcal K(z)=\sum_{2|n}K_o(n)e^{-nz}=A(z)^2+B(z)^2-J(z).\tag{44.1}$$

En el eje real A(t) es real. En el plano complejo su cuadrado NO es un modulo cuadrado. Esta diferencia es esencial para la extraccion puntual.

## 44.2. Los tres espectros

La formula explicita de Languasco–Zaccagnini (1206.0251, ecuacion 15 y lema 1) da para t real positivo

$$\sum_n\Lambda(n)e^{-nt}=t^{-1}-\sum_\rho\Gamma(\rho)t^{-\rho}-\log(2\pi)+O(t^{1/2}).$$

Bajo RH escribir u=log(1/t), a=sqrt(pi)/2 y Z(u)=sum_rho Gamma(rho)e^{i gamma u}. La identidad |Gamma(1/2+i gamma)|^2=pi/cosh(pi gamma), junto con Riemann–von Mangoldt, da convergencia absoluta y uniforme para u real. Por conjugacion Z es real. Del capitulo 41, V(x)=sum_{n<=x}(Lambda(n)-w(n))=sqrt(x)+O(x^(1/3)log^2(2x)). Integrar contra t exp(-tx) da

$$\sum_n(\Lambda(n)-w(n))e^{-nt}=a t^{-1/2}+O(t^{-1/3}\log^2(2/t)).$$

Retirar el primo 2 cuesta O(1); B(t)=t^{-1}+O(t). Luego

$$A(t)=-t^{-1/2}(a+Z(u))+O(t^{-1/3}\log^2(2/t)).\tag{44.2}$$

La transformada de Mellin de J es Gamma(s)D_S(s-1) en Re s>2. El capitulo 42 (y Goldston–Suriajaya, 2007.16099, lema 2.1) da

$$D_S(s-1)=\frac{4C_2\zeta(s-1)\zeta(s)H(s-1)}{(2^s+1)\zeta(2s)}.$$

Los polos en s=2 y 1 tienen residuos 1 y -1/2. Bajo RH no hay otros polos en Re s>1/4; en particular el polo de zeta(2s) no produce un polo de su reciproco. Para 0<epsilon<1/4 se puede desplazar la integral hasta Re s=1/4+epsilon: H(s-1) esta acotada por convergencia uniforme absoluta de su producto en esa linea y en la franja, y (2^s+1)^(-1) esta acotado. Las cotas clasicas de zeta y 1/zeta en una franja a distancia positiva de la linea critica bajo RH dan crecimiento a lo sumo polinomico; Gamma decae exponencialmente en el eje vertical. Por ello

$$J(t)=t^{-2}-\tfrac12t^{-1}+O_\epsilon(t^{-1/4-\epsilon}).\tag{44.3}$$

Las frecuencias gamma/2 son posibles polos de D_S(s-1) en Re s=1/4 (con la multiplicidad y las cancelaciones que correspondan). No se afirma una expansion absolutamente convergente sobre esos polos ni se necesita simplicidad.

Al combinar (44.1)–(44.3) y B(t)^2=t^{-2}-1/3+O(t^2):

$$\boxed{t\mathcal K(t)=F(u)+O(t^{1/6}\log^2(2/t)),\qquad F(u)=\tfrac12+(a+Z(u))^2.}\tag{44.4}$$

El error del cuadrado es O(t^{-5/6}log^2(2/t)), pues Z es acotado, y el error cuadratico de (44.2) es menor. El residuo determinista de la serie singular aporta +1/2 a F; sus frecuencias gamma/2 no pueden cancelar los modos de escala t^-1, porque su contribucion al nivel t K es O_epsilon(t^(3/4-epsilon)). Hay otros errores intermedios de las potencias de primos: no se extraen gamma/2 del residuo total con (44.4).

**Resultado bajo RH:** liminf_{t->0+} t K(t) >= 1/2. Equivalentemente, para todo epsilon>0 y X suficientemente grande, sum K_o(n)e^{-n/X} >= (1/2-epsilon)X. Es una cota de un promedio firmado, no una cota de K_o(N). No se deduce de ella una representacion puntual. **Mejora durante la verificacion:** la desigualdad liminf >= 1/2 es en realidad incondicional: sin RH se puede desplazar el contorno de J a cualquier sigma=1/2+epsilon<1, pues Re(2s)>1 y el producto de Euler de zeta no se anula. Asi J(t)=t^-2-1/(2t)+O_epsilon(t^(-1/2-epsilon)), y (44.1) con A(t)^2>=0 basta. RH es necesaria en esta deduccion de la expansion espectral (44.4), no para el margen suavizado >=1/2. La contribucion de los ceros individuales sin centrar a Goldbach suavizada vive en Re s=3/2 (1+rho); despues del centrado, la interaccion con el termino de cuadrados de primos da tambien gamma en Re s=1. No confundir estos dos niveles.

## 44.3. Frecuencias coherentes: coeficientes y residuos de Abel

Agrupar los ceros de igual ordenada, A_gamma=m_gamma Gamma(1/2+i gamma), y poner A_0=a. Sea Lambda_f el conjunto {0} unido a las ordenadas distintas (no hay cero real no trivial de zeta). Definir

$$f_\omega=\tfrac12\mathbf1_{\omega=0}+\sum_{\substack{\gamma,\eta\in\Lambda_f\\\gamma+\eta=\omega}}A_\gamma A_\eta.$$

Como sum|A_gamma|<infinito, la convolucion espectral converge absolutamente y sum_omega|f_omega|<infinito, incluso si las frecuencias son densas. En particular

$$f_0=\tfrac12+\tfrac\pi4+2\sum_{\gamma>0}m_\gamma^2|\Gamma(1/2+i\gamma)|^2>\tfrac12+\tfrac\pi4.\tag{44.5}$$

La formula es valida sin asumir que las sumas de ordenadas son distintas. El promedio logaritmico de tK(t), con t=e^-u, converge a f_0: integrar cada exponencial y usar convergencia dominada. El error en (44.4) es integrable en u.

Definir D_K(s)=sum K_o(n)n^-s inicialmente para Re s>2. Por Mellin y (44.4), Gamma(s)D_K(s) continua holomorficamente a Re s>1 y se representa alli por

$$\Gamma(s)D_K(s)=\sum_\omega \frac{f_\omega}{s-1-i\omega}+H_K(s),\quad H_K\text{ holomorfa para Re }s>5/6.\tag{44.6}$$

Justificacion: partir la integral de Mellin en (0,1) y (1,infinito). La cola es entera; el error es O(t^-5/6 log^2(2/t)); el intercambio del termino principal es absoluto para Re s>1. El dominio indicado para H_K no permite afirmar que la suma de fracciones se extienda a la izquierda de Re s=1.

Para cada omega real, por convergencia dominada (|delta/(delta+i v)|<=1),

$$\lim_{\delta\downarrow0}\delta\Gamma(1+\delta+i\omega)D_K(1+\delta+i\omega)=f_\omega.\tag{44.7}$$

Es un residuo de Abel desde la derecha, no necesariamente un polo aislado. En omega=0 es estrictamente positivo por (44.5). En particular D_K no se prolonga holomorficamente a s=1. No se prueba una frontera natural completa ni ausencia de cancelacion en todas las otras frecuencias. El fenomeno de frontera natural para la serie de Goldbach con Mangoldt es estudiado por Egami–Matsumoto y Bhowmik–Schlage-Puchta (1002.4806); nuestra formulacion es para el residuo de primos impares, no se importan sus conclusiones sin prueba.

Esta obstruccion en s=1 es perfectamente compatible con una cota puntual de orden sqrt(n) log^B n (que solo daria convergencia absoluta a la derecha de 3/2). No es una refutacion de esa cota ni una demostracion de Goldbach.
