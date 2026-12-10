# 16. Contribución modular explícita y cota del residuo reflejado

Ronda 07. Se conserva la construcción continua puntual de los capítulos 13–14. En vez de postular independencia de las fases, se extrae una contribución determinista causada por la distribución de primos en residuos reducidos. El módulo q permanece **fijo**. Para q=2 no se requiere GRH de Dirichlet; RH basta para la relación espectral. Para q arbitrario fijo se utiliza GRH en la estimación explícita de la suma en progresiones (una versión o(N) también se obtiene por el PNT clásico en progresiones fijas).

## L22. Peso exacto de solapamiento y su límite

Para un centro entero m>=2 defina $K_N(x;m)=(m/x)^{-1/2}g(\log(m/x))$ cuando x>0. Sea

$$d_N(m)=\int_0^N W(x/N)K_N(x;m)K_N(N-x;N-m)dx\qquad(2\le m\le N-2).$$

La disjunción de los soportes demostrada en capítulo 13 da la identidad exacta

$$R_c(N)=\sum_{m=2}^{N-2}\Lambda(m)\Lambda(N-m)d_N(m).\tag{16.1}$$

Se demuestra que $d_N(m)=d(m/N)+O_W(k^{-1/2}+N^{-1})$ uniformemente, con

$$d(t)=W(t)\left(\frac{\min(t,1-t)}8-\frac{\min(t,1-t)^2}{24\max(t,1-t)}\right)\quad (0<t<1),$$

extendida por cero fuera del soporte de W. En particular, d es simétrica, no negativa y de variación acotada.

**Prueba.** Como en L17, $\|f-1_{[-a,a]}\|_1\le2a/\sqrt{3k}$. Con $0\le f,1_{[-a,a]}\le1$, la desigualdad de convolución L1-Linf da $\|f*f-1_{[-a,a]}*1_{[-a,a]}\|_\infty\ll a/\sqrt k$. Además $\int f²=2a+O(a/\sqrt k)$ y está acotada inferiormente por a. Por ello

$$g(u)=(1-|u|/(2a))_++O(k^{-1/2})$$

uniformemente, donde 2a=1/(8N) y z_+=max(z,0). En el solapamiento escribimos x=m+y. Si contribuye W o W(m/N), m/N pertenece a un compacto fijo dentro de (0,1), salvo los casos con ambos términos cero; los dos soportes en la zona pertinente exigen |y|<=e^Delta/4. Entonces $\log(m/(m+y))=-y/m+O(N^{-2})$, y $\log((N-m)/(N-m-y))=y/(N-m)+O(N^{-2})$. Las amplitudes multiplicativas son $1+O(N^{-1})$ y W(x/N)=W(m/N)+O_W(N^-1). La función triangular es 8N-Lipschitz. Así se pueden sustituir las dos ventanas por $(1-8|y|/t)_+$ y $(1-8|y|/(1-t))_+$, con un error uniforme O(k^-1/2+N^-1). La integral se limita a un intervalo de longitud O(1), tanto antes como después de la sustitución. Fuera del compacto ambos términos se anulan. Para $0<a_0\le b_0$, la integral del producto de dos triángulos de radios a_0,b_0 es

$$2\int_0^{a_0}(1-y/a_0)(1-y/b_0)dy=a_0-a_0²/(3b_0).$$

Tomando a_0=min(t,1-t)/8, b_0=max(t,1-t)/8 se obtiene d. QED.

La constante positiva resultante, independiente de N, es

$$\boxed{D=\int_0^1d(t)dt=\frac{9989}{6480}-\frac{32}{3}\log2+\frac{16}{3}\log3\approx0.00720795926951407.}\tag{16.2}$$

Se calcula integrando sobre [1/3,1/2] y duplicando por simetría; allí d(t)=W(t)(t/8-t²/[24(1-t)]). Las constantes D y J/64 son distintas: D mide el solapamiento de dos ventanas centradas exactamente en enteros, mientras J/64 corresponde al producto de las masas continuas.

## L23. Separar la contribución local de las progresiones

Sea q un entero par fijo, b_q=q/phi(q), y

$$Q_{q,N}(x)=b_q\sum_{m\ge2,\ (m,q)=1}K_N(x;m),\qquad E_{q,N}(x)=P_N(x)-Q_{q,N}(x).$$

Denote $C_q^c(N)=\int_0^N W(x/N)E_{q,N}(x)E_{q,N}(N-x)dx$. Esta es una nueva covarianza continua, no C_{q,W} de capítulo 5. Definimos $\mathfrak S_q(N)=b_q²|\mathcal A_q(N)|/q$ con las clases admisibles de capítulo 10; para q=2 y N par vale exactamente 2.

Por disjunción de los soportes,

$$\int W Q_{q,N}(x)Q_{q,N}(N-x)dx=b_q²\sum_{m\bmod q\in\mathcal A_q(N)}d_N(m).$$

El rango de m es [2,N-2], y fuera del centro los términos son cero. Usando L22, la variación acotada de d y una suma de Riemann de paso q/N, se obtiene

$$\int W Q_{q,N}(x)Q_{q,N}(N-x)dx=N\mathfrak S_q(N)D+O_{q,W}(N/\sqrt{\log N}).\tag{16.3}$$

La constante en O depende de q, que no crece con N. La integral cruzada vale $b_q\sum_{(N-m,q)=1}\Lambda(m)d_N(m)$ por la misma identidad. Los m no coprimos con q que contribuyen son potencias de los primos que dividen q; su masa de Mangoldt es O_q(log N). Para los m coprimos, la condición es exactamente m mod q en A_q(N). Reemplazar d_N por d cuesta $O_{q,W}(N/\sqrt{\log N})$, por $\psi(N)=O(N)$ y k~log N. La sumación parcial en cada clase reducida, usando $\psi(x;q,a)=x/\varphi(q)+O_q(\sqrt{x}\log²(2x))$ bajo GRH (o RH para q=2, restando las potencias de 2), da

