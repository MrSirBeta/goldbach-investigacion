# 35. Control oscilatorio discreto y límites de las estimaciones absolutas

Ronda 15, ciclos 126–130. Se mantiene la retirada de la máscara (L69) y la separación (L73). El objetivo de estas pruebas es decidir si las derivadas de fase y las cotas de una sola función L pueden cerrar O14. Se obtiene una estimación individual con ahorro, pero la respuesta para la suma global sigue siendo negativa con las herramientas empleadas.

## L74. Separación de módulos y una condición de no degeneración uniforme

Para desplazamientos z,z' en el soporte de g, x=N-u(t-z), y=N-v(t-z'), ambos comparables a N en el solapamiento. Sea a=u/x, b=v/y y Φ=γ log x−η log y. Tenemos a,b~1/L y, exactamente,

$$a-b=\frac{N(u-v)+uv(z'-z)}{xy}.$$

Con |u-v|>D=floor(S N^(-1/10)), el término de desplazamiento O(S²) es despreciable frente a N|u-v|, pues $D/(S^2/N)\asymp L N^{-1/10}\gg N^{1/10}$. Por tanto, con $\Delta=|u-v|/S$,

$$|a-b|\asymp\Delta/L,\qquad \Delta\gg N^{-1/10}.\tag{35.1}$$

No es legítimo suprimir z,z' antes de verificar este margen. En módulos cercanos la misma separación podría fallar.

Las derivadas exactas son

$$\Phi'=-\gamma a+\eta b,\quad \Phi''=-\gamma a^2+\eta b^2,\quad \Phi'''=-2\gamma a^3+2\eta b^3.$$

Se verifican las dos identidades

$$\Phi'''-2b\Phi''=-2\gamma a^2(a-b),\qquad \Phi'''-2a\Phi''=2\eta b^2(b-a).\tag{35.2}$$

Elija H=max(|γ|,|η|)>0. Usando la identidad correspondiente a la ordenada de módulo H, (35.1) implica

$$\boxed{L^2|\Phi''|+L^3|\Phi'''|\gg H\Delta.}\tag{35.3}$$

Esto también vale para Φ−2πmt, pues sus derivadas de orden >=2 no cambian. No afirma que no haya puntos estacionarios ni que los signos opuestos excluyan alias. Si H=0 la fase es constante y no se aplica (35.3).

## L75. Cota individual de suma exponencial discreta

Para H>=1 y H<=C L log² N, use (35.3) para particionar cualquier intervalo de solapamiento en piezas donde o bien |Φ''|>=c HΔ/L² o bien |Φ'''|>=c HΔ/L³ (c fijo). En cada pieza se subdivide en niveles diádicos hasta la cota superior O(H/L^k), y por signo. Hay O(log N) niveles, ya que Δ>>N^(-1/10). Cada nivel tiene O(1) componentes: las ecuaciones para Φ^(k)=±c' son racionales con denominadores x^k y y^k positivos, y al multiplicar se obtiene un polinomio de grado <=2k. Las ecuaciones idénticamente constantes no introducen nuevos cortes. La misma partición vale para subintervalos de suma parcial.

Por las pruebas discretas de segunda y tercera derivada de Van der Corput (véase Noam Elkies, notas Math 259, desigualdades II y III; se aplican a Φ/(2π)), si |Φ''|~λ entonces la suma sobre una pieza de longitud <=L es O(L sqrt λ + λ^(-1/2)), y si |Φ'''|~λ, O(L λ^(1/6)+sqrt L λ^(-1/6)). En la primera situación use λ<=C H/L² y λ>=c HΔ/L²; en la segunda λ<=C H/L³ y λ>=c HΔ/L³. Sumando las piezas,

$$\left|\sum_{t\in J\cap\mathbb Z}e^{i\Phi(t)}\right|\ll \log(2N)\left[\sqrt H+\frac L{\sqrt{H\Delta}}+\sqrt L\,H^{1/6}+\frac L{(H\Delta)^{1/6}}\right].\tag{35.4}$$

Se puede tomar el mínimo con O(L). La cota es uniforme incluso si una derivada de primer orden coincide con un múltiplo de 2π; no se utiliza una integral continua como sustituto de la suma discreta. En el caso de intervalos muy cortos se conserva la cota con L como mayorante.

La amplitud $w_u(t)w_v(t)/\sqrt{xy}$ tiene norma sup y variación O_W(1/N) por L25 y monotonía de x,y. Aplique sumación parcial, y después integre contra u v g(z)g(z'). Para el núcleo exacto sin máscara:

$$\boxed{\left|\sum_{t\in I_L} w_u(t)w_v(t)K_{u,t}(1/2+i\gamma)\overline{K_{v,t}(1/2+i\eta)}\right|\ll_{W,g}\frac{uv}{N}\min\{L,\;\text{lado derecho de (35.4) sin constante}\}.}\tag{35.5}$$

La fórmula de K es una integral sobre z,z' fijos; no se requiere diferenciar el peso más de una vez. Si HΔ>=N^κ para κ>0 fijo y H<=C L log²N, (35.4)/L es $\ll_\epsilon N^\epsilon(L^{-1/3}+N^{-\kappa/6})$, usando L>>N^(1/5). Por ejemplo, si H>=N^(1/5), Δ>>N^(-1/10), se obtiene ahorro individual N^(-1/60+ε). No hay tal ahorro garantizado aquí para HΔ pequeño. Esta cota es de un núcleo por pareja de ceros, no de la matriz de todos los núcleos.

## L76. Auditoría del coste de sumar todas las parejas

Incluso en un bloque balanceado, con alturas H~L y S~L~sqrt N, cada módulo tiene O(φ(u) L log N) ceros contados con sus caracteres, y el factor 1/φ(u) cancela ese tamaño en una suma absoluta, dejando O(L log N) por módulo. Por (35.5), un núcleo trivial tiene escala uv L/N~S. Si se aplica (35.5) término a término en parejas de módulos separados y alturas H~L, la cota obtenida para ese sector tiene escala, salvo logaritmos,

$$S^2 L^2\cdot S\cdot N^{-1/60}=N^2 S\,N^{-1/60}.$$

El objetivo (O14) está en la escala $NS N^{-2\sigma}$. Aun con este ahorro individual, la cota absoluta es demasiado grande por casi una potencia N. Este cálculo **no es una cota inferior del valor real**: la suma puede cancelar fuertemente. Demuestra que esta aplicación concreta de valores absolutos y conteo no proporciona la cota requerida. Eliminar las resonancias exactas, sin estimar fases conjuntas del resto, tampoco justifica cancelación entre todos los módulos. La estructura local se ha tratado en capítulo 32; no sustituye la correlación de primos reales.

## L77. Una obstrucción adicional para Cauchy global en la identidad de Vaughan

Sea $b_{U,V}(n)=\sum_{dt=n,d>U,t>V}\mu(d)\beta_V(t)$ (coeficiente sin peso en B de (24.3)), con U=V=floor(N^(1/5)). Para dos primos distintos p,r>max(U,V), n=pr tiene exactamente dos factorizaciones admisibles; por tanto

$$b_{U,V}(pr)=-\log(pr).\tag{35.6}$$

Hay $\gg N/\log N$ semiprimos de este tipo con N/3<=pr<=N/2. En efecto, tome p primo en [N^(1/3),N^(2/5)] y r primo en [N/(3p),N/(2p)]. Para N grande r>p y ambos exceden U,V. El PNT da uniformemente $\gg N/(p\log N)$ opciones de r, ya que el extremo inferior del intervalo tiende a infinito y la razón de extremos es fija. La suma $\sum_{p\in[N^{1/3},N^{2/5}]}1/p$ tiende a $\log((2/5)/(1/3))>0$, por sumación parcial del PNT. Cada producto se cuenta una vez, por r>p. Así

$$\sum_{N/3\le n\le N/2}|b_{U,V}(n)|^2\gg N\log N.\tag{35.7}$$

Esto es incondicional (PNT). Es una afirmación sobre la norma del coeficiente sin peso, no una cota sobre B ni sobre los términos donde N−pr es primo. La norma del vector de von Mangoldt o de pesos primos en intervalos centrales también tiene cuadrado de orden N log N. Por tanto una ruta que sólo usa Cauchy global con esas normas **no demuestra** o(N); no hay contradicción con una pequeña correlación firmada. No se ha probado una cota inferior ponderada para los semiprimos con N−pr primo (esto requeriría otra correlación), ni se ha probado el fenómeno de paridad como teorema de imposibilidad de todas las rutas.

## L78. Comparación de la frontera con las hipótesis de correlación conocidas

Se consultó de nuevo el resumen institucional de Languasco–Perelli (1996): su hipótesis GMC(θ) pesa las diferencias de ordenadas con sumas de Gauss de caracteres de un módulo común y proporciona O_ε(X^ε) excepciones en intervalos de longitud X^(2θ). No se puede inferir de esa conclusión que el conjunto sea vacío. Los núcleos exactos de (35.5), en cambio, dependen simultáneamente de dos módulos, de desplazamientos y de N fijo, con pesos de Möbius. La condición O14 requiere control de sus productos internos con signo. No se encontró un teorema que implique O14 a partir de GMC(θ), RH, GRH o Montgomery. Tampoco se afirma una independencia lógica entre estas hipótesis y Goldbach. La conjetura de cocientes del capítulo 08 es una hipótesis adicional distinta; no se incorpora como si ya se hubiese probado.

Se revisó el comunicado oficial de Clay de 4 de diciembre de 2026: reconoce un anuncio de RH formalmente verificada y describe un proceso de evaluación y comprensión. No se toma dicho comunicado como certificación propia de RH, ni como prueba de todas las funciones L de Dirichlet. Todas las cotas que necesitan GRH continúan presentándose condicionalmente. No se reauditan los preprints de Li–Liu o Gou–Wang–Xu en esta ronda.

**Conclusión de la ronda.** Las nuevas reducciones y cotas auxiliares son explícitas. En particular (32.6), (33.4) y (34.7) dejan menos términos pendientes y restauran el error auxiliar N^(9/10+ε) en la ruta unilateral. No se ha demostrado O14 ni la cota unilateral para Z^rest; las cotas globales no mejoran en términos de una garantía de positividad para todos los N. No existe una estimación del número de ciclos hasta demostrar Goldbach. Mantener abierta la desigualdad y buscar un argumento que conserve las fases y los coeficientes de Möbius de las correlaciones cruzadas, o una nueva herramienta aritmética que no presuponga la conclusión. Si algún día se prueba el margen eventual, quedarán las constantes efectivas y la comprobación del intervalo finito.
