# 14. Reducción final de esta ronda: una suma de cosenos de ceros positivos

Ronda 06. Bajo RH. Se parte de V_N del capítulo 13, no de una aproximación no justificada a U_N. El resultado siguiente retira todo el bloque de signos opuestos, las frecuencias bajas, las parejas cercanas y las integrales oscilatorias de la formulación alternativa.

## L18. Fase estacionaria uniforme para dos alturas positivas

Sea gamma,eta>0, S=gamma+eta, tau=gamma/S. Para S>=2,

$$\mathcal I_0(\gamma,\eta)=\sqrt{\frac{2\pi}{S}}\,W(\tau)\tau(1-\tau)\exp\{i[\gamma\log\tau+\eta\log(1-\tau)-\pi/4]\}+O_W(S^{-3/2}\log(2S)).\tag{14.1}$$

La constante es uniforme para 0<tau<1. Se incluye el caso en que el punto estacionario cruza los extremos del soporte de W. Esta uniformidad es importante al sumar sobre todas las parejas.

**Prueba.** Sea $f_\tau(t)=\tau\log t+(1-\tau)\log(1-t)$, y $A(t)=W(t)\sqrt{t(1-t)}$. Si tau no pertenece a [1/4,3/4], entonces $|f_\tau'(t)|=|\tau-t|/[t(1-t)]\gg1$ en [1/3,2/3], y dos integraciones por partes dan O(S^-2); W(tau)=0. Para tau en [1/4,3/4], trabajamos en t∈[1/5,4/5], donde f'' es negativa y está acotada lejos de cero uniformemente, y las derivadas necesarias están uniformemente acotadas. El único punto estacionario es t=tau. Haga el cambio exacto

$$z=(t-\tau)\sqrt{2\int_0^1(1-v)(-f_\tau''(\tau+v(t-\tau)))\,dv}.$$

Se tiene $f_\tau(t)=f_\tau(\tau)-z^2/2$. El cambio es un difeomorfismo creciente, con derivada positiva uniformemente acotada lejos de cero. Fuera de t=tau esto sigue de $zz'=-f_\tau'(t)$ y de la fuerte concavidad; en t=tau, $z'=\sqrt{-f_\tau''(\tau)}$. Las derivadas del cambio y las necesarias de su inversa son uniformes, por las cotas en el compacto y la fórmula integral.

La amplitud transformada $a_\tau(z)=A(t(z))dt/dz$, extendida por cero, es C^1, de soporte acotado uniformemente y suave por tramos. Su segunda derivada tiene variación total uniformemente acotada: hay dos extremos del soporte con saltos finitos de la segunda derivada, y en el interior las derivadas hasta orden tres están acotadas. En particular la tercera derivada en sentido de distribuciones es una medida finita de norma uniforme. Con la convención $\widehat a(\xi)=\int a(z)e^{-i\xi z}dz$ se sigue que

$$|\widehat a_\tau(\xi)|\ll_W (1+|\xi|)^{-3}.$$

La integral de Fresnel por inversión de Fourier (justificada primero con un factor gaussiano amortiguador y luego por convergencia dominada, pues la transformada es integrable) es

$$\int a_\tau(z)e^{-iSz^2/2}dz=\sqrt{2\pi/S}e^{-i\pi/4}\frac1{2\pi}\int \widehat a_\tau(\xi)e^{i\xi^2/(2S)}d\xi.$$

Sustituir la última exponencial por 1 cuesta, antes del factor S^-1/2,

$$\ll_W\int_{\mathbb R}(1+|\xi|)^{-3}\min(2,\xi^2/(2S))d\xi\ll_W S^{-1}\log(2S),$$

al dividir en |xi|<=sqrt(S) y su complemento. Por inversión de Fourier, el término principal es $a_\tau(0)=A(\tau)/\sqrt{-f_\tau''(\tau)}=W(\tau)\tau(1-\tau)$. Al restaurar la fase $S f_\tau(\tau)$ se obtiene (14.1). QED.

Este argumento evita aplicar un desarrollo no uniforme cerca del borde de soporte. El signo de Fresnel -pi/4 corresponde a un máximo (segunda derivada negativa); el caso gamma,eta negativos es el conjugado, con +pi/4. No se aplica esta fórmula de orden dos a los pares de signo contrario.

## L19. Suma explícita de cosenos y control de todos los términos omitidos

Mantenga Y y D_s de capítulo 12. Para las alturas positivas de zeta, defina

$$\begin{aligned}
F_N=2N^2\sqrt{2\pi}\!\sum_{\substack{Y<\gamma,\eta\le T\\1/2\le\gamma/\eta\le2\\|\gamma-\eta|>D_s}}&\frac{h(\gamma)h(\eta)W(\gamma/(\gamma+\eta))\gamma\eta}{(\gamma+\eta)^{5/2}}\\
&\times\cos\left[\gamma\log\frac{N\gamma}{\gamma+\eta}+\eta\log\frac{N\eta}{\gamma+\eta}-\frac\pi4\right].
\end{aligned}\tag{14.2}$$

Se suman parejas ordenadas, con multiplicidad; el factor 2 reúne las dos parejas conjugadas de signo común, no corrige el orden de gamma y eta. Los argumentos de coseno son reales bajo RH. Las amplitudes son no negativas. Se obtiene

