# 32. Mejora del Gram local mediante Mertens torcido

Ronda 15, ciclos 101–110. Se conserva la orientación de Vaughan de (28.1), los cortes U=V=floor(N^(1/5)) y los bloques J_S e I_L con u~S, t~L, LS~N, S,L >> N^(1/5). El peso w_u(x)=w_N(1-ux/N) tiene variación y supremo O_W(1), por (17.1). Esta ronda toma (24.10), (26.1)–(26.2), (29.2) y (30.1) como entradas de los capítulos anteriores; se revisan sus dependencias relevantes, no se realiza una auditoría integral de los 100 ciclos históricos. GRH es una premisa matemática explícita.

## L67. Mertens torcido uniforme y extensión a pesos

Bajo GRH, para caracteres de Dirichlet ξ de módulo r<=N^C, 1<=x<=N^C, C fijo,

$$\sum_{m\le x}\mu(m)\xi(m)\ll_{C,\epsilon}\sqrt{x}N^\epsilon.\tag{32.1}$$

Entrada clásica: bajo GRH, para cualquier δ,η>0, $1/L(\sigma+i\tau,\xi)\ll_{\delta,\eta}(r(|\tau|+2))^\eta$ en σ>=1/2+δ. Para caracteres primitivos esta es la cota de Littlewood fuera de la línea crítica; para inducidos los factores adicionales de Euler recíprocos cuestan r^η (para p suficientemente grande $(1-p^{-1/2-\delta})^{-1}\le p^\eta$, los primos pequeños aportan constante). Véase Gao–Zhao, J. Number Theory 247 (2023), introducción, que enuncia el resultado de Mertens torcido bajo GRH, y la referencia de Ye. En el rango polinómico de (32.1) basta la forma débil aquí escrita. No se usa ninguna afirmación de uniformidad sin cota de conductor.

Para explicitar la implicación, aplique Perron a $1/L(s,\xi)$ con extremo semientero entre x y el entero siguiente, línea inicial 1+1/log(2x), altura $T=N^{2C+2}$ y coeficientes de módulo <=1. El error de Perron es $O(x\log^2(2x)/T)$: para términos próximos al extremo la separación es >=1/2 y la suma de recíprocos de distancias cuesta O(log x); para los lejanos se usa convergencia absoluta a la derecha de 1. Se mueve el contorno a 1/2+δ (sin polos de 1/L bajo GRH; el polo de L para el carácter principal da un cero, no una singularidad). La vertical aporta $\ll x^{1/2+\delta}(r(T+2))^\eta\log(T+2)$, las horizontales $\ll x(r(T+2))^\eta/T$ con factor absoluto si x>=2. Elegir δ y η suficientemente pequeños respecto de C,ε y absorber el logaritmo da (32.1). x<2 se trata directamente. Por sumación parcial se conserva la cota en subintervalos y con peso de supremo y variación total O(1).

Para h|u, escriba u=hm. Si μ(h)!=0, $\mu(hm)=\mu(h)\mu(m)1_{(h,m)=1}$. La condición $(hm,N)=1$ y la máscara $(h,m)=1$ se incorporan a ξ multiplicando caracteres principales; el módulo resultante divide rNh<=N^C para C fijo. Así,

$$\left|\sum_{u\in J_S,\ h|u,\ (u,N)=1}\mu(u)\xi(u)w_u(x)\right|\ll_{W,\epsilon}\sqrt{S/h}\,N^\epsilon\tag{32.2}$$

para h<=2S; cuando h>S se ajusta la constante. Si μ(h)=0 o (h,N)>1, la suma es cero. Esta estimación no se aplica a pesos que contengan primalidad.

## L68. Parseval multiplicativo antes de tomar valores absolutos

En las definiciones de L58, para r<=N y (r,N)=1, sean

$$A_r(a;x)=\sum_{u\in J_S,\ (u,N)=1,\ u\equiv a\ (\bmod r)}\mu(u)b_N(u)w_u(x),\quad a\in(\mathbb Z/r\mathbb Z)^*.$$

