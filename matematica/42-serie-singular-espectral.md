# 42. Los ceros dentro de la serie singular

Los ceros de zeta aparecen tambien en los promedios de la correccion aritmetica de Goldbach. Este fenomeno fue estudiado por Goldston y Suriajaya, *A singular series average and the zeros of the Riemann zeta-function* (Acta Arithmetica 200, 2021, 71-90, https://arxiv.org/abs/2007.16099). Aqui se deriva el producto de Euler y una cota torcida util para nuestra siguiente etapa; no se reivindica originalidad.

Definir h multiplicativa, soportada en enteros impares libres de cuadrados, con h(1)=1 y h(p)=1/(p-2) para p>2. Entonces

$$\mathfrak S(n)=2C_2\,1_{2|n}\sum_{d|n}h(d).\tag{42.1}$$

Para Re(s)>1, intercambio absolutamente convergente:

$$D_S(s)=\sum_{n\ge1}\frac{\mathfrak S(n)}{n^s}=2C_2\,2^{-s}\zeta(s)\prod_{p>2}(1+p^{-s}/(p-2)).$$

Factorizar cada termino local como $(1+p^{-s-1})[1+2p^{-s-1}/((p-2)(1+p^{-s-1}))]$. Por tanto

$$D_S(s)=\frac{2C_2\,2^{-s}\zeta(s)\zeta(s+1)}{(1+2^{-s-1})\zeta(2s+2)}H(s),\tag{42.2}$$

$$H(s)=\prod_{p>2}\left(1+\frac{2p^{-s-1}}{(p-2)(1+p^{-s-1})}\right).$$

H es holomorfa para Re(s)>-1 por convergencia localmente uniforme del producto (los factores finitos pueden tener ceros; no afirmamos no anulacion). El denominador 1+2^(-s-1) no se anula ahi. La expresion continua meromorficamente a esa region. Los ceros de zeta dan *posibles* polos en s=rho/2-1; podria haber cancelaciones, y no se prueba que todos sean polos. Bajo RH su parte real seria -3/4. Para la serie de n S(n), D_S(s-1), los posibles polos correspondientes estan en s=rho/2 (parte real 1/4). No son los modos gamma+eta del termino doble de Goldbach. Este reescalamiento es un segundo vinculo espectral, conocido en el estudio de la serie singular. No demuestra una cota de sus coeficientes ni del conteo de Goldbach.

En s=1 el residuo es 1, pues $C_2\sum_d h(d)/d=1$. En s=0 es -1/2: $C_2H(0)=(3/4)\zeta(2)$, zeta(0)=-1/2. La segunda contribucion es compatible con el termino logaritmico en los promedios de Riesz estudiados por Goldston-Suriajaya.

## 42.3. Estimacion uniforme en frecuencias racionales

Sea $e(t)=\exp(2\pi it)$, (a,q)=1. Escribir $h=f*g$ con $f(n)=1/n$. La funcion g es multiplicativa y $g(p)=h(p)-1/p$, $g(p^2)=-h(p)/p$, g(p^j)=0 para j>=3 (para p=2, g(2)=-1/2). Asi $\sum|g|<\infty$, $\sum_{d\le x}h(d)\ll\log(2x)$ y $\sum_{d>x}h(d)/d\ll1/x$: para la ultima, sumar $\sum_{ab>x}|g(a)|/(ab^2)\ll x^{-1}\sum|g(a)|$.

Al expandir (42.1), la suma interior sobre n=2dm de $e(2adm/q)$ es $\lfloor x/(2d)\rfloor$ si q|2d, y O(q) si no (suma geometrica). Extender el termino principal a d infinito cuesta O(1). Entonces, para x>=2,

$$\sum_{n\le x}\mathfrak S(n)e(an/q)=\frac{\mu(q)^2}{\varphi(q)^2}x+O(q\log(2x)).\tag{42.3}$$

Justificacion del coeficiente: si q no es libre de cuadrados no hay d admisible q|2d; si lo es, cada p>2 divisor de q fuerza p|d, lo cual multiplica el producto base por $(h(p)/p)/(1+h(p)/p)=1/(p-1)^2$. El p=2 no modifica el factor. Para q=1, se obtiene $\sum_{n\le x}\mathfrak S(n)=x+O(\log(2x))$, y por sumacion parcial $\sum n\mathfrak S(n)=x^2/2+O(x\log(2x))$. Estas cotas no requieren RH.
