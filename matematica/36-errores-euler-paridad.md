# 36. Ortogonalidad antes de estimar los errores de la fórmula explícita

Ronda 16, ciclos 131–160. Se conservan las definiciones de los capítulos 17, 24 y 29–35: $N$ par, $w_N$ de soporte central, $D_N\to D>0$, $u=d$ con $\mu(u)\ne0$, $t=k$, $m=N-ut$, $g$ la ventana fija del capítulo 31. Se permite ahora $U,V\to\infty$ asimétricos con $UV<N/4$; en el soporte $u,t=o(N)$. Los módulos $u$ con $(u,N)>1$ no aportan primos. El objetivo es el residuo **lineal firmado**, no el cuadrado de su norma. Se supone GRH sólo en los pasos que localizan/truncan los ceros o estiman Mertens. Las identidades de este capítulo son exactas, sin hipótesis de distribución de parejas primas.

## L79. Factores omitidos: fórmula exacta tras promediar caracteres

Como $\mu(u)\ne0$, $u$ es libre de cuadrados. Todo carácter mod $u$ es producto de caracteres locales mod $p$ para $p|u$; su conductor es el producto de aquellos primos en los que el carácter local no es principal (incluye conductor 1). Si $p|u$ y el conductor de $\chi^*$ no contiene $p$, el carácter $\chi^*$ coincide, en los enteros coprimos con $h=u/p$, con el carácter inducido mod $h$; la evaluación también coincide en los enteros no coprimos con $h$ salvo los factores adicionales omitidos allí. **En $p^j$ esto no crea discrepancia**, porque $(p,h)=1$; igualmente $(N,h)=1$. El factor omitido de la derivada logarítmica tiene coeficiente $\chi^*(p^j)\log p$ y se resta al pasar de primitivo a inducido. Luego

$$\frac{1}{\varphi(u)}\sum_{\substack{\chi\bmod u\\p\nmid\operatorname{cond}(\chi)}}\overline{\chi(N)}\chi^*(p^j)=\frac{1_{p^j\equiv N\pmod{u/p}}}{p-1}.\tag{36.1}$$

Prueba: los caracteres locales principales en $p$ se corresponden biyectivamente con todos los caracteres mod $h$; use ortogonalidad y $\varphi(u)=(p-1)\varphi(h)$. Para $h=1$, la congruencia es vacía. En el caso $u=1$ la suma sobre divisores primos es vacía. No se reemplaza un carácter imprimitive por su inductor en todos los enteros.

Así, con el signo de (29.2), el error de factores de Euler es exactamente

$$e_u(t)=-\sum_{p|u}\frac{\log p}{p-1}\sum_{\substack{j\ge1\\u/p\mid N-p^j}}g((p^j-N+ut)/u).\tag{36.2}$$

El resultado se usa sólo para módulos de Möbius no nulos. Para un módulo no libre de cuadrados no se debe aplicar el factor $1/(p-1)$ sin rehacer el cálculo. En particular e_u(t) es no positivo porque g≥0. El signo de $\mu(u)e_u(t)$ puede ser cualquiera.

## L80. Cota global L1 de la imprimitivez

Sume valores absolutos de (36.2) sobre todos los pares admisibles $(u,t)$, sin necesidad de dividir en bloques. Fijados $u,p^j$, a lo sumo un t entero hace no nula la ventana, pues su soporte en t tiene diámetro menor que uno. Si $w_u(t)\ne0$, $p^j\le 2N$ para N grande. Además $p^j\ne N$ pues $p|u$ y $(u,N)=1$. Para cada $p,j$, el número de posibles h=u/p es a lo sumo $\tau(|N-p^j|)\ll_\epsilon N^\epsilon$ por (36.1). De ahí

$$\sum_{u,t:\,w_u(t)\ne0,\,\mu(u)\ne0,\,(u,N)=1}|e_u(t)|\ll_{g,\epsilon}N^\epsilon\sum_{p\le 2N}\frac{\log p}{p-1}\frac{\log(2N)}{\log p}\ll_{g,\epsilon} N^\epsilon.$$

En el último paso se absorbe $O(\log^2 N)$ usando un epsilon auxiliar; basta la suma armónica sobre todos los enteros, sin PNT. Esto mejora el antiguo O(S N^epsilon) por bloque del capítulo 29. Multiplicar por $|w_u(t)|\beta_V(t)\ll_W\log N$ no cambia el exponente. La cota es para la suma agregada **sobre todos los módulos**, no para el error relativo de cada reconstrucción. No se aplica a las sumas de ceros no triviales.

## L81. Los ceros triviales también se cancelan por paridad de caracteres

Para un carácter primitivo no principal, los ceros triviales son los enteros $-j$ con $j\ge0$ y $\chi(-1)=(-1)^j$; son simples. Para zeta son los enteros negativos pares, sin cero en s=0. El carácter inducido conserva la paridad de su inductor. Como $K_{u,t}(-j)$ no depende del carácter, para $(N,u)=1$ su coeficiente promedio es exactamente

