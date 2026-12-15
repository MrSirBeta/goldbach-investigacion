# 50. Correlacion mixta de los espectros de un caracter y su cuadrado

Ronda 20. Nueva ruta puntual, distinta de la integral angular O19 del capitulo 49. Se trabaja bajo GRH para las deducciones espectrales; la ortogonalidad y las identidades de soportes son incondicionales. No se reivindica originalidad bibliografica. La identidad de energia de caracteres impares del capitulo 05 es clasica y tambien es el punto de partida de T. Z. Liu, *The Goldbach problem and random matrix theory*, 10 dic 2026.

## 50.1. Notacion y ortogonalidad exacta

N>2 es par. W y V son funciones suaves reales no negativas con soporte compacto en (0,1), independientes de N. W es simetrica, W(x)=W(1-x), y no identicamente cero; V no necesita ser simetrica. Escribimos

$$\widetilde W(s)=\int_0^\infty W(x)x^{s-1}dx,$$
$$a_W(n)=\Lambda(n)W(n/N)1_{(n,N)=1},\quad b_V(n)=a_V(n)1_{n\text{ cuadrado}}.$$

Ambas sucesiones estan soportadas en 1<=n<N. Sea

$$A^W_\chi=\sum_n a_W(n)\chi(n),\quad B^V_\chi=\sum_n b_V(n)\chi(n)=\sum_{m\ge1}\Lambda(m)\chi^2(m)V(m^2/N).$$

La ultima igualdad es exacta: Lambda(m^2)=Lambda(m) y un entero cuadrado solo tiene un entero positivo como raiz cuadrada. Para vectores indexados por caracteres impares modulo N usamos

$$\langle F,G\rangle_-={2\over\varphi(N)}\sum_{\chi(-1)=-1} F_\chi\overline{G_\chi},\quad \|F\|_-^2=\langle F,F\rangle_-.$$

Hay exactamente phi(N)/2 caracteres impares. Para sucesiones reales x,y soportadas en las unidades de [1,N-1], la identidad (5.1) en forma bilineal es

$$\boxed{\langle \widehat x,\widehat y\rangle_-=\sum_n x(n)y(n)-\sum_n x(n)y(N-n),}\tag{50.1}$$

donde hat x(chi)=sum x(n)chi(n). Se obtiene al expandir y escribir 2 1_{chi impar}=1-chi(-1). La suma es real aun si los caracteres individuales son complejos. Para x,y no negativos se puede utilizar la no negatividad de la reflexion; no se afirma que todos los productos cruzados sean positivos.

Sea D_x=sum x^2, G_x=sum x(n)x(N-n). Para a=a_W,b=b_W,f=a-b, tenemos

$$\|A\|_-^2=D_a-G_a,\quad \|B\|_-^2=D_b-G_b,$$
$$\langle A,B\rangle_-=D_b-C_{a,b},\quad C_{a,b}=\sum_n a(n)b(N-n)\ge0,$$
$$G_f=G_a-2C_{a,b}+G_b,\quad D_f=D_a-D_b.\tag{50.2}$$

En particular |C_{a,b}|=O_W(sqrt(N) log^2(2N)), por el soporte de b; no se necesita estimar independientemente cada primo. El mismo orden acota |<A^W,B^V>_-| para pesos distintos. Por Chebyshev, D_a=O_W(N log(2N)), D_b=O_V(sqrt(N) log(2N)), y B^V_chi=O_V(sqrt(N)) uniformemente. Ademas

$$G_{b_V}\le4\tau(N)\|V\|_\infty^2\log^2 N,\tag{50.3}$$

porque la pareja de cuadrados tiene a lo sumo r_2(N)<=4 tau(N) representaciones enteras (identidad clasica de Jacobi). Si N no es 2 modulo 8, G_b=0: las unidades son impares, cuyos cuadrados son 1 modulo 8. Esto no dice que C_{a,b} sea cero.

