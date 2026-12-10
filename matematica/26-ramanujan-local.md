# 26. Descomposición de las correlaciones locales en modos de Ramanujan

Ronda 12. Continuación de L50 y (24.7). Se conserva el peso exacto `w_N` de (17.1), la notación $a_p$ (peso primo, no parámetro p) y $b_N(u)=uN/\varphi(uN)$ para $(u,N)=1$. En este capítulo N es par, grande, y los coeficientes u,v son positivos, coprimos con N, menores que N. Se distingue el promedio sobre residuos de la correlación real de primos.

## L52. Expansión absoluta fuera de la diagonal

Defina la suma de Ramanujan

$$c_r(m)=\sum_{a\bmod r,\ (a,r)=1}e^{2\pi iam/r}=\sum_{h\mid(r,m)}h\mu(r/h).$$

Es real y multiplicativa en r para módulos coprimos. Para un primo p vale p−1 si p divide m y −1 en otro caso. Por tanto los factores de (25.4) son 1 si p divide Nuv y, en caso contrario, $1+c_p(u-v)/(p-1)^2$. Para u distinto de v se obtiene

$$\boxed{\mathcal L_N(u,v)=\sum_{(r,Nuv)=1}\frac{\mu^2(r)c_r(u-v)}{\varphi(r)^2}.}\tag{26.1}$$

La serie comienza en r=1. Para $0<\theta<1$ y cualquier $\epsilon>0$, el producto de valores absolutos ponderados satisface

$$\sum_{r\ge1}\frac{\mu^2(r)r^\theta|c_r(u-v)|}{\varphi(r)^2}\le \prod_{p\nmid(u-v)}(1+p^\theta/(p-1)^2)\prod_{p\mid(u-v)}(1+p^\theta/(p-1))\ll_{\theta,\epsilon}|u-v|^\epsilon.$$

El primer producto converge, pues $\theta-2<-1$. Para el segundo, para cada epsilon fijo, $1+p^\theta/(p-1)\le p^\epsilon$ a partir de un primo umbral; los pequeños contribuyen una constante. No se usa esa estimación cuando u=v. Con Rankin se deduce la cota uniforme

$$\boxed{\mathcal L_N(u,v)=\mathcal L_{N,R}(u,v)+O_{\theta,\epsilon}(R^{-\theta}N^\epsilon),\quad u\ne v,}\tag{26.2}$$

siendo $\mathcal L_{N,R}$ la suma (26.1) restringida a $r\le R$. El error es absoluto, no relativo. En particular se puede tomar $\theta=1/2$. Esta es una evaluación **incondicional** de factores locales, no una estimación de la correlación de primos reales.

## L53. Modelo de rango finito y matriz de Gram

Construimos el modelo aritmético real

$$P_{R,u}(t)=\sum_{\substack{r\le R\\(r,Nu)=1}}\frac{\mu(r)c_r(ut-N)}{\varphi(r)},\qquad M_{R,u}(t)=b_N(u)P_{R,u}(t).\tag{26.3}$$

No se afirma que $P_{R,u}$ sea no negativo ni una función indicadora de criba. Como comparación, el producto finito $\prod_{p\le z,p\nmid Nu}(1-c_p(ut-N)/(p-1))$ sí es no negativo y se anula en las clases prohibidas. Su expansión corresponde a todos los divisores de un primorial; (26.3) usa un corte por módulo, no por primo.

Promedie t sobre un período común de $P_{R,u},P_{R,v}$, condicionado a $(t,N)=1$. Por CRT los módulos r,s coprimos con N conservan sus medias uniformes. Para r,s squarefree y $(r,Nu)=(s,Nv)=1$,

$$\mathbb E_t[c_r(ut-N)c_s(vt-N)]=\begin{cases}0&r\ne s,\\c_r(u-v)&r=s.\end{cases}$$

Si r≠s, algún primo aparece sólo en una de las dos sumas y su factor tiene media cero. Para r=s, las raíces $N/u$ y $N/v$ son unidades módulo cada primo y su diferencia tiene los mismos divisores comunes con r que u−v. Por ejemplo, para p primo, el promedio del producto de dos c_p con raíces a,b es p−1 si a=b y −1 en otro caso. Se sigue

$$\mathbb E P_{R,u}=1,\qquad \boxed{\mathbb E(P_{R,u}P_{R,v})=\mathcal L_{N,R}(u,v).}\tag{26.4}$$

La fórmula vale también en la diagonal para R finito, donde la suma es $\sum_{r\le R,(r,Nu)=1}\mu^2(r)/\varphi(r)$. No se toma el límite de (26.2) en la diagonal. En particular la matriz $[\mathcal L_{N,R}(u,v)-1]$ es semidefinida positiva: es el Gram de $P_{R,u}-1$. Una matriz de covarianzas positivas no proporciona por sí misma una cota superior pequeña de la energía; las correlaciones locales no son independientes ni se pueden descartar después de Cauchy–Schwarz sin justificación.

La ventaja es que ahora el componente local completo (incluidas las coincidencias de raíces) tiene una realización explícita. El siguiente capítulo lo resta **antes** de perder el signo de Möbius.