$$\boxed{V_N=F_N+O_W(\mathcal R(N)),\qquad\mathcal R(N)=\frac{N}{(\log N)^{3/2}}+\sqrt N(\log N)^{14}+(\log N)^{31}=o(N).}\tag{14.3}$$

**Prueba, por bloques disjuntos.** (i) El espectro bajo se elimina por L11 en su versión continua y (13.3), usando la reflexión isométrica: O(N/log^{3/2}N). (ii) Para signos opuestos altos y ell=0, phi' tiene módulo >=Y; la estimación de L14 es válida y da como máximo O(log^{31}N) al sumar (se usa aquí solo un modo). (iii) La banda $|\gamma-\eta|\le D_s$ con signos iguales se elimina por L13, usando únicamente ell=0; la cota de L13 con todos los modos también sirve: O(N/log²N). (iv) Para el resto de signos iguales, aplicar (14.1), y su conjugada cuando los dos signos son negativos. El error total está acotado por $N^2(\sum h)^2 O(Y^{-3/2}\log(2T))=O(\sqrt N\log^{14}N)$. Cuando $\gamma/\eta$ queda fuera de [1/2,2], W(tau)=0 y solo hay error. Finalmente, $\tau(1-\tau)=\gamma\eta/S^2$, y $N^{iS}$ transforma la fase de (14.1) en la de (14.2). QED.

El error de (14.3) es sublineal asintóticamente, no necesariamente pequeño para alturas computables actuales. No se ha hecho efectivo el umbral.

## P7. Cota inferior suficiente y cota inferior actualmente demostrada

J=124/2835. De (13.5)–(13.7) y L19,

$$G(N)\ge F_N+\frac{J}{64}N-O_W(\mathcal R(N)+\sqrt N\log^2N).\tag{14.4}$$

El objetivo O6 de la nueva ruta es

$$\boxed{F_N\ge -\frac{J}{128}N=-\frac{31}{90720}N\quad\text{uniformemente para pares grandes}.}\tag{O6}$$

Si O6 se demostrara, (14.4) daría $G(N)\ge JN/128-o(N)>0$ bajo RH. Esta vía no requiere una hipótesis adicional de GRH, correlación de Montgomery ni cocientes para sus reducciones. Sin embargo, esas reducciones no establecen O6. Se conserva O5 como problema separado.

La cota inferior realmente demostrada para F_N por (13.7), L17 y L19 es

$$\boxed{F_N\ge -\left(\frac{J}{64}+o(1)\right)N=-\left(\frac{31}{45360}+o(1)\right)N.}\tag{14.5}$$

Esta cota permite que el término determinista se cancele por completo. Para completar la ruta basta recuperar un margen positivo fijo, por ejemplo la mitad de J/64. Cualquier $F_N\ge -(J/64-c)N$ con c>0 fijo sería suficiente; el valor de c de O6 es una elección del proyecto, no una constante necesaria para Goldbach. También bastaría una cota de la forma $R_c(N)>$ error por potencias primas con margen apropiado, aunque no sea lineal. No se afirma equivalencia de O6 con la conjetura fuerte sin pesos.

## Frontera: dónde habría que obtener cancelación nueva

La fase de (14.2) es $\Theta_N(\gamma,\eta)=\gamma\log(N\gamma/S)+\eta\log(N\eta/S)-\pi/4$. Se verifica directamente

$$\partial_\gamma\Theta_N=\log(N\gamma/S),\qquad \partial_\eta\Theta_N=\log(N\eta/S),$$
$$\partial_{\gamma\eta}^2\Theta_N=-1/S,\qquad\partial_{\gamma\gamma}^2\Theta_N=\eta/(\gamma S).$$

En coordenadas S=gamma+eta, tau=gamma/S, la fase es $S[\log N+\tau\log\tau+(1-\tau)\log(1-\tau)]-\pi/4$. Por tanto no es una función de las diferencias normalizadas que aparecen en la correlación local de Montgomery. El bloque de parejas cercanas ya es sublineal en esta normalización. Esto **no** demuestra que Montgomery fuerte sea lógicamente insuficiente: una consecuencia no trivial de esa hipótesis podría aún controlar las parejas restantes. Lo que sí se descarta es sumar exclusivamente la banda local y considerarla toda la contribución. El cálculo de derivadas apunta a estimaciones de sumas bilineales de ceros con una fase no separable, con parámetros de escala N, y no a otra localización abstracta de los ceros.

Con solo el conteo de ceros y la cota estacionaria absoluta, el límite superior del módulo de la suma es $O(N^2\log^4N\,Y^{-1/2})=O(N^{3/2}\log^7N)$, demasiado grande. La cota inferior (14.5) usa la información aritmética de los soportes y es mucho más fuerte, pero pierde exactamente el margen que necesitamos. La próxima tarea es obtener una mejora estricta sobre (14.5) sin presuponer una correlación aditiva positiva. No se ha auditado la originalidad de (14.1)–(14.5) en la literatura ni se ha obtenido certificación formal independiente. La novedad que se reclama es solamente el avance dentro de este repositorio.
