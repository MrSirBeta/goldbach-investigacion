# 4. Certificados de positividad y precisión

## Criterio unilateral

Defina $E(N)=G(N)-N\mathfrak S(N)$ y $E_-(N)=\max(0,-E(N))$. La definición no presupone una asintótica. Si, para todo X suficientemente grande, se demuestra

$$\sum_{X/2\le N\le X,\ 2\mid N}E_-(N)^4\le C X^{4-\eta}\qquad(\eta>0),$$

entonces tomando X=N se obtiene

$$G(N)\ge 2C_{tw}N-C^{1/4}N^{1-\eta/4}>0$$

cuando $N>(C^{1/4}/(2C_{tw}))^{4/\eta}$, además del umbral de validez de la hipótesis. El caso $4-\eta=3+\epsilon$ recupera el criterio de cuarta potencia inicial. Ninguna hipótesis adoptada ha sido demostrada suficiente para esta cota. Una prueba universal requiere un umbral efectivo y cobertura del intervalo restante (la verificación publicada de 2014 alcanzó $4\cdot10^{18}$).

Una cota más débil sería un déficit uniforme $E_-(N)\le (2C_{tw}-c)N$ para algún c>0. No es necesario controlar los errores positivos.

## Pesos, intersecciones y aproximación

Para cualquier $0\le w_N(m)\le1$, $G(N)\ge\sum_m w_N(m)a(m)a(N-m)$. Un peso independiente de la existencia de parejas es necesario para evitar circularidad. Si P y su reflejo ocupan más de la mitad de un universo simétrico U, se intersectan por inclusión-exclusión. Para un módulo fijo la densidad de los primos entre los candidatos tiende a cero. Cribar hasta $\sqrt N$ traslada el problema a una criba binaria: no se ha demostrado que sobrevivan candidatos.

Si b es una aproximación real a a y $\|a-b\|_2\le r$, expandir la forma cuadrática y aplicar Cauchy–Schwarz da

$$G(N)\ge\langle b,J_N b\rangle-2r\|b\|_2-r^2.$$

Si $\|b\|_2=O(\sqrt{N\log N})$, $\langle b,J_Nb\rangle\ge cN$ y $r=o(\sqrt{N/\log N})$, se obtiene positividad eventual. La primera escala proviene del segundo momento de pesos primos. La segunda condición es el cuello de botella. La reconstrucción precisa no la demuestra.

La ronda 02 propuso usar un resto truncado $O(N\log^2(NT)/T)$ a altura admisible T y x a distancia fija de enteros (y un factor log N por Möbius). Esta estimación se registró como **pendiente de verificar** con una formulación precisa y referencia antes de usarla; no es un lema de esta versión. En particular no se sustituye convergencia puntual en T por uniformidad en N sin justificación.

## Por qué el suavizado en N no basta

Para a de soporte finito (extendida por 0) y $h\ge1$, defina $A_h^+(m)=\sum_{j=0}^{h-1}a(m+j)$ y $A_h^-(m)=\sum_{k=0}^{h-1}a(m-k)$. Entonces

$$\sum_m A_h^+(m)A_h^-(N-m)=\sum_{|r|<h}(h-|r|)G(N+r).$$

Prueba: expandir, sustituir n=m+j; la otra coordenada vale N-n+j-k. Hay h-|r| parejas j,k de diferencia r. La misma identidad con paso q da $G(N+rq)$ en el lado derecho. Esto conserva residuos pero promedia diferentes N. Para h grande, una caída de tamaño N en un único coeficiente puede perderse frente al término principal de tamaño $Nh^2$. El segundo incremento discreto en h recupera $G(N+h)+G(N-h)$, no permite extrapolar una asintótica uniforme hasta h=1 sin cotas adicionales. El suavizado en m a N fijo (05) es diferente y sí conserva el objetivo individual.
