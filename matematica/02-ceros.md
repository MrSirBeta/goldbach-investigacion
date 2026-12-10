# 2. Fórmulas explícitas y operadores espectrales

## Hipótesis y reconstrucción

RH: todo cero no trivial de $\zeta$ tiene parte real 1/2. GRH: afirmación análoga para Dirichlet L. Se distinguen de la correlación de Montgomery. Para x>1, fuera de saltos, la fórmula explícita clásica es

$$\psi(x)=x-\lim_{T\to\infty}\sum_{|\Im\rho|\le T}\frac{x^\rho}{\rho}-\log(2\pi)-\tfrac12\log(1-x^{-2}).$$

En los saltos se usa el valor medio $\psi_0$. Los límites son simétricos a alturas admisibles, no se supone convergencia absoluta. Para $0<h<1/2$ y m>=2, la diferencia en m±h recupera exactamente

$$\Lambda(m)=b_h(m)-\lim_T\sum_{|\gamma|\le T}K_h(m,\gamma),$$

$$b_h(m)=2h-\tfrac12\log\frac{1-(m+h)^{-2}}{1-(m-h)^{-2}},$$

$$K_h(m,\gamma)=\frac{(m+h)^{1/2+i\gamma}-(m-h)^{1/2+i\gamma}}{1/2+i\gamma}=\int_{m-h}^{m+h}x^{-1/2+i\gamma}\,dx.$$

Las dos expresiones para K asumen RH. Cotas inmediatas: $|K|\le\min(2h/\sqrt{m-h},2\sqrt{m+h}/|1/2+i\gamma|)$.

**Inversión de Möbius.** $a(m)=\sum_{1\le d\le\log_2 m}\mu(d)\Lambda(m^{1/d})$, con Lambda=0 si el argumento no es entero, y a(1)=0. Para m=p^k la suma de Möbius se reduce a los divisores de k; para m no potencia de primo todos los términos son nulos. No usar una suma sobre divisores de m en lugar de exponentes.

## Operadores

En $\mathcal H=\ell^2$ indexada por ceros con multiplicidad y ambos signos de la ordenada, defina $He_j=\gamma_je_j$ con dominio $\{v:\sum_j\gamma_j^2|v_j|^2<\infty\}$. Es autoadjunto por construcción. $Z=I/2+iH$. Esto no construye el operador Hilbert–Pólya de manera independiente de los ceros.

En $\mathcal H\otimes\mathcal H$, $H_\pm=H\otimes I\pm I\otimes H$ con sus dominios diagonales maximales. Conmutan fuertemente; $Z\otimes I+I\otimes Z=I+iH_+$. El operador unitario

$$U(x,y)=\exp\left(\tfrac i2[H_+\log(xy)+H_-\log(x/y)]\right)$$

representa la fase de $x^{i\gamma}y^{i\eta}$. Se necesitan ambas coordenadas $u=\gamma+\eta$ y $v=\gamma-\eta$.

## Expansión exacta de R(N)

Con $m=2,\ldots,N-2$, sustituya $\Lambda(m)=b(m)-L_T(m)$, donde $L_T=\sum K$. Entonces $R(N)=\lim_T(A-2B_T+C_T)$, con

$$A=\sum_m b(m)b(N-m),\quad B_T=\sum_m b(N-m)L_T(m),$$

$$C_T=\sum_{|\gamma|,|\eta|\le T}M_N(\gamma,\eta),\quad M_N=\sum_mK_h(m,\gamma)K_h(N-m,\eta).$$

Para N fijo el intercambio es finito en m; se debe controlar el resto si N y T crecen. Para G se aplica Möbius a cada coordenada. El continuo relacionado es

$$\int_0^N x^{\rho-1}(N-x)^{\sigma-1}dx=N^{\rho+\sigma-1}\frac{\Gamma(\rho)\Gamma(\sigma)}{\Gamma(\rho+\sigma)}.$$

Bajo RH el módulo de la potencia de N del lado derecho es 1. Ello no acota la suma doble infinita. La fase continua $\gamma\log t+\eta\log(1-t)$ tiene punto estacionario $t=\gamma/(\gamma+\eta)$ cuando pertenece a (0,1). Sustituir la suma discreta por la integral requiere error explícito; no se ha obtenido.

## Resultado externo sobre Cesàro

Languasco–Zaccagnini, Forum Math. 27 (2015), k>1:

$$\sum_{n\le N}R(n)\frac{(1-n/N)^k}{\Gamma(k+1)}=\frac{N^2}{\Gamma(k+3)}-2\sum_\rho\frac{\Gamma(\rho)N^{\rho+1}}{\Gamma(\rho+k+2)}+\sum_{\rho,\sigma}\frac{\Gamma(\rho)\Gamma(\sigma)N^{\rho+\sigma}}{\Gamma(\rho+\sigma+k+1)}+O_k(N^{1/2}).$$

Es una fórmula ponderada sobre muchos enteros, no un control de cada par. Fuente: https://arxiv.org/abs/1206.0251.
