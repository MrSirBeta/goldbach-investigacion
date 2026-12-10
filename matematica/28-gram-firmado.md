# 28. Dispersión con el Gram local firmado: también en el rango balanceado

Ronda 13. Se conserva $U=V=\lfloor N^{1/5}\rfloor$ y (24.10). Se usan L52 y L54. La novedad dentro del proyecto consiste en controlar la **suma firmada de todos los principales locales** sin estimar por separado las correlaciones mixtas de (27.5). No se demuestra una asintótica de parejas primas. En este capítulo L es la escala de k y S la de d: no necesariamente L≥S.

## L57. Orientación que conserva Möbius en la suma interior

Fijamos un bloque $u=d\in J_S$, $t=k\in I_L$ de (24.3), con $u>U,t>V$, $u\asymp S,t\asymp L$, $LS\asymp N$ y $S,L\gg N^{1/5}$. Se restringen los índices u a $(u,N)=1$. Todos los pesos se interpretan como cero fuera del soporte de (17.1). Sea

$$w_u(x)=w_N(1-ux/N),\qquad F(t)=1_{(t,N)=1}\sum_{u\in J_S,(u,N)=1}\mu(u)w_u(t)a_p(N-ut).$$

La contribución no centrada de este bloque de (24.3) es $B_{I,J}=\sum_{t\in I_L}\beta_V(t)F(t)$. En particular,

$$|B_{I,J}|^2\ll L\log^2N\sum_{t\in I_L}|F(t)|^2.\tag{28.1}$$

No se cambia la orientación si S>L; es precisamente la presencia de μ en el interior lo que permite el ahorro siguiente. El fondo b_N(k) retirado en (24.8) sigue siendo sublineal bajo RH; no es preciso retirarlo otra vez aquí. El bloque diagonal de $\sum|F|^2$ es $O_{W,\epsilon}(LSN^\epsilon)$, por el argumento de Brun–Titchmarsh de L49 intercambiando las variables.

## L58. Control del Gram local mediante Mertens y Parseval en residuos

Escribimos $b_N(u)=uN/\varphi(uN)$ y $\alpha_N=\varphi(N)/N$, como en capítulo 26. Para cada r≥1 coprimo con N, cada clase unidad a módulo r y cada x real de $I_L$, definimos

$$A_r(a;x)=\sum_{\substack{u\in J_S,(u,N)=1\\u\equiv a\pmod r}}\mu(u)b_N(u)w_u(x).$$

Bajo GRH y la entrada de Ye (27.1), uniformemente en r,a,x,

$$|A_r(a;x)|\ll_{W,\epsilon}\sqrt S\,N^\epsilon.\tag{28.2}$$

Prueba: para (u,N)=1, $b_N(u)=(N/\varphi(N))\sum_{h\mid u}\mu^2(h)/\varphi(h)$. Por inclusión-exclusión de $(u,N)=1$, cada condición $u\equiv a\pmod r$, $h\mid u$, $j\mid u$ para j|N es vacía o una única progresión. Se aplica (27.1) con sumación parcial: $w_N(1-ux/N)$ tiene norma sup y variación uniformemente acotadas por (17.1), también con el recorte a J. La suma sobre h≤O(S) cuesta $\sum 1/\varphi(h)\ll_\epsilon N^\epsilon$ y la inclusión-exclusión cuesta $\tau(N)\ll_\epsilon N^\epsilon$. El factor N/φ(N) es $O_\epsilon(N^\epsilon)$. Se toman epsilons auxiliares menores para la cota enunciada. Para r=1 se usa la única clase módulo 1. No se aplica Mertens a pesos primos.

Para cada r, sea

$$Q_r(x)=\sum_{\substack{u,v\in J_S\\(uv,Nr)=1}}\mu(u)\mu(v)b_N(u)b_N(v)w_u(x)w_v(x)c_r(u-v).$$

Cuando (r,N)=1, la expansión exponencial del c_r y Parseval finito dan exactamente

$$0\le Q_r(x)=\sum_{b\bmod r,(b,r)=1}\left|\sum_{a\bmod r,(a,r)=1} A_r(a;x)e^{2\pi iab/r}\right|^2\le r\sum_a|A_r(a;x)|^2\ll r^2 S N^\epsilon.\tag{28.3}$$

Para el caso r=1 se interpreta el sumatorio exponencial como un único término. Los productos son reales porque A_r es real. Al dividir por φ(r)^2 y usar r≤N, el coste por modo es $O(S N^\epsilon)$, en vez de elevar al cuadrado una cota puntual que sumaba primero todos los modos.

