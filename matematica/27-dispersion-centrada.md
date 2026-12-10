# 27. Retirada del fondo de Ramanujan y dispersión en la variable larga

Ronda 12. L52–L53 se aplican al residuo (24.7). Los ahorros de este capítulo usan GRH. No se prueba O7, O8 u O9 ni una mejora de la cota inferior global. Se mantiene $U=V=\lfloor N^{1/5}\rfloor$ de (24.10); los cortes mayores de (24.9) son compatibles con la retirada del modelo si se conserva GRH, pero no se reivindica aquí una prueba con RH sola.

## L54. Entrada de Mertens en progresiones

Usamos la consecuencia uniforme de GRH

$$\sum_{n\le x,\ n\equiv a\pmod q}\mu(n)\ll_\epsilon x^{1/2+\epsilon}\quad(x\ge2),\tag{27.1}$$

para cualquier clase, incluso no reducida. Referencia: Lynnelle Ye, *Bounding sums of the Möbius function over arithmetic progressions*, arXiv:1406.7326v1, teorema 1.1, página 4; el teorema da una estimación más precisa en términos de $x/(a,q)$, sin restricción en q. La forma débil (27.1) es suficiente; los casos con $x/(a,q)$ acotado se cubren trivialmente. Se verificó el enunciado en el original, no se audita íntegramente su prueba. La relación con los ceros de Dirichlet entra a través de este teorema, no de una nueva hipótesis de independencia.

Particione el residuo en bloques diádicos $d\in I$, $k\in J$ con $d\asymp D$, $k\asymp K$, $DK\asymp N$ por el soporte, $D,K\gg N^{1/5}$ y $(dk,N)=1$. Los intervalos pueden estar recortados en U,V. Sea $w(d,k)=w_N(1-dk/N)$. En cada variable por separado tiene norma sup y variación total acotadas uniformemente (17.1). Restricciones a intervalos conservan esta propiedad.

La expansión (26.3) permite aplicar (27.1) a la suma de Möbius del modelo, antes de Cauchy. En efecto, $c_r(kd-N)=\sum_{h\mid r}h\mu(r/h)1_{kd\equiv N\pmod h}$. Cada condición es una sola progresión si $(k,h)=1$ y, si $(h,N)=1$ pero $(k,h)>1$, es imposible. Se añade $(d,N)=1$ mediante inclusión-exclusión, con a lo sumo $\tau(N)\ll_\epsilon N^\epsilon$ términos. Cada intersección es vacía o una progresión por CRT generalizado. Por sumación parcial, cada progresión en I con peso w aporta $O_{W,\epsilon}(D^{1/2+\epsilon})$. Como $\sum_{h\mid r}h\le r\tau(r)$, $r/\varphi(r)\ll_\epsilon r^\epsilon$ y $\tau(r)\ll_\epsilon r^\epsilon$, la suma sobre $r\le R$ cuesta $O_\epsilon(R^{1+\epsilon})$.

En la primera orientación esto prueba, uniformemente para $1\le R\le N$,

$$\left|\sum_{d\in I,k\in J,(dk,N)=1}\mu(d)\beta_V(k)w(d,k)M_{R,k}(d)\right|\ll_{W,\epsilon}KR\sqrt D\, N^\epsilon.\tag{27.2}$$

Se han absorbido $b_N(k)\ll_\epsilon N^\epsilon$, $\beta_V(k)\le\log N$ y todos los factores con epsilons auxiliares menores.

También vale (27.2) si se reemplaza $M_{R,k}(d)$ por $M_{R,d}(k)$. Este caso requiere cuidado, pues $b_N(d)$ y la condición $(r,d)=1$ dependen de d. Escribimos

$$b_N(d)=\frac N{\varphi(N)}\sum_{a\mid d}\frac{\mu^2(a)}{\varphi(a)}\quad((d,N)=1),$$

por el producto de Euler de $d/\varphi(d)$. Incorporamos $(d,Nr)=1$ por inclusión-exclusión y $a\mid d$ como otra progresión. La suma sobre a hasta $O(D)$ de $1/\varphi(a)$ es $O_\epsilon(D^\epsilon)$, por ejemplo usando $a/\varphi(a)\ll_\epsilon a^\epsilon$. Los costes $\tau(Nr)$ se absorben en $N^\epsilon$. Esto conserva (27.2) en la segunda orientación; no se ha supuesto cancelación de Möbius contra un primo.

## P19. Cota de ambos fondos y reducción del residuo

Por $DK\asymp N$ y $D\gg N^{1/5}$, la cota de ambos modelos en un bloque es $O_{W,\epsilon}(N^{9/10+\epsilon}R)$. Elija $R=\lfloor N^{1/20}\rfloor$. Al sumar $O(\log^2 N)$ bloques se obtiene, bajo GRH,

$$\boxed{|\text{contribución firmada del modelo de Ramanujan}|\ll_{W,\epsilon}N^{19/20+\epsilon}.}\tag{27.3}$$

