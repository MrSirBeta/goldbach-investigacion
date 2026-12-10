# 24. Identidad de Vaughan: concentración de la correlación en tipo II

Ronda 11, ciclos 76–79. Se utiliza el peso exacto $w_N(t)$ y $D_N$ de L25, y $R_\star$ de L41. Las identidades son incondicionales. La evaluación de tipo I utiliza RH y Bombieri–Vinogradov (BV); se ofrece otra opción bajo GRH. Se trata de una aplicación de herramientas clásicas, no de una reivindicación de prioridad científica.

## L46. Una identidad exacta con dos umbrales independientes

Para una función aritmética $f$ escribimos $f_{\le U}(n)=f(n)1_{n\le U}$ y $f_{>U}=f-f_{\le U}$. El asterisco denota convolución de Dirichlet; $1(n)=1$ y $\delta_1$ es su unidad. Partiendo de $\log=\Lambda*1$ y $\mu*1=\delta_1$, se verifica la identidad clásica de Vaughan:

$$\Lambda=\Lambda_{\le V}+\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V}*1+\mu_{>U}*\Lambda_{>V}*1.\tag{24.1}$$

En efecto, los dos términos intermedios se combinan como $\mu_{\le U}*\Lambda_{>V}*1$, que al añadir el último término da $\Lambda_{>V}$.

Fijamos $U,V\ge2$, $UV<N/4$, y suponemos que ambos tienden a infinito. Sea

$$f_N(n)=a_p(N-n)w_N(1-n/N),\qquad \beta_V(k)=\sum_{b\mid k,\ b>V}\Lambda(b).$$

En el soporte de $f_N$, $N/4\le n\le3N/4$, de modo que el primer término de (24.1) no aporta nada. Se tiene $0\le\beta_V(k)\le\log k$ y $\beta_V(k)=0$ para $k\le V$. Por tanto, al sumar contra $f_N$,

$$\boxed{R_\star(N)=P_U(N)-J_{U,V}(N)+B_{U,V}(N)}\tag{24.2}$$

con $P_U$ de (22.1) y

$$J_{U,V}=\sum_{h\le UV}c_{U,V}(h)\sum_{h\mid n} f_N(n),\qquad c_{U,V}(h)=\sum_{ab=h,\ a\le U,\ b\le V}\mu(a)\Lambda(b),$$

$$B_{U,V}=\sum_{d>U,\ k>V,\ dk<N}\mu(d)\beta_V(k) f_N(dk).\tag{24.3}$$

Las sumas con $f_N$ se entienden sobre enteros positivos menores que N. Se tiene $|c_{U,V}(h)|\le\log h$ por $\sum_{b\mid h}\Lambda(b)=\log h$. El punto de esta reorganización, frente a la cola $T_Y$ de capítulo 23, es que ambos factores del residuo crecen con N: $U<d<N/V$, $V<k<N/U$. Además, $\beta_V$ es un peso no negativo, no una función de signos arbitrarios. No se eliminan términos por suponer cancelación de Möbius.

## L47. Evaluación del segundo término de tipo I

Si $h\le UV$ y $(h,N)>1$, el término primo en $\sum_{h\mid n}f_N(n)$ se anula: un primo común dividiría al primo $N-n\ge N/4>h$. Para los otros módulos, la contribución esperada bajo la distribución de primos en progresiones es $ND_N/\varphi(h)$ por sumación parcial con (17.1). Sea

$$Q_{U,V}(N)=\sum_{a\le U,\ b\le V,\ (ab,N)=1}\frac{\mu(a)\Lambda(b)}{\varphi(ab)}.$$

Demostramos bajo RH, uniformemente en $N,U,V$ en el rango indicado,

$$|Q_{U,V}(N)|\ll_\epsilon N^\epsilon U^{-1/2+\epsilon}\log(2V).\tag{24.4}$$

Para $b=p^j$, $p\nmid N$, el factor $\varphi(ab)$ es $\varphi(a)\varphi(b)$ si $p\nmid a$, y $\varphi(a)p^j$ si $p\mid a$. Usando la suma $A_N$ de L42 y la identidad $\mu(pa')=-\mu(a')$ cuando $p\nmid a'$ (cero cuando $p\mid a'$), se obtiene exactamente

$$\sum_{a\le U,(a,N)=1}\frac{\mu(a)}{\varphi(ap^j)}=\frac{1}{\varphi(p^j)}\left[A_N(U)+\frac{A_{Np}(U/p)}{p(p-1)}\right].\tag{24.5}$$

Se define $A_M(x)=0$ para $x<1$ y se extiende (22.2) a $1\le x<2$ aumentando la constante. Si $p\le U$, la cota de L42 aplicada al entero par $Np$ da $A_{Np}(U/p)\ll_\epsilon N^\epsilon U^{-1/2+\epsilon}p^{1/2}$; si $p>U$, es cero. El corchete de (24.5) es por tanto $O_\epsilon(N^\epsilon U^{-1/2+\epsilon})$ uniformemente. Como $\sum_{b\le V}\Lambda(b)/\varphi(b)\le 2\sum_{b\le V}\Lambda(b)/b\ll\log(2V)$ por Chebyshev y sumación parcial, se sigue (24.4).

