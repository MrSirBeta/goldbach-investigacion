# 21. Una excepción aislada compatible con la asintótica de todos los demás pares

Ronda 09. El capítulo 19 mostraba que la energía de diferencias no determina la correlación reflejada. Aquí se examina otra inferencia tentadora: que una distribución modular aproximadamente correcta y una asintótica muy precisa para casi todos los pares permiten eliminar la última excepción. Se construye un modelo aritmético artificial que falla exactamente en ese punto. **No es un modelo de ceros de zeta, ni un contraejemplo a RH, GRH, Montgomery o Goldbach.** No establece independencia lógica entre esas conjeturas.

## L39. Criba local y acoplamiento por reflexión

Sea $Q\ge2$ un primorial par (por ahora fijo), $X$ un múltiplo de $2Q$, $L=\log X$, $b=Q/\varphi(Q)$. Suponga $L\ge2b$. Se considerarán los enteros $1\le m<X$ coprimos con Q; todos son impares. La aplicación $m\mapsto X-m$ permuta los candidatos y no tiene punto fijo entre ellos, pues $X/2$ es múltiplo de Q. Particione el conjunto en parejas de reflexión.

Para cada pareja, independientemente de las otras, seleccione el primer miembro con probabilidad $b/L$, el segundo con probabilidad $b/L$, o ninguno con probabilidad $1-2b/L$. Defina $a(m)=L$ si se selecciona m y 0 en otro caso; fuera del intervalo o de las clases reducidas también se pone 0. Entonces

$$\mathbb E a(m)=b1_{(m,Q)=1}\quad(1\le m<X),\qquad a(m)a(X-m)=0\quad\text{para todo m}.$$

La densidad esperada de seleccionados es aproximadamente $1/L$ sobre el intervalo entero. El soporte es coprimo con todos los primos que dividen Q. La elección no pretende reproducir el hecho de ser realmente primo.

Sea $d_N(m)$ el peso exacto de los capítulos 16–17. Para N en $[3X/4,5X/4]$ su soporte queda en $[N/4,3N/4]$ para X grande, de modo que ambas posiciones están dentro de $[1,X-1]$. Ponga $R_a(N)=\sum_m a(m)a(N-m)d_N(m)$. Por construcción $R_a(X)=0$ identicamente, incluso si el peso se sustituye por 1.

Para N diferente de X, si m y N-m son distintos, pertenecen a parejas de reflexión distintas; de lo contrario sumarían X. Por tanto sus valores son independientes. El único término diagonal, si es elegible, tiene esperanza $bL$ en vez de $b^2$. Así, uniformemente para los pares del intervalo distintos de X,

$$\mathbb E R_a(N)=b^2\sum_{(m,Q)=(N-m,Q)=1}d_N(m)+O_W(bL+b^2).$$

La variación uniforme de $d_N(Nt)$, demostrada en L25, da por sumas de Riemann en clases módulo Q (error O(1) por clase)

$$\boxed{\mathbb E R_a(N)=D_N N\mathfrak S_Q(N)+O_W(b^2 Q+bL).}\tag{21.1}$$

Aquí $\mathfrak S_Q(N)=b^2|\mathcal A_Q(N)|/Q$ es la serie singular truncada exacta. La misma fórmula de esperanza no vale en N=X, donde la elección impone una dependencia negativa completa.

## L40. Concentración simultánea, incluso en presencia de la excepción

Usamos la desigualdad de diferencias acotadas de McDiarmid: si F depende de variables independientes y al cambiar solamente la i-ésima F varía a lo sumo $c_i$, entonces

$$\Pr(|F-\mathbb EF|\ge t)\le 2\exp(-2t^2/\sum_i c_i^2).$$

Para $R_a(N)$, cambiar una pareja de reflexión modifica a lo sumo dos posiciones y, por tanto, a lo sumo cuatro términos ordenados de la suma. Cada producto ponderado está en $[0,L^2\|d_N\|_\infty]$. Por L25 podemos tomar $c_i=O_W(L^2)$ y hay a lo sumo X/2 parejas. Tomando $t=K_W\sqrt X L^{5/2}$ con K_W suficientemente grande, la probabilidad de incumplir la cota para alguno de los O(X) objetivos del intervalo tiende a cero. Se obtiene simultáneamente

$$R_a(N)=D_N N\mathfrak S_Q(N)+O_W(\sqrt X L^{5/2}+b^2Q+bL)\quad(N\ne X,\ 2\mid N).\tag{21.2}$$

El término de concentración no depende de Q. No se pide concentración en X, donde R es exactamente cero.