La elección de orientación puede variar por bloque. El fondo anterior $b_N(k)$ (r=1) ya estaba controlado en L48 y aquí queda incluido, no se cuenta dos veces. En consecuencia, se puede reemplazar (24.7) por la suma de bloques con $a_p(N-dk)-M_{R,k}(d)$, o con $a_p(N-dk)-M_{R,d}(k)$, pagando (27.3), además del error de (24.10). Esto controla la contribución **firmada** del fondo local finito, no el valor absoluto de toda la cola ni la diferencia entre primos y ese fondo. Es una cota de un componente, no un nuevo margen de positividad. Para $R=\lfloor N^\kappa\rfloor$ con $0<\kappa\le1/20$, se obtiene $O(N^{9/10+\kappa+\epsilon})$.

## L55. Correlación mixta con una forma prima

En cualquiera de las dos orientaciones denote t la variable de promedio de escala L, u,v los coeficientes en la otra variable de escala S, $LS\asymp N$. Sea $w_u(t)=w_N(1-ut/N)$, $W_{uv}=w_uw_v$, $J_{uv}=\int_{I_L}W_{uv}(t)dt$, y $\alpha_N=\varphi(N)/N$. Los coeficientes son coprimos con N. Defina

$$A_{uv}=\sum_{t\in I_L,(t,N)=1}W_{uv}(t)a_p(N-ut)a_p(N-vt),$$

$$H_u(t)=1_{(t,N)=1}w_u(t)[a_p(N-ut)-M_{R,u}(t)].$$

Para un modo squarefree r coprimo con Nv, se evalúa la suma de $W_{uv}a_p(N-ut)c_r(vt-N)$ mediante la identidad de divisores del c_r. Cada h|r fija $t\equiv Nv^{-1}\pmod h$. Al hacer $m=N-ut$, se obtiene una progresión módulo uh. Si no es reducida, la suma prima se anula: todo posible divisor común divide u o h, ambos menores que N/4, mientras que m es al menos N/4 en el soporte. Esto también justifica que $(t,N)=1$ es automático para los términos primos: un divisor común de t y N sería menor que m y lo dividiría. Para una progresión reducida la fórmula explícita bajo GRH (véase L43) y sumación parcial dan el término principal $(u/\varphi(uh))J_{uv}$ y error $O_W(\sqrt N\log^2 N)$, ya que $uh\le NR$ y $R\le N^{1/20}$. Se usa $a_p$ en lugar de $\Lambda$, con error absorbido por el de raíz cuadrada.

El factor principal después de sumar h es

$$\sum_{h\mid r}h\mu(r/h)\frac u{\varphi(uh)}1_{(N-uNv^{-1},uh)=1},\tag{27.4}$$

donde el inverso en el término h se interpreta módulo h (para h=1 se usa el residuo cero); el indicador comprueba la progresión concreta módulo uh. El cálculo local, tras dividir por $u/\varphi(u)$, da por cada p|r:

- Si p|u, la razón $\varphi(up)/\varphi(u)=p$ y el factor es $p/p-1=0$.
- Si p no divide u y $u\equiv v\pmod p$, la progresión h divisible por p no es reducida y el factor es −1.
- Si p no divide u y $u\not\equiv v\pmod p$, el factor es $p/(p-1)-1=1/(p-1)$.

Por tanto (27.4) es cero si $(r,u)>1$, y en otro caso es $(u/\varphi(u))\mu(r)c_r(u-v)/\varphi(r)$. Esta comprobación respeta la coincidencia de raíces del capítulo 25. Al multiplicar por el coeficiente de (26.3) y sumar r, se deduce

$$\boxed{\sum_{t\in I_L,(t,N)=1}W_{uv}(t)a_p(N-ut)M_{R,v}(t)=\alpha_N b_N(u)b_N(v)J_{uv}\mathcal L_{N,R}(u,v)+O_{W,\epsilon}(N^\epsilon R\sqrt N).}\tag{27.5}$$

La fórmula incluye u=v para R finito. El coste del error es la suma de $r\tau(r)/\varphi(r)$ para r≤R, y los logaritmos y b_N(v) se absorben en N^epsilon. No se ha estimado ninguna suma de dos primos simultáneos por GRH.

## L56. Correlación entre dos modelos y residuo centrado

Para dos modos r,s se expande ambos c_r,c_s por divisores h|r,j|s. Una intersección compatible es una progresión de módulo mcm(h,j), coprimo con N. Su suma ponderada sobre $(t,N)=1$ es $\alpha_N J_{uv}/\operatorname{mcm}(h,j)+O_W(\tau(N))$ por inclusión-exclusión y la discrepancia de una progresión respecto de su integral (acotada por norma sup y variación del peso). Si es incompatible, no aporta. Por L53, los principales reconstruyen el Gram exacto; los errores al sumar los coeficientes de ambos modos se acotan como en L54. Resulta