$$A_{j,u}(N)=\frac12\left(1_{u|N-1}+(-1)^j1_{u|N+1}\right)-\frac{1_{j=0}}{\varphi(u)}.\tag{36.3}$$

La primera parte viene de $1_{\chi(-1)=(-1)^j}=(1+(-1)^j\chi(-1))/2$ y ortogonalidad. El último término corrige la excepción de zeta en s=0. En u=1 se verifica que A es uno para j par positivo y cero en los otros casos. Para j impar, A puede ser negativo. El error trivial exacto de (29.2) es $-\sum_{j\ge0}A_{j,u}K_{u,t}(-j)$, una serie absolutamente convergente porque la ventana está lejos de 1.

En el soporte, $|K_{u,t}(-j)|\ll_g (u/N)(N/8)^{-j}$, con N suficientemente grande. Por tanto

$$|\text{triv}_u(t)|\ll_g\frac uN\left(1_{u|N-1}+1_{u|N+1}+\frac1{\varphi(u)}\right).\tag{36.4}$$

Hay O(N/u) valores admisibles de t por u, pues $ut$ está entre N/4 y 3N/4; como u=o(N) el redondeo se absorbe. Luego, sumando todos los u≤N,

$$\sum_{u,t}|\text{triv}_u(t)|\ll_{g,\epsilon}\tau(N-1)+\tau(N+1)+\sum_{u\le N}1/\varphi(u)\ll_{g,\epsilon}N^\epsilon.\tag{36.5}$$

Se usa $\varphi(u)\gg_\epsilon u^{1-\epsilon}$ con epsilon auxiliar. La estimación no supone que los ceros no triviales de caracteres pares e impares se cancelen. La ortogonalidad sólo se aplica a los términos idénticos K(-j) de la parte trivial.

## L82. Fórmula reconstruida con signos y error lineal

Defina $Z_0(t)$ por (29.4) sin máscara como en L69, con todos los caracteres y corte común $T=C_A L\log^2(2N)$ por bloque. La fórmula de caracteres es válida para cualquier entero t con m central, incluso $(t,N)>1$. Si t no es coprimo con N, el primo a_p(m) es cero porque el divisor común es menor que m; las potencias se retiran por separado. Cada módulo aporta $u/\varphi(u)-Z_u(t)+e_u(t)+\text{triv}_u(t)+O_A(N^{-A})$ a Λ(m). El peso y μ(u) se ponen después.

El polo principal agregado por bloque cumple, bajo RH,

$$\left|\sum_{u\in J_S,(u,N)=1}\mu(u)w_u(t)\frac u{\varphi(u)}\right|\ll_{W,\epsilon}\sqrt S N^\epsilon.\tag{36.6}$$

Use la expansión $u/\varphi(u)=\sum_{h|u}\mu^2(h)/\varphi(h)$, la cota de Mertens coprimo (24.8), y sumación parcial por la variación uniforme del peso (17.1); la serie $\sum_h 1/(\sqrt h\varphi(h))$ converge. El argumento se conserva para un intervalo truncado. Al multiplicar por β y sumar t se obtiene $O(N^{1+\epsilon}/\sqrt S)$. No se estima el polo en valor absoluto antes de sumar μ.

Las potencias de primo $p^j$ con j≥2 se eliminan con error agregado $O_{W,\epsilon}(\sqrt N N^\epsilon)$: cada una determina el producto $ut=N-p^j\ge N/4$ y tiene a lo sumo $\tau(N-p^j)$ factorizaciones; el peso β≤log N y la masa prima excedente suman $O(\sqrt N)$ por L27. No se requiere que las potencias cumplan $(ut,N)=1$. El error de truncación, por L64/P25, se puede hacer $O(N^{-2})$ después de sumar todos los pares: hay O(N log N) factorizaciones hasta N, elegir A>4. La uniformidad de L64 vale porque u/N≤3/(4V)→0, incluso si V es sólo una potencia de log N.

En consecuencia, para $U,V\to\infty$, $UV<N/4$, la identidad de la parte lineal de Vaughan se convierte en

$$\boxed{B_{U,V}(N)=-\sum_{I,J}\sum_{t\in I_L}\beta_V(t)Z_0(t)+O_{W,g,\epsilon}(N^{1+\epsilon}U^{-1/2}+N^{1/2+\epsilon}).}\tag{36.7}$$

La partición disjunta tiene O(log² N) bloques, y se absorben logaritmos en epsilon. Se usó GRH para truncar; (36.1)–(36.5) son incondicionales. El signo negativo en (36.7) es el de los ceros en la fórmula explícita. A diferencia de (29.5), **no aparece una pérdida N/√V**: se estima directamente la suma firmada, sin convertir toda la diferencia F+Z en una norma L2. No se ha estimado la energía de Z0 ni la correlación de ceros grandes. En la ruta cuadrática se mantienen por separado las cotas previas.