$$\int W P_N(x)Q_{q,N}(N-x)dx=N\mathfrak S_q(N)D+O_{q,W}(N/\sqrt{\log N}+\sqrt N\log²N).\tag{16.4}$$

La otra integral cruzada es igual por simetría. Desarrollando la definición de C_q^c y usando (16.3)–(16.4) resulta

$$\boxed{R_c(N)=N\mathfrak S_q(N)D+C_q^c(N)+O_{q,W}(N/\sqrt{\log N}).}\tag{16.5}$$

Con RH, (13.5), (14.3), (15.4) y $\beta_N=1/8+O(1/\sqrt{\log N})$ dan entonces

$$\boxed{F_N^{\rm crit}=\left(\mathfrak S_q(N)D-J/64\right)N+C_q^c(N)+O_{q,W}(N/\sqrt{\log N}).}\tag{16.6}$$

Para q=2, el término determinista de F_N^crit es $(2D-J/64)N\approx0.0137324970222733N$. Se obtiene sin suponer Goldbach. No se afirma que la totalidad de F_N^crit tenga signo positivo: $C_q^c$ puede cancelar ese término. Para q fijo primorial y N par, $\mathfrak S_q(N)\ge2C_{\rm tw}$ por el producto de factores locales, pero no se permite hacer crecer q sin justificar las constantes y el PNT uniforme.

## P9. Objetivo residual y límite exacto de la mejora

En q=2, el objetivo O6 para la banda crítica se seguiría, con margen en el error o(N), de cualquier desigualdad

$$C_2^c(N)\ge-(2D-c)N,\qquad c>J/128.$$

Para probar solamente la positividad de Goldbach eventual por (16.5) y (13.4), basta cualquier c>0 fijo. La cota que realmente podemos deducir de la positividad no estricta de P_N es $C_2^c(N)\ge-2DN-O_W(N/\sqrt{\log N})$. Sustituirla en (16.6) reproduce la cota límite $F_N^{\rm crit}\ge-JN/64-o(N)$, exactamente como debe ocurrir. No hay ganancia lineal todavía. La separación modular identifica la magnitud y signo de la contribución determinista, no elimina la covarianza residual.

La matriz de reflexión sobre funciones reales no es positiva semidefinida: si E(N-x)=-E(x), entonces la correlación es -||E||_W². Incluso para nuestras ventanas, Cauchy–Schwarz por sí solo da $C_q^c\ge-O_q(N\log N)$, más débil que la no negatividad aritmética. La información de paridad y la energía espectral deben combinarse con una cancelación direccional adicional; no basta aplicar Wick o positividad del núcleo de diferencias de Montgomery a esta forma de reflexión.

## L24. Cota inferior media con constante explícita (no puntual)

Como comprobación matemática independiente de la constante modular, se puede evaluar el promedio de F_N^crit sobre un intervalo diádico. Bajo RH,

$$\boxed{\frac{\sum_{X\le N\le2X,\ 2\mid N}F_N^{\rm crit}}{\sum_{X\le N\le2X,\ 2\mid N}N}=2D-J/64+o(1).}\tag{16.7}$$

**Prueba.** En (16.1), reemplace d_N(m) por d(m/N) uniformemente. El error total al sumar en N es $O(X²/\sqrt{\log X})$, pues $\sum_{m,n\le2X}\Lambda(m)\Lambda(n)=O(X²)$. La paridad de N exige que ambos m,n sean impares o ambos pares; los pares con Mangoldt no nulo son potencias de 2 y el total de sus pesos productos es $O(\log²X)$. El PNT implica que la medida

$$\mu_X=\frac1X\sum_{m\le2X,\ m\text{ impar}}\Lambda(m)\delta_{m/X}$$

converge débilmente a Lebesgue en [0,2]. Se comprueba primero sobre intervalos por el PNT (retirando las potencias de 2), y se extiende a funciones continuas por aproximación de funciones escalonadas; sus masas están acotadas. Por la misma aproximación en rectángulos, $\mu_X\otimes\mu_X$ converge a Lebesgue bidimensional. El integrando $1_{1\le u+v\le2}d(u/(u+v))$ es acotado y continuo salvo en las dos rectas frontera de medida de Lebesgue cero, de modo que su integral también converge. El cambio $s=u+v,\ t=u/(u+v)$ tiene jacobiano s y da

$$\lim_{X\to\infty}\frac1{X²}\sum_{X\le N\le2X,\ 2\mid N}R_c(N)=\int_1^2s\,ds\int_0^1d(t)dt=3D/2.$$

Por otra parte $\sum_{X\le N\le2X,\ 2\mid N}N\sim 3X²/4$. La relación $F_N^{\rm crit}=R_c(N)-JN/64+o(N)$ es uniforme bajo RH por los capítulos 13–15, así que al dividir se obtiene (16.7). No se requiere MC ni GRH de Dirichlet para el corte RH de P8. QED.

En particular, el promedio ponderado de F_N^crit/N es estrictamente positivo para X suficientemente grande y el de C_2^c(N)/N tiende a cero. Esto no excluye ni siquiera una sucesión dispersa de excepciones puntuales. La constante de (16.7) no debe sustituirse por una cota inferior para cada N. El resultado de promedio es elemental una vez establecida la identidad de solapamiento; no se reivindica como un nuevo resultado clásico sobre Goldbach.