## 50.2. Formula explicita uniforme y aparicion de las medias frecuencias

Para k fijo y psi=chi^k, sea psi* el caracter primitivo inductor, delta_psi=1 si psi es principal y 0 si no, m0(psi*) el orden de su cero en s=0 (0 para zeta y para caracteres primitivos impares; 1 para los pares primitivos no principales). Definimos la correccion exacta de los factores de Euler omitidos

$$E_{k,\psi}^V(N)=\sum_{\substack{p\mid N\\p\nmid\operatorname{cond}(\psi^*)}}\sum_{j\ge1}\log p\,\psi^*(p)^j V(p^{jk}/N).$$

Para k fijo, E=O_{V,k}(log(2N)), pues por cada p el numero de j admitidos por el soporte fijo es acotado y sum_{p|N} log p<=log N.

Mellin inversion, inicialmente en Re s=2, aplicada a V((m/N^{1/k})^k), y el desplazamiento a Re s=-1/2 dan

$$\begin{aligned}
\sum_m\Lambda(m)\psi(m)V(m^k/N)={}&\frac{\delta_\psi}{k}N^{1/k}\widetilde V(1/k)\\
&-\frac1k\sum_{\rho_{\psi^*}}N^{\rho_{\psi^*}/k}\widetilde V(\rho_{\psi^*}/k)\\
&-\frac{m_0(\psi^*)}{k}\widetilde V(0)-E_{k,\psi}^V(N)\\
&+O_{V,k}(N^{-1/(2k)}\log(2N)).
\end{aligned}\tag{50.4}$$

Se incluye multiplicidad en todos los ceros. El polo de -L'/L en s=1 tiene residuo 1 para zeta; los ceros tienen residuo negativo. El unico cero trivial cruzado es s=0 si es par primitivo no principal. La transformada Mellin es entera y decrece mas rapido que cualquier potencia vertical en franjas fijas, por integracion por partes. La ecuacion funcional de L primitiva y la serie absolutamente convergente en Re s=3/2 dan |L'/L(-1/2+it)|=O(log(2N(2+|t|))). Ello justifica el error uniforme del contorno final; los horizontales se toman en alturas que evitan los ceros. El conteo local clasico de ceros O(log(2N(2+T))) por intervalo de longitud uno y el decaimiento Mellin garantizan la convergencia absoluta de la suma de ceros. No se requiere GRH para (50.4), pero si para las escalas siguientes.

Bajo GRH, con u=log N, ponemos

$$Z_\chi^W(u)=\sum_{\rho_{\chi^*}}\widetilde W(\rho_{\chi^*})e^{i\gamma_{\chi^*}u},\qquad
Y_\psi^V(u)=\frac12\sum_{\rho_{\psi^*}}\widetilde V(\rho_{\psi^*}/2)e^{i\gamma_{\psi^*}u/2}.$$

Para los caracteres impares, k=1 tiene delta=m0=0. k=2 es par y puede ser principal. Por (50.4):

$$A_\chi^W=-\sqrt N Z_\chi^W+R_{1,\chi},\quad R_{1,\chi}=O_W(\log(2N)),$$
$$B_\chi^V=-N^{1/4}Y_{\chi^2}^V+P_\chi+R_{2,\chi},\quad P_\chi=\frac12\delta_{\chi^2}\sqrt N\widetilde V(1/2),\quad R_{2,\chi}=O_V(\log(2N)).\tag{50.5}$$

Los ceros de chi^2 no se identifican con los de chi; el factor 1/2 viene del cambio de variable Mellin en el peso de los cuadrados. Esta es una segunda aparicion directa de gamma_{chi^2}/2, ademas de los posibles polos de la serie singular torcida del capitulo 47. Las amplitudes de ambas apariciones son distintas. En particular no se presupone una cancelacion entre ellas.

## 50.3. Teorema de correlacion cruzada bajo GRH

Con las definiciones anteriores, uniformemente sobre todos los N pares suficientemente grandes,