También podemos imponer simultáneamente restricciones lineales. Sea $I\subset[1,X-1]$ un intervalo de enteros, $q\le X$, $r\bmod q$. Escriba $k$ para el número de posiciones coprimas con Q en $I\cap\{m\equiv r\pmod q\}$. El conteo ponderado en ese conjunto tiene esperanza bk y depende de a lo sumo k parejas; al cambiar una pareja el conteo varía como máximo L, pues nunca se seleccionan ambos miembros. Si k=0 no hay error. Si k>0, McDiarmid con $t=K L\sqrt{k\log X}$ y unión sobre los O(X^4) posibles intervalos, módulos y clases da, con probabilidad tendiendo a uno,

$$\left|\sum_{m\in I,\ m\equiv r\bmod q}a(m)-bk\right|\ll L\sqrt{k\log X}.\tag{21.3}$$

La unión con el evento anterior sigue teniendo probabilidad positiva para X suficientemente grande. Por tanto existe una realización que satisface todas las cotas (21.2)–(21.3) a la vez que $R_a(X)=0$. El modelo permite un error comparable en escala al de raíz cuadrada con logaritmos para todas las sumas lineales. No se afirma que tenga la distribución exacta de primos en clases con factores no incluidos en Q.

## P14. Incluso se puede recuperar la serie singular completa, salvo un objetivo

Dejemos crecer Q. Para $z\to\infty$ tome $Q=\prod_{p\le z}p$, y elija

$$X=2Q\left\lceil e^{Kz}/(2Q)\right\rceil,$$

con K una constante fija suficientemente grande. La cota elemental de Chebyshev $\sum_{p\le z}\log p\ll z$ permite escoger K tal que $Q\le X^{1/4}$ para z grande y $\log X\sim Kz$. Por el teorema clásico de Mertens $b=\prod_{p\le z}(1-1/p)^{-1}=O(\log z)$, de modo que $L\ge2b$ eventualmente. No hay selección de Q en función de una excepción de los primos reales.

En (21.2), tanto $b^2Q+bL$ como $\sqrt X L^{5/2}$ son o(X). El factor local para un primo impar es $1-1/(p-1)^2$ si p no divide N y $p/(p-1)$ si p divide N. De aquí, uniformemente para $N\asymp X$ par,

$$\left|\log\frac{\mathfrak S(N)}{\mathfrak S_Q(N)}\right|\ll\sum_{p>z}p^{-2}+\sum_{p>z,p\mid N}p^{-1}\ll\frac1z+\frac{\log(2X)}{z\log z}=O(1/\log z).$$

En la segunda suma hay a lo sumo $\log N/\log z$ factores primos distintos. Además $\mathfrak S_Q(N)\ge2C_{\rm tw}>0$ y $D_N\to D>0$. Por tanto existe una sucesión de pesos artificiales de densidad esperada de orden $1/\log X$ con

$$\boxed{\begin{cases}R_a(X)=0,\\ R_a(N)=(1+o(1))D_N N\mathfrak S(N),&N\in[3X/4,5X/4],\ 2\mid N,\ N\ne X,\end{cases}}\tag{21.4}$$

uniformemente en los demás pares. El primer caso vale incluso sin peso y por ello no es simplemente un fallo del soporte central.

Para $q$ cuyos factores primos dividen Q y una clase reducida r, el patrón de coprimalidad dentro de la progresión tiene período $Q/\gcd(Q,q)$ en el índice de la progresión, y densidad $\prod_{p\mid Q,p\nmid q}(1-1/p)$. En consecuencia, para intervalos de longitud H, $bk=H/\varphi(q)+O(bQ)$, tomando H como longitud real o número de enteros (diferencia O(1)). Para clases no reducidas k=0. Por (21.3), las desviaciones respecto a ese fondo son $O(bQ+L\sqrt{(H/q+1)\log X})$; en particular para todo módulo $q\le z$ se preserva un error global $O(\sqrt X\log^{3/2}X)$. Esto es compatible con una buena distribución modular en un rango creciente, aunque no reproduce toda la información de las funciones L.

### Consecuencia para la investigación

Una cota de conjunto excepcional de orden $O(1)$, incluso combinada con asintóticas uniformes precisas en todos los demás objetivos y fuertes estimaciones lineales en progresiones, no excluye por sí sola una excepción aislada en un modelo general. (21.4) proporciona una obstrucción explícita, distinta de la homometría de capítulo 19. No se puede concluir que el mecanismo ocurra para los primos reales: los pesos artificiales no satisfacen la fórmula explícita de Riemann ni se les atribuye correlación de Montgomery. La siguiente prueba debe usar una propiedad específica de los primos/ceros que descarte ese acoplamiento reflejado extremo. La ganancia de capítulo 20 sigue siendo válida, pero no debe extrapolarse a todos los pares.
