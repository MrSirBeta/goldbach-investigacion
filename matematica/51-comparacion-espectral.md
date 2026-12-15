# 51. Una comparacion espectral de dos escalas para Goldbach puntual

Ronda 20. Usar las definiciones y normas del capitulo 50. W es suave, no negativa, simetrica, con soporte compacto en (0,1) y no nula. G_W(N) cuenta pares ordenados de primos con pesos log p log r W(p/N)W(r/N), restringidos a unidades modulo N. Si N=2p con p primo, Goldbach ya es cierta; en los demas N esta restriccion no elimina ninguna pareja de primos. G_W>0 implica Goldbach sin condiciones adicionales. Todos los errores asintoticos del teorema son bajo GRH.

## 51.1. Emparejar exactamente las dos contribuciones diagonales

Definir

$$I_0=\int_0^1 W(t)^2dt>0,\quad I_1=\int_0^1 W(t)^2\log t\,dt.$$

Por la identidad (50.1), la formula (50.5) y Cauchy solo para los errores auxiliares,

$$\|Z_\chi^W\|_-^2=\frac{D_{a_W}-G_{a_W}}N+O_W(N^{-1/2}\log^{3/2}(2N)).$$

La misma estimacion de RH para theta y sumacion parcial que en (50.7), ahora en escala N, da D_a=N(I_0 log N+I_1)+O_W(sqrt(N)log^3(2N)). Eliminar potencias de primos de G_a cuesta O_W(sqrt(N)log^2(2N)), por su cantidad. Asi

$$\frac{G_W(N)}N=I_0\log N+I_1-\|Z_\chi^W(\log N)\|_-^2+O_W(N^{-1/2}\log^3(2N)).\tag{51.1}$$

Esta es una version suave de la identidad de caracteres impares ya utilizada en la literatura. El problema esta en la diferencia a orden constante entre dos terminos de orden log N.

La nueva eleccion del peso en el espectro de los cuadrados es

$$\boxed{U(t)=2t^{1/4}W(t).}$$

Es suave y no negativa con soporte compacto en (0,1); no es necesario que U sea simetrica. Por el cambio t=x^2,

$$\frac12J_U=\frac14\int_0^1 U(t)^2t^{-1/2}dt=I_0,$$
$$K_U=\frac14\int_0^1 U(t)^2t^{-1/2}\log t\,dt=I_1.\tag{51.2}$$

Aplicamos (50.7) con V=U y restamos (51.1). Obtenemos el siguiente criterio espectral comparativo, cuya demostracion queda reducida a las identidades y estimaciones anteriores:

$$\boxed{\frac{G_W(N)}N=\|Y_{\chi^2}^U(\log N)\|_-^2-\|Z_\chi^W(\log N)\|_-^2+O_W(N^{-1/4}\log^3(2N)).}\tag{51.3}$$

Los dos terminos principales de las energias de referencia se emparejan exactamente (el de log N y el constante). El espectro reescalado de los caracteres cuadrados es una referencia positiva explicita para el espectro impar original. La diferencia en (51.3) se evalua en el modulo N, no como promedio sobre distintos objetivos N. Es una reformulacion bajo GRH, no una prueba de la desigualdad de energias.

## 51.2. Objetivo O20

Sea Delta_W(N)=||Y_{chi^2}^U(log N)||_-^2-||Z_chi^W(log N)||_-^2. Seria suficiente probar cualquiera de:

- Delta_W(N)>=c I_0 S(N) para todo N par suficientemente grande, con c>0 fijo;
- Delta_W(N)>=N^{-1/4+delta}, para algun 0<delta<1/4 fijo y todo N par suficientemente grande.

En ambos casos (51.3) implica G_W(N)>0 eventualmente. La prediccion de Hardy-Littlewood ponderada seria Delta_W(N)=I_0 S(N)+o(1), con S(N)>=2C2, pero no se ha demostrado. El error de (51.3) es N^{-1/4} log^3 normalizado, que es mayor que N^{-1/2} log^3 de (51.1); la ventaja no es mejorar el error sino una referencia enteramente espectral, con el logaritmo y la constante calibrados mediante un cambio de peso. No se debe presentar como mejora de la cota puntual global ni como solucion de O19. Tampoco establece la envolvente fuerte O17. Las constantes efectivas y la verificacion de un intervalo restante no se han obtenido.

## 51.3. Variante exacta con retirada de cuadrados y correcciones explicitas

Para W, sea f=a_W-b_W, que tiene exactamente los pesos Lambda en potencias impares de primos (incluye p, p^3, p^5...). Eliminar las potencias impares >=3 de su reflexion cuesta O_W(N^{1/3}log^2(2N)). La formula (50.4) proporciona para F_chi=A_chi-B_chi, chi impar,

$$F_\chi=S_\chi+O_W(N^{-1/4}\log(2N)),$$
$$\begin{aligned}S_\chi={}&-\sqrt N Z_\chi^W-\tfrac12\delta_{\chi^2}\sqrt N\widetilde W(1/2)+N^{1/4}Y_{\chi^2}^W\\
&+\tfrac12m_0((\chi^2)^*)\widetilde W(0)-E_{1,\chi}^W(N)+E_{2,\chi^2}^W(N).
\end{aligned}$$

Aqui se mantienen explicitamente los factores de Euler omitidos y el cero trivial en s=0, en vez de absorberlos prematuramente en un error de tamano log N. Como ||F||_-=O(sqrt(N log N)), la diferencia de energias es O(N^{1/4}log^{3/2}N). Con (50.1):

$$\boxed{G_W(N)=D_f-\|S\|_-^2+O_W(N^{1/3}\log^2(2N)).}\tag{51.4}$$

D_f=sum f(n)^2 se mantiene exacta, no se reemplaza por su asintotica (hacerlo reintroduciria un error al menos de escala sqrt N). Basta D_f-||S||_-^2>=N^{1/3+delta} para cualquier delta>0 fijo menor que 2/3. Este criterio O21 conserva el segundo espectro en la expresion cuadratica y usa un error de transferencia menor, no una mejora de la diferencia desconocida. Los pesos del conteo son fijos. Las correcciones son calculables para cada N, pero no se dispone de una cota inferior uniforme para D_f-||S||_-^2.

## 51.4. Relacion con la ruta de Mellin de la serie singular

En 47 aparecian posibles polos de 1/L(2s,chi^2). En 50 aparece la misma familia de ceros reescalada mediante la transformada de pesos de cuadrados. En 51 esa familia forma la referencia del deficit espectral. Los coeficientes de polos de 47 y las amplitudes Y no coinciden: los primeros incluyen cocientes de funciones L y posibles derivadas en ceros, los segundos incluyen la transformada Mellin del peso. No inferir cancelacion directa. El resultado matematico que si se ha probado es (50.6), el segundo momento (50.7) y la identidad aproximada (51.3). Para convertir la comparacion en una demostracion se necesita una desigualdad entre las dos energias, no solo conocer sus terminos logaritmicos.
