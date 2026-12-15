# 41. Una envolvente de Goldbach analoga a RH

Ronda 17. Nueva ruta con pesos de primos sin suavizar. No se combina su error con el de Vaughan de los capitulos 37-40. RH y GRH son hipotesis; Goldbach sigue abierta. Se usan identidades exactas y resultados clasicos. No se reivindica originalidad.

## Notacion

Sea $w(m)=\log m$ para m primo, cero en otro caso; $w_o$ su restriccion a primos impares. $G(n)=(w*w)(n)$, $G_o=w_o*w_o$, $R=\Lambda*\Lambda$. Todas las convoluciones son aditivas en enteros positivos y cuentan parejas ordenadas. Para n par, n>=6, G=G_o; para n impar $G(n)=2\log 2\,w(n-2)$. Sea $C_2=\prod_{p>2}(1-1/(p-1)^2)$ y $\mathfrak S(n)=2C_2\prod_{p|n,p>2}(p-1)/(p-2)$ en pares, cero en impares.

## 41.1. Relacion conocida con RH

Languasco-Zaccagnini, *The number of Goldbach representations of an integer* (preprint 2010; Proc. AMS 2012, DOI 10.1090/S0002-9939-2011-10957-2, https://arxiv.org/abs/1011.3198): bajo RH,

$$\sum_{n\le X}R(n)=X^2/2-2\sum_\rho X^{\rho+1}/[\rho(\rho+1)]+O(X\log^3 X).$$

Se usa para X entero; extender a X real introduce a lo sumo los errores ya considerados. El sumatorio de ceros es absolutamente convergente bajo RH. La equivalencia RH con $\sum_{n\le X}R(n)=X^2/2+O_\epsilon(X^{3/2+\epsilon})$ para todo epsilon>0 se recoge en Bhowmik-Ruzsa (https://arxiv.org/abs/1711.06442) y Bhowmik-Halupczok, Theorem 2 (https://arxiv.org/abs/1809.06920). La identidad aritmetica del capitulo 42 da $\sum_{n\le X}n\mathfrak S(n)=X^2/2+O(X\log X)$, por lo que el enunciado es equivalente con el error acumulado corregido por la serie singular.

La propuesta O17 fuerte es

$$\left|G(N)/\mathfrak S(N)-N\right|\ll \sqrt N\log^B(2N)\tag{41.1}$$

para todo par N>=6, algun B fijo. Esta propuesta IMPLICA RH: sumar $|G(n)-n\mathfrak S(n)|$ en los pares usando $\sum_{n\le X}\mathfrak S(n)\ll X$ da $O(X^{3/2}\log^B X)$; los impares aportan O(X) por Chebyshev. Ademas la diferencia entre R y G es $O(\sqrt n\log^2(2n))$ punto a punto por contar potencias de primos de exponente >=2. Al sumar, se obtiene el criterio acumulado equivalente a RH. El reciproco RH => (41.1) no esta demostrado. (41.1) implica Goldbach eventual por $\sqrt N\log^B N=o(N)$.

## 41.2. Efecto determinista de los cuadrados de primos

Definir $v=\Lambda-w$ y $V(x)=\sum_{m\le x}v(m)$. Bajo RH,

$$V(x)=\theta(\sqrt x)+\sum_{k\ge3}\theta(x^{1/k})=\sqrt x+O(x^{1/3}\log^2(2x)).$$

Por la cota RH de psi, y Chebyshev para los exponentes >=3, la igualdad es uniforme para x>=2. Expandir $G=R-2\Lambda*v+v*v$. Para X entero,

$$\sum_{n\le X}(R(n)-G(n))=2\sum_{a\le X}v(a)\psi(X-a)-\sum_{a+b\le X}v(a)v(b).$$

Sustituir psi por X-a cuesta $O(V(X)\sqrt X\log^2 X)=O(X\log^2 X)$; el ultimo termino es $O(V(X)^2)=O(X)$. Ademas $\sum v(a)(X-a)=\int_0^X V(t)dt=\frac23X^{3/2}+O(X^{4/3}\log^2 X)$. Resulta:

$$\sum_{n\le X}G(n)=\frac{X^2}{2}-\frac43X^{3/2}-2\sum_\rho\frac{X^{\rho+1}}{\rho(\rho+1)}+O(X^{4/3}\log^2 X).\tag{41.2}$$

La correccion -4/3 no puede ignorarse cuando se estudian errores de escala raiz cuadrada. El limite de la diferencia acumulada / X^(3/2) se obtiene incluso por PNT; la cota de error escrita usa RH. Se trata de una deduccion elemental a partir de la formula publicada, no una afirmacion de novedad bibliografica.

## 41.3. Centrado por paridad: identidad puntual exacta

Sea $b(m)=2$ si m es impar, cero en otro caso, $r_o=w_o-b$, $\theta_o(x)=\sum_{m\le x}w_o(m)$ y $E_o(N)=\theta_o(N-1)-N$ para N par. Como $(b*b)(N)=2N$ y $(b*r_o)(N)=2E_o(N)$,

$$K_o(N)=(r_o*r_o)(N)-N(\mathfrak S(N)-2),$$
$$G_o(N)=N\mathfrak S(N)+4E_o(N)+K_o(N).\tag{41.3}$$

Valida para todo par positivo. Para N>=4, $E_o(N)=\theta(N-1)-\log 2-N$ (para N=2, E_o=-2). La formula explicita de psi en N con semipeso y la estimacion de V implican bajo RH

$$E_o(N)=-\sqrt N-\lim_{T\to\infty}\sum_{|\gamma|\le T}\frac{N^{1/2+i\gamma}}{1/2+i\gamma}+O(N^{1/3}\log^2 N).$$

La suma se interpreta en el sentido simetrico habitual (alturas admisibles); el cambio de psi(N) a psi(N-1) cuesta O(log N). Por tanto, para N>=6,

$$G(N)=N\mathfrak S(N)-4\sqrt N-4\sum_\rho N^\rho/\rho+K_o(N)+O(N^{1/3}\log^2N).\tag{41.4}$$

La serie de ceros en (41.4) no es absolutamente convergente; NO es legal estimar terminos y sumar sin controlar la truncacion. Bajo RH, por la cota de theta, $E_o(N)=O(\sqrt N\log^2 N)$. La estimacion (41.1) es equivalente, bajo RH y permitiendo aumentar B a max(B,2), a $|K_o(N)|/\mathfrak S(N)\ll\sqrt N\log^B N$. Condicion unilateral suficiente mas debil:

$$K_o(N)/\mathfrak S(N)\ge -N+N^{1/2+\delta}\quad(0<\delta<1/2)\tag{O17}$$

para todos los pares suficientemente grandes. Esto NO esta probado. Bajo RH implicaria G(N)>0 eventualmente. El error conocido de primer orden no es una cota sobre el residuo.

## 41.4. Cancelacion acumulada del residuo, bajo RH

Por formula explicita integrada (absolutamente convergente en las contribuciones integradas de ceros), $\sum_{n\le X}R(n)=X^2/2+2\int_0^X(\psi(t)-t)dt+O(X\log^3 X)$. La deduccion de 41.2, sin sustituir V por su asintotica, da $\sum(R-G)=2\int_0^X V(t)dt+O(X\log^2 X)$. Retirar las parejas con 2 cuesta O(X). Asi

$$\sum_{n\le X}G_o(n)=X^2/2+2\int_0^X(\theta_o(t)-t)dt+O(X\log^3 X).$$

Por otro lado, $\sum_{m\le t}b(m)=t+O(1)$. Luego $\sum_{n\le X}(w_o*b)(n)=\int_0^X\theta_o(t)dt+O(X)$, y $\sum_{n\le X}(b*b)(n)=X^2/2+O(X)$. Al expandir $r_o*r_o$, resulta $\sum_{n\le X}(r_o*r_o)(n)=O(X\log^3 X)$. Como ambas convoluciones son soportadas en pares y $\sum_{n\le X}n\mathfrak S(n)=X^2/2+O(X\log X)$,

$$\sum_{\substack{N\le X\\2|N}}K_o(N)=O(X\log^3 X).\tag{41.5}$$

Para X grande y 1<=H<=X, por diferencia de (41.5), y la cota puntual de E_o,

$$\sum_{\substack{X<N\le X+H\\2|N}}(G(N)-N\mathfrak S(N))=O(X\log^3 X+H\sqrt X\log^2 X).\tag{41.6}$$

Esto garantiza un promedio relativo ponderado proximo a 1 cuando H/log^3 X -> infinito (NO es un promedio aritmetico del cociente G/(N S)). Para H suficientemente grande de orden log^3 X hay una representacion de Goldbach para algun N de la ventana. No es un resultado nuevo ni optimo: Languasco-Perelli (1994), DOI 10.5802/aif.1399, explican el resultado mas fuerte H=C log^2 X bajo RH. No se deduce que el centro de la ventana tenga una representacion. Un error aislado de tamano N es compatible con el error de (41.5).

## 41.5. Conexion con los dos ceros de Cesaro

En la formula suavizada de Languasco-Zaccagnini (2015, https://arxiv.org/abs/1206.0251) para k>1, el termino doble de ceros bajo RH tiene forma

$$X\sum_{\gamma,\eta}\frac{\Gamma(1/2+i\gamma)\Gamma(1/2+i\eta)}{\Gamma(k+2+i(\gamma+\eta))}e^{i(\gamma+\eta)\log X}.$$

Es una suma absolutamente convergente para k>1 (la amortiguacion Gamma depende de k), de escala O_k(X); los modos tienen frecuencia gamma+eta. Ello no estima la fluctuacion puntual (41.4). No se usa una diferenciacion de una cota O_k ni se permite que k o la escala cambien sin controlar las constantes. El capitulo 42 estudia la otra contribucion espectral: la de la propia serie singular.
