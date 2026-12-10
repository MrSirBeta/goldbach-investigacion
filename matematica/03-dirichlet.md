# 3. Correlaciones de Dirichlet y momentos

## Modularidad

Para caracteres módulo q, extendidos por cero fuera de unidades,

$$\psi(x,\chi)=\sum_{n\le x}\Lambda(n)\chi(n),\quad \psi(x;q,r)=\varphi(q)^{-1}\sum_\chi\bar\chi(r)\psi(x,\chi)\ ((r,q)=1).$$

La fórmula explícita para caracteres primitivos tiene término principal $\delta_\chi x$ (delta=1 para principal) y suma de ceros $-\sum_\rho x^\rho/\rho$, más correcciones. Para imprimitive se usan los ceros del carácter primitivo inductor y se corrigen los factores de Euler omitidos. Bajo GRH las ordenadas son reales; se construye $H_\chi$ diagonal y $\mathbb H_q=\bigoplus_\chi H_\chi$.

Medida conjunta truncada para cada par: $\mu_T^{\chi,\chi'}=\sum_{|\gamma|,|\eta|\le T}\delta_{(\gamma+\eta,\gamma-\eta)}$. Montgomery para zeta controla diferencias a escala media $2\pi/\log T$, no esta medida con todos los pesos, tasas y módulos. Una ley GUE local tampoco implica independencia entre caracteres conjugados, inducidos o pares repetidos.

## Antecedente directo (1996)

Languasco–Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, proponen, bajo GRH, una cota de una suma cruzada de ceros con pesos de caracteres y sumas de Gauss:

$$F(X,T;q,a)=\sum_{\chi_1,\chi_2}\chi_1(a)\overline{\chi_2(a)}\tau(\overline{\chi_1})\tau(\chi_2)\sum_{|\gamma_1|,|\gamma_2|\le T}X^{i(\gamma_1-\gamma_2)}\frac4{4+(\gamma_1-\gamma_2)^2}.$$

Su hipótesis GMC(theta), $0<\theta\le1/2$, pide $F\ll_\epsilon q^2TX^\epsilon$ en $X^{1-\theta}/q\le T\le X$, $q\le X^\theta$, $(a,q)=1$. Consecuencia: el número de pares no Goldbach en $[X,X+X^{2\theta}]$ es $O_\epsilon(X^\epsilon)$. La cota no elimina una excepción aislada. No presentar esta correlación cruzada como una invención de nuestro proyecto.

## Método del círculo y norma

$e(t)=\exp(2\pi it)$, $S_\chi(\alpha)=\sum_{m<N}\Lambda(m)\chi(m)e(m\alpha)$. Por ortogonalidad,

$$C_{\chi,\chi'}(N)=\int_0^1S_\chi(\alpha)S_{\chi'}(\alpha)e(-N\alpha)d\alpha=\sum_{m<N}\Lambda(m)\Lambda(N-m)\chi(m)\chi'(N-m).$$

En residuos a,b unidades se recupera el conteo con $\varphi(q)^{-2}\sum_{\chi,\chi'}\bar\chi(a)\bar\chi'(b)C_{\chi,\chi'}$. Defina $B^{minor}$ sustituyendo [0,1] por arcos menores. Con $v_a=(\bar\chi(a))_\chi/\sqrt{\varphi(q)}$:

$$|E_{a,b}|=\varphi(q)^{-1}|v_a^TB^{minor}v_b|\le\varphi(q)^{-1}\|B^{minor}\|.$$

Suma sobre a+b=N mod q, a,b unidades: error <= $|A_q(N)|\|B^{minor}\|/\varphi(q)$. Para la integral completa, la suma de los conteos admisibles coincide con la entrada $(\chi_0,\chi_0)$ de $C$, porque los pares reales siempre satisfacen la congruencia. **Para arcos menores solos no se puede usar esa igualdad**: no hay ortogonalidad completa y los residuos incompatibles pueden contribuir; el error de la suma de pares admisibles sigue siendo la contracción indicada, no necesariamente la entrada principal. No confundir ambas. El cambio unitario de base no produce cancelación por sí mismo.

Una cota $\|B^{minor}\|=o(N)$, junto con la evaluación adecuada de los arcos mayores y primos excluidos, sería suficiente. No se ha demostrado. La gran criba multiplicativa para caracteres primitivos controla

$$\sum_{q\le Q}\frac{q}{\varphi(q)}\sum_{\chi\bmod q}^{*}|\sum_{n\le X}c_n\chi(n)|^2\le (X+Q^2)\sum_{n\le X}|c_n|^2.$$

Con $c_n=\Lambda(n)e(n\alpha)$ da energía total del orden de $(X+Q^2)X\log X$, no la fase de un coeficiente puntual. Cauchy–Schwarz da $\|B^{minor}\|_F^2\le |\mathfrak m|\int_{\mathfrak m}(\sum_\chi |S_\chi|^2)^2$. No proporciona la ganancia deseada.

## Momentos y correlaciones superiores

Fije X, mismos arcos para todos los coeficientes, $S_X=\sum_{p\le X}a(p)e(p\alpha)$, $f_X=1_{\mathfrak m_X}S_X^2$, $E_X(n)=\widehat f_X(n)$. Parseval y convolución en el toro dan exactamente

$$\sum_n|E_X(n)|^2=\int_{\mathfrak m_X}|S_X|^4,\qquad\sum_n|E_X(n)|^4=\|f_X*f_X\|_2^2.$$

El último objeto contiene hasta ocho factores primos/ceros. Las correlaciones n-nivel de Rudnick–Sarnak con soporte Fourier restringido no dan automáticamente la estimación de este núcleo. El operador de cuatro frecuencias (suma de las dos primeras menos las dos últimas) representa resonancias de $|W_T|^4$; las coincidencias diagonales no son las únicas. Si M frecuencias están en [0,T], dividir sus M² sumas en L intervalos de ancho d fuerza al menos M⁴/L cuádruplas ordenadas de diferencias <=d, por Cauchy–Schwarz. Para M~T log T y d fijo, eso supera las diagonales O(M²).

Hausdorff–Young y Parseval dan $\sum_n|E_X(n)|^4\ll M_X^2 X^3\log^3 X$ con $M_X=\sup_{\mathfrak m_X}|S_X|$. Esta estimación no produce el ahorro requerido con los controles disponibles. Wick para gaussianas y cumulantes (cuarto momento central = 3 varianza² + cuarto cumulante) son identidades útiles, pero no autorizan tratar los ceros como gaussianas ni cambiar un promedio de alturas por un promedio de N.

## Criterios de excepción

Si $\sum|E_X(n)|^2\ll X^{3-\delta}$, entonces el número de n en [X/2,X] con $|E_X(n)|\ge cX$ es $O(X^{1-\delta})$. Si se pudiera demostrar $\sum|E_X(n)|^4\ll X^{3+\epsilon}$, $\epsilon<1$, cada coeficiente sería $O(X^{(3+\epsilon)/4})$. La segunda condición no se deduce de la primera. Ver el criterio unilateral en 04.