El coeficiente multiplicativo $\widehat A_r(\xi;x)=\sum_{a\bmod r}^*A_r(a;x)\overline{\xi(a)}$ es una suma de Möbius torcida. Para (u,N)=1,

$$b_N(u)=\frac{N}{\varphi(N)}\sum_{h|u}\frac{\mu(h)^2}{\varphi(h)}.$$

Por (32.2) y $\sum_{h\ge1}1/(\sqrt h\varphi(h))<\infty$ (usar φ(h)>>_η h^(1-η), η<1/2), resulta uniformemente en ξ,r,x

$$|\widehat A_r(\xi;x)|\ll_{W,\epsilon}\sqrt S N^\epsilon.$$

La diferencia con (28.2) es esencial: ya no estimamos cada clase y luego pagamos su número. Por ortogonalidad multiplicativa exacta,

$$\boxed{\sum_{a\bmod r}^*|A_r(a;x)|^2=\frac{1}{\varphi(r)}\sum_{\xi\bmod r}|\widehat A_r(\xi;x)|^2\ll_{W,\epsilon}SN^\epsilon.}\tag{32.3}$$

Extender por cero fuera de las clases unidad y aplicar Parseval aditivo, como en (28.3), proporciona

$$0\le Q_r(x)\le r\sum_a^*|A_r(a;x)|^2\ll rSN^\epsilon.\tag{32.4}$$

El factor r anterior era r². Para r=1 ambos Parseval se interpretan como identidades de un solo término. Esta mejora usa GRH para las sumas de Möbius torcidas, no la correlación de primos ni el promedio sobre N.

## P27. El error del Gram local baja a la escala diagonal

Con el Gram truncado P_R definido en L58, (32.4) y $\varphi(r)^{-1}\ll_\epsilon r^{-1+\epsilon}$ dan, tras absorber logaritmos,

$$0\le P_R\ll_{W,\epsilon} LS N^\epsilon\quad (1\le R\le N).\tag{32.5}$$

En efecto, el coste por r es O(LS N^ε/r), admitiendo un epsilon auxiliar; se integra x sobre I_L. El término diagonal truncado es O(LS N^ε), tal como en P21, ya que $\sum_{r\le R}\mu(r)^2/\varphi(r)\ll_\epsilon N^\epsilon$. Fuera de la diagonal, (26.2) con R=floor(S), θ<1 fijo suficientemente cercano a 1, aporta $O_{W,\epsilon}(LS^2 S^{-\theta} N^{\epsilon/2})=O_{W,\epsilon}(LS N^\epsilon)$. La igualdad se entiende con O y se elige θ y los epsilons auxiliares en función del epsilon final. No se usa la expansión infinita en u=v.

Por tanto la suma local cruzada firmada P_× de P21 satisface

$$\boxed{|P_\times|\ll_{W,\epsilon}LSN^\epsilon.}\tag{32.6}$$

Mejora la cota anterior LS^(3/2)N^ε; en balance, pasa de N^(5/4+ε) a N^(1+ε). Usando la diagonal real de L57, se refina (28.6):

$$\boxed{\sum_{t\in I_L}|F(t)|^2=\mathscr D_{I,J}(N)+O_{W,\epsilon}(LSN^\epsilon).}\tag{32.7}$$

Su contribución al límite de Cauchy en (28.1) es O(N^(1+ε)/sqrt(S)) (frente a O(N^(1+ε)/S^(1/4))), pues LS~N. En todo el rango S>>N^(1/5), O(N^(9/10+ε)); en balance, O(N^(3/4+ε)). Esto **no** acota el error completo ni la correlación $\mathscr D$; sólo el principal local firmado y la diagonal. La condición de energía suficiente O11 puede escribirse ahora con 0<σ<1/10, en vez de 1/20, porque el error relativo LS/(LS²)=1/S es menor que N^(-2σ); la reconstrucción L61 también admite ese rango. No se demuestra ninguna de esas condiciones.

La utilidad real es que la escala del fondo local ya no excede la escala diagonal; no se puede invocar (32.7) como cota superior de la energía sin controlar $\mathscr D$. El signo no negativo de la izquierda sólo da una cota inferior del residuo, que no es la dirección requerida por Cauchy.