Bajo RH+BV, para cualquier $A>0$ eligiendo $B$ suficientemente grande y $UV\le \sqrt N/(\log N)^B$, el error total de las progresiones es $O_{W,A}(N/(\log N)^A)$: se aplica (23.1) con exponente A+2 y se usa $|c_{U,V}(h)|\le\log N$ y la variación uniforme del peso. Bajo GRH, alternativamente, cada progresión aporta error $O_W(\sqrt N\log^2 N)$ y se obtiene

$$J_{U,V}=ND_N Q_{U,V}+O_W(UV\sqrt N\log^3 N).\tag{24.6}$$

Así $J_{U,V}$ es sublineal con las elecciones de parámetros de P17. No se afirma que sea positivo o negativo por sí mismo.

## L48. Retirar el fondo aritmético respetando todas las clases prohibidas por N

En (24.3), para U,V crecientes, $d,k<N/4$. Si $(dk,N)>1$, el supuesto primo $m=N-dk\ge N/4$ sería divisible por algún primo menor que m. Por tanto basta sumar $(d,N)=(k,N)=1$. No se exige $(d,k)=1$.

Sea $b_N(k)=kN/\varphi(kN)$ para $(k,N)=1$. El fondo $b_N(k)1_{(d,N)=1}$ conserva exactamente la densidad modular: su promedio sobre d módulo N es $k/\varphi(k)$, y es cero cuando una clase prohibida por N hace imposible el primo. No afirma una predicción puntual. Definimos el nuevo residuo

$$\boxed{\mathcal B_{U,V}(N)=\sum_{\substack{d>U,\ k>V,\ dk<N\\(dk,N)=1}}\mu(d)\beta_V(k)w_N(1-dk/N)[a_p(N-dk)-b_N(k)]}.\tag{24.7}$$

Bajo RH, $M_N(x)=\sum_{d\le x,(d,N)=1}\mu(d)$ satisface

$$M_N(x)=\sum_{r\le x,\ p\mid r\Rightarrow p\mid N}M(x/r)\ll_\epsilon N^\epsilon x^{1/2+\epsilon}.$$

La identidad sigue de multiplicar el producto de Euler de $1/\zeta(s)$ por $\prod_{p\mid N}(1-p^{-s})^{-1}$ (o verificar coeficientes). La cota se obtiene con la consecuencia clásica de RH para M y el argumento de producto finito de (22.3). Aplicando sumación parcial, (17.1), $\beta_V(k)\le\log k$ y $b_N(k)\ll_\epsilon (kN)^\epsilon$, se concluye, con un epsilon auxiliar menor para absorber todos los factores,

$$\boxed{|B_{U,V}-\mathcal B_{U,V}|\ll_{W,\epsilon}N^{1+\epsilon}/\sqrt U.}\tag{24.8}$$

No se aplica Mertens al producto de Möbius y primos. La retirada del fondo es una operación distinta de la cota pendiente.

## P17. Dos elecciones uniformes de los parámetros

**RH + BV incondicional.** Para A>0 fijo, elija B=B(A) suficientemente grande, $U=V=\lfloor N^{1/4}/(\log N)^{B/2}\rfloor$. El bloque $P_U$ se evalúa mediante la prueba de (23.2) (sigue válida con un corte menor que el máximo de BV), con error $O_{W,A}(N/(\log N)^A)$: la cola de las sumas de Möbius es $O(N^{7/8+\epsilon})$. Lo mismo vale para J por (24.4), BV y (17.1), y para (24.8). En consecuencia,

$$\boxed{R_\star(N)=D_NN\mathfrak S(N)+\mathcal B_{U,V}(N)+O_{W,A}(N/(\log N)^A).}\tag{24.9}$$

**GRH y error con ahorro de potencia.** Elija $U=V=\lfloor N^{1/5}\rfloor$. Las potencias de error son $1-1/10=9/10$ en (22.4), (24.4), (24.8), y $1/2+2/5=9/10$ en (24.6); los demás factores se absorben en epsilon. Se obtiene

$$\boxed{R_\star(N)=D_NN\mathfrak S(N)+\mathcal B_{U,V}(N)+O_{W,\epsilon}(N^{9/10+\epsilon}).}\tag{24.10}$$

Usando L27 y (17.3), ambas identidades se trasladan a $C_2^c(N)+2D_NN$ con los mismos órdenes de error, y dan una cota inferior para G al retirar potencias. No se ha mejorado el error de potencia 5/6 del capítulo 22: la ventaja es restringir el residuo a dos factores grandes, y excluir todas las clases prohibidas por N. No se ha probado $\mathcal B=o(N)$ ni una cota unilateral suficiente para Goldbach. Bajo RH, (24.9) y $\mathcal B\ge -\tfrac12 D_NN\mathfrak S(N)$ uniformemente serían suficientes; esta última condición está abierta. Bajo GRH, (24.10) permite buscar un margen sublineal que domine $N^{9/10+\epsilon}$.