$$\sum_{t\in I_L,(t,N)=1}W_{uv}(t)M_{R,u}(t)M_{R,v}(t)=\alpha_N b_N(u)b_N(v)J_{uv}\mathcal L_{N,R}(u,v)+O_{W,\epsilon}(N^\epsilon R^2).\tag{27.6}$$

Expanda ahora el producto $H_uH_v$, usando dos veces (27.5) y una vez (27.6). Para u≠v sustituya (26.2) con θ=1/2. Se obtiene

$$\boxed{\begin{aligned}\sum_{t\in I_L}H_u(t)H_v(t)={}&A_{uv}-\alpha_N b_N(u)b_N(v)J_{uv}\mathcal L_N(u,v)\\&+O_{W,\epsilon}\big(N^\epsilon(R\sqrt N+R^2+L/\sqrt R)\big).\end{aligned}}\tag{27.7}$$

Se absorbieron b_N(u),b_N(v) y $J_{uv}\ll_W L$. La expresión sustraída es exactamente el factor conjunto de Hardy–Littlewood de las dos formas (incluida la densidad de $(t,N)=1$), multiplicado por el peso integral. Se ha demostrado el centrado de la correlación, **no** que $A_{uv}$ sea próximo a ese principal. La diagonal se trata aparte: por Brun–Titchmarsh (L49, intercambiando las variables si hace falta), $\sum w_u^2 a_p(N-ut)^2\ll_{W,\epsilon}L N^\epsilon$; por (27.6) para u=v, $\mathcal L_{N,R}(u,u)=\sum_{r\le R,(r,Nu)=1}\mu^2(r)/\varphi(r)\ll_\epsilon N^\epsilon$ y $R^2\le L$ en este rango. Por $(a-b)^2\le2a^2+2b^2$ resulta $\sum H_u^2\ll_{W,\epsilon}L N^\epsilon$.

## P20. Criterio residual en la variable larga (no probado)

Tomamos la orientación con $L=\max(D,K)$ y $S=\min(D,K)$. Si L=D, los coeficientes interiores son $c_u=\beta_V(u)$ y los exteriores $\mu(t)$. Si L=K, son $c_u=\mu(u)$ y los exteriores $\beta_V(t)$. La retirada del fondo en esta segunda orientación está justificada por L54, no por una supuesta simetría de los pesos. Cauchy–Schwarz aporta un factor $O(L\log^2N)$ al cuadrado de la suma; los términos interiores son el Gram de H. La diagonal contribuye $O_{W,\epsilon}(LSN^\epsilon)$ antes del factor exterior.

Para cualquier δ>0 fijo y bloques con $L\ge N^{1/2+\delta}$, tome $\kappa=\min(\delta/2,1/20)>0$ y $R=\lfloor N^\kappa\rfloor$. En (27.7), $R\sqrt N/L\ll N^{-\delta+\kappa}$, $R^2/L\ll N^{2\kappa-1/2-\delta}$ y $1/\sqrt R\ll N^{-\kappa/2}$. Así el error por pareja es $O_{W,\epsilon}(LN^{-\kappa/2+\epsilon})$. Tras sumar los pares con $|c_u|\le\log N$, el error total es $O_{W,\epsilon}(LS^2N^{-\kappa/2+\epsilon})$. Esta es una reducción uniforme con ahorro real para el **error de centrado**, no para el residuo entero.

Defina la desviación real

$$\Delta_N(u,v)=A_{uv}-\alpha_N b_N(u)b_N(v)J_{uv}\mathcal L_N(u,v).$$

Una condición suficiente para un bloque no balanceado sería la cota superior firmada

$$\boxed{\sum_{u\ne v}c_uc_v\Delta_N(u,v)\ll_{W,\delta,\sigma}LS^2 N^{-2\sigma},\qquad 0<\sigma<\kappa/4.}\tag{O10}$$

En ese caso la cota de Cauchy, la diagonal ($S\gg N^{1/5}$) y (27.3) dan un ahorro de potencia para el bloque de tipo II, en particular $o(N)$ uniformemente (con epsilon suficientemente pequeño). El objetivo es una suma firmada, no exige una asintótica uniforme para cada pareja. Si los coeficientes interiores son Möbius, los signos de los productos deben mantenerse. La criba superior con constante mayor que uno y la positividad local no proporcionan (O10).

En bloques cercanos al balance ($L<N^{1/2+\delta}$) el error $R\sqrt N$ de (27.7) puede ser comparable o mayor que L; no se puede extrapolar el ahorro. Aun si se demostrara O10, quedarían estos bloques. La cota de O9 tampoco se deduce directamente de (27.7). No se ha controlado la correlación real $\Delta_N$, ni se ha encontrado un margen global uniforme sobre la cota negativa de Goldbach. El avance es un fondo explícito con error de potencia en el rango largo y una forma precisa de identificar las desviaciones que deben estudiarse. No se reivindica originalidad bibliográfica.