Sea $J_{uv}=\int_{I_L}w_u(x)w_v(x)dx$. Defina

$$P_R=\alpha_N\sum_{u,v}\mu(u)\mu(v)b_N(u)b_N(v)J_{uv}\mathcal L_{N,R}(u,v).$$

Todos los índices u,v son coprimos con N. La fórmula (26.1) truncada, también válida en la diagonal a R finito, da

$$P_R=\alpha_N\int_{I_L}\sum_{r\le R,(r,N)=1}\frac{\mu(r)^2}{\varphi(r)^2}Q_r(x)dx,$$

por lo que, para $1\le R\le N$,

$$0\le P_R\ll_{W,\epsilon}LSR N^\epsilon.\tag{28.4}$$

Aquí el promedio local ya fue evaluado exactamente por CRT; x es una variable de integración para el peso, **no** una muestra t de los primos. No se exige que el período modular completo quepa en I_L.

## P21. El principal local cruzado firmado es subcuadrático en S

Denote

$$P_\times=\alpha_N\sum_{u\ne v}\mu(u)\mu(v)b_N(u)b_N(v)J_{uv}\mathcal L_N(u,v).$$

No se usa la serie infinita en la diagonal. La diagonal de $P_R$ es $O_{W,\epsilon}(LSN^\epsilon)$, porque $\sum_{r\le R}\mu^2(r)/\varphi(r)\ll_\epsilon N^\epsilon$ y los b_N son $O_\epsilon(N^\epsilon)$. Por (26.2), para cualquier θ fijo con 0<θ<1,

$$|P_\times|\ll_{W,\theta,\epsilon} LN^\epsilon(SR+S+S^2 R^{-\theta}).$$

Tomando $R=\lfloor\sqrt S\rfloor$ y θ suficientemente cerca de 1 para el epsilon final, obtenemos, **bajo GRH**,

$$\boxed{|P_\times|\ll_{W,\epsilon}LS^{3/2}N^\epsilon.}\tag{28.5}$$

Esta cota es uniforme en todos los bloques del rango anterior, incluidos L∼S∼√N. La elección R≈√S se usa en (28.4), no en la correlación mixta (27.5); por ello no se incurre en el error R√N de aquella estimación. En balance, (28.5) es $O(N^{5/4+\epsilon})$, frente a la escala $LS^2\asymp N^{3/2}$. No es una cota para el Gram de los primos reales.

## P22. Criterio residual único para todos los bloques

Con las definiciones de L55, ahora con u=d y t=k, escribimos

$$\mathscr D_{I,J}(N)=\sum_{u\ne v}\mu(u)\mu(v)\big[A_{uv}-\alpha_N b_N(u)b_N(v)J_{uv}\mathcal L_N(u,v)\big].$$

Al desarrollar la energía exacta de F, aparece la diagonal de L57, el principal local $P_\times$ y esta desviación. En consecuencia, bajo GRH,

$$\boxed{\sum_{t\in I_L} |F(t)|^2=\mathscr D_{I,J}(N)+O_{W,\epsilon}(LS^{3/2}N^\epsilon).}\tag{28.6}$$

La no negatividad de la izquierda da la cota inferior $\mathscr D\ge -O(LS^{3/2}N^\epsilon)$. Sin embargo, Cauchy requiere una **cota superior** para esa energía. El objetivo suficiente nuevo es

$$\boxed{\mathscr D_{I,J}(N)\ll_{W,\sigma}LS^2 N^{-2\sigma}\quad(0<\sigma<1/20)}\tag{O11}$$

uniformemente en los bloques. No se requiere valor absoluto en O11. Si O11 se demuestra, (28.1), (28.6), $S\gg N^{1/5}$ y la absorción de logaritmos implican $|B_{I,J}|\ll N^{1-\sigma+\epsilon}$. Sumando los bloques y usando (24.8) y (24.10), el residuo completo es o(N) y se deduce Goldbach eventual bajo GRH. En los bloques estrictamente balanceados el aporte del error local de (28.5) a la cota de Cauchy es $O(N^{7/8+\epsilon})$ (en el rango entero es $O(N^{19/20+\epsilon})$); **no** se atribuye ese orden a B_{I,J} completo. En balance, la misma implicación local permite $0<\sigma<1/8$.

O11 es un criterio de cancelación firmado en un Gram real de parejas primas. No se ha deducido de GRH, de Montgomery ni de la correlación conjunta de Languasco–Perelli. El factor local completo ya no impide el paso al balance; la falta de una cota para la correlación real sí. No se obtiene una mejora de la cota inferior global.