$$\boxed{\left|\langle Z^W,Y_{\chi^2}^V\rangle_-\right|\ll_{W,V}N^{-1/4}\log^2(2N).}\tag{50.6}$$

**Prueba.** Por (50.1), |<A^W,B^V>_-|=O_{W,V}(sqrt(N) log^2(2N)). Sustituimos A-R1=-sqrt(N) Z y B-P-R2=-N^{1/4}Y. Los terminos con R1 o R2 se acotan por Cauchy con ||A||_-=O(sqrt(N log N)), ||B||_-=O(N^{1/4} sqrt(log N)), ||Rj||_-=O(log N). El termino P no se estima como un error uniforme de tamano sqrt(N): solo vive en los caracteres cuadraticos, cuyo numero d_N<=2^{omega(N)+1}; por las cotas usuales del divisor y phi, d_N/phi(N)=O(N^{-3/4}) (usar epsilon=1/4). Ademas A_chi=O_W(sqrt(N)log(2N)) uniformemente, por (50.4) y el conteo local de ceros bajo GRH. Asi |<A,P>_-|=O(N^{1/4}log N), |<R1,P>_-|=O(N^{-1/4}log N). Todos los errores son O(sqrt(N)log^2(2N)); dividir por N^{3/4} concluye. QED.

En los modulos cuadrados aparecen diferencias gamma-gamma' de ceros de una misma funcion L, o, equivalentemente, sumas de ordenadas del caracter y de su conjugado; para pesos reales la conjugacion relaciona ambos espectros. En el producto mixto aparecen gamma_chi-gamma_{chi^2}/2. No confundir estas frecuencias con correlaciones locales de separaciones normalizadas de Montgomery.

Esta estimacion es sobre una correlacion mixta especifica, promediada sobre caracteres impares de UN modulo N que crece. No equivale a una nueva ley general de Montgomery. El termino mixto de la energia sin normalizar se reduce desde su escala nominal N^{3/4} a O(sqrt(N)log^2 N), porque la interseccion aritmetica involucra cuadrados. En particular no puede producir una cancelacion lineal de Goldbach.

## 50.4. El segundo momento del espectro reescalado

Definir

$$J_V=\int_0^\infty V(x^2)^2dx,\quad K_V=\int_0^\infty V(x^2)^2\log x\,dx.$$

Bajo GRH,

$$\boxed{\|Y_{\chi^2}^V(\log N)\|_-^2=\frac12J_V\log N+K_V+O_V(N^{-1/4}\log^3(2N)).}\tag{50.7}$$

**Prueba.** En (50.5), la norma cuadrada de P es O(N^{1/4}), su producto con B es O(N^{1/4}) por B_chi=O(sqrt N), y los productos con R2 se acotan mediante Cauchy y la pequena fraccion de caracteres cuadraticos. Por tanto sqrt(N)||Y||_-^2=||B||_-^2+O_V(N^{1/4}log^{3/2}(2N)+log^2(2N)). Usar ||B||^2=D_b-G_b y (50.3), tau(N)=O(N^{1/4}). Para D_b=sum_{(m,N)=1}Lambda(m)^2 V(m^2/N)^2, retirar las potencias p^j, j>=2, entre m<=sqrt N cuesta O(N^{1/4}log^2 N) (su cantidad es O(N^{1/4})). Retirar los primos divisores de N cuesta O(log^2 N). La estimacion de RH theta(x)=x+O(sqrt x log^2(2x)) y sumacion parcial con log x V(x^2/N)^2 dan

$$D_b=\sqrt N\left(\tfrac12 J_V\log N+K_V\right)+O_V(N^{1/4}\log^3(2N)).$$

Dividir por sqrt N. QED. El crecimiento del momento reescalado se conoce sin conjetura de parejas de primos; su residuo cuadrado-cuadrado solo cuenta sumas de cuadrados. La estimacion no controla el momento original ||Z||^2 al orden constante requerido por Goldbach.
