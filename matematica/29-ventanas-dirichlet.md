# 29. Ventanas adaptadas al módulo y correlación espectral de los bloques balanceados

Ronda 13. Continuación de L57–P22. Se busca una representación de la desviación de parejas primas que no pierda la fase ni cambie el entero objetivo. Se trabaja bajo GRH para todos los caracteres primitivos de Dirichlet, incluyendo ζ. No se supone independencia de espectros.

## L59. Ventana de ancho u que selecciona un único entero de la progresión

Fije $g\in C_c^\infty((-1/2,1/2))$, real, no negativa, con $g(0)=1$ y $\int g=1$. Existe, por ejemplo, tomando una función bump b, con 0≤b≤1 y b(0)=1, y añadiendo un múltiplo no negativo de $z^2b(z)$ para ajustar la integral. No es necesario que g≤1.

Para u,t enteros de los bloques de capítulo 28, sea $m=N-ut$. Cuando $w_u(t)\ne0$, m∈[N/4,3N/4]; u=o(N) uniformemente. Sea $g_{u,t}(x)=g((x-m)/u)$, soportada en x>1. Dentro de su soporte, el único entero en la clase m≡N (mod u) es m mismo. Por ortogonalidad (N,u)=1,

$$\boxed{\Lambda(m)=\frac1{\varphi(u)}\sum_{\chi\bmod u}\overline{\chi(N)}\sum_{n\ge1}\Lambda(n)\chi(n)g_{u,t}(n).}\tag{29.1}$$

La normalización g(0)=1 es esencial; la integral 1 normaliza el término principal. Para u fijo, las ventanas correspondientes a distintos t enteros son disjuntas. No se promedian valores N+1,N−1 ni otros objetivos. Se ensancha la ventana sobre una única progresión.

## L60. Fórmula explícita y truncación uniforme de los ceros

Para cualquier carácter χ mod u sea χ* su carácter primitivo inductor, de conductor q|u. Usamos la fórmula explícita clásica de Dirichlet aplicada al test $g_{u,t}$ por inversión de Mellin (o integración por partes de la fórmula para ψ). Defina

$$K_{u,t}(s)=\int_0^\infty g_{u,t}(x)x^{s-1}dx.$$

Para χ* primitivo, la integral de $-(L'/L)(s,\chi^*)K_{u,t}(s)$ sobre Re(s)>1 da la suma ponderada de Mangoldt. Al desplazar el contorno aparecen el polo s=1 sólo para ζ, los ceros no triviales con signo negativo y los ceros triviales con signo negativo. El test es suave y de soporte compacto separado de 1, de modo que el desplazamiento y las series convergentes de residuos dan la fórmula explícita suavizada. Los ceros triviales (incluido s=0 para carácter primitivo no principal par) aportan $O_g(u/N)$: $|K_{u,t}(-j)|\ll_g (u/N)(N/8)^{-j}$ para enteros j≥0, con multiplicidad 1; ζ no tiene cero en s=0. El polo principal aporta $K_{u,t}(1)=u$. La imprimitivez **no** se absorbe como si no hubiera factores de Euler omitidos: se resta la contribución de potencias de p|u con p no divisor de q, que se denota $e_{\chi}(u,t)$, con el signo incorporado al término de error. En particular, para la suma sobre χ mod u se obtiene

$$\Lambda(N-ut)=\frac u{\varphi(u)}-\frac1{\varphi(u)}\sum_{\chi\bmod u}\overline{\chi(N)}\sum_{\rho_{\chi^*}}K_{u,t}(\rho_{\chi^*})+O_g(u/N)+e_u(t),\tag{29.2}$$

con $|e_u(t)|\le\sum_{p\mid u,j\ge1}\log p\,|g_{u,t}(p^j)|$. La suma cuenta ceros con multiplicidad; el carácter principal mod u se induce desde ζ (conductor 1). No se deduplican ceros de funciones inductoras repetidas, pues los pesos de los caracteres importan. En particular, no se fuerza simetría γ↦−γ dentro de un carácter complejo; la conjugación intercambia χ y su conjugado.

Bajo GRH, para cualquier entero A≥2,

$$|K_{u,t}(1/2+i\gamma)|\ll_{g,A}\frac u{\sqrt N}\left(1+\frac{u|\gamma|}{N}\right)^{-A}.\tag{29.3}$$

En efecto, x=m+uz con |z|<1/2, la fase es γ log(m+uz). Su primera derivada en z tiene magnitud comparable a |γ|u/N y sus derivadas superiores son uniformemente controladas tras factorizar esta escala. Para |γ|u/N≥1 se integra por partes A veces sin bordes, para el resto se usa la cota trivial. Las constantes son independientes de u,t,N en el soporte. Por el conteo local clásico $O(\log(q(|T|+2)))$ de ceros por intervalo de ordenadas de longitud uno, la cola para $|\gamma|>T_u=(N/u)N^\kappa$ es $O_{g,A,\kappa}(\sqrt N\log N\, N^{-\kappa(A-1)})$ por carácter, para cualquier κ>0 fijo (con q≤u≤N). Así, para cualquier B>0, tomando A suficientemente grande, la cola después de promediar los caracteres es $O_{g,\kappa,B}(N^{-B})$ uniformemente. Se incluyen ambos signos de γ y posibles ceros centrales.

En particular en balance, u∼√N, basta la altura $T_u\asymp N^{1/2+\kappa}$ para un error de potencia arbitraria en la parte no trivial. No se ha probado la eliminación de las alturas de ese orden. Para u no balanceado la escala cambia con u. Esta es una truncación en altura por función, no una cota del número total de ceros de toda la familia ni un algoritmo eficiente para calcularlos.

## L61. Control de errores de la reconstrucción agregada

Defina la suma espectral real

$$Z(t)=1_{(t,N)=1}\sum_{u\in J_S,(u,N)=1}\frac{\mu(u)w_u(t)}{\varphi(u)}\sum_{\chi\bmod u}\overline{\chi(N)}\sum_{|\gamma_{\chi^*}|\le T_u}K_{u,t}(1/2+i\gamma_{\chi^*}).\tag{29.4}$$

Por conjugación de caracteres, esta expresión es real. Se omite el núcleo cuando w_u(t)=0. Compárese con F(t) de L57. De (29.2)–(29.3), al pasar de Λ a a_p, $F(t)=-Z(t)+E(t)$. Demostramos

$$\boxed{\sum_{t\in I_L}|E(t)|^2\ll_{W,g,\kappa,\epsilon} LS^2N^\epsilon\left(\frac1S+\frac1L+\frac1{\sqrt N}\right).}\tag{29.5}$$

- Polo principal: $\sum_u\mu(u)w_u(t)u/\varphi(u)$ con restricción (u,N)=1 es $O(\sqrt S N^\epsilon)$ por (28.2) en r=1 (dividir por N/φ(N)). Su energía es $O(LSN^\epsilon)$.
- Factores de Euler omitidos: por la disjunción de ventanas para u fijo, $\sum_t |e_u(t)|\ll_g\sum_{p|u,j:p^j\le 2N}\log p\ll_g\log^2N$. Sumado en u, la norma L1 del error agregado es $O(SN^\epsilon)$ y su norma máxima es $O(SN^\epsilon)$.
- Ceros triviales: suma L1 de sus cotas en todos los u,t es $O(LS^2/N)=O(S)$, y la cota máxima no supera O(S). Los errores de truncación son despreciables (B fijo suficientemente grande).
- Potencias de primos: para cada p^j≤N, j≥2, hay a lo sumo τ(N−p^j) parejas u,t de producto N−p^j en el soporte, con N−p^j≥N/4. El número de potencias de exponente ≥2 es $O(\sqrt N)$, por lo que la suma L1 de errores ponderados es $O(\sqrt N N^\epsilon)$; la máxima es $O(SN^\epsilon)$.

Para los últimos tres bloques se usa $\sum |e(t)|^2\le \|e\|_\infty\sum|e(t)|$. Su energía total es $O(S(S+\sqrt N)N^\epsilon)$. Sumando con la energía del polo y usando LS∼N, resulta (29.5). No se necesita que un error individual de imprimitivez sea menor que uno.

En todo el rango, $S,L\gg N^{1/5}$, y (29.5) implica

$$|\|F\|_2-\|Z\|_2|\ll \sqrt L S N^{-1/10+\epsilon}.$$

En balance estricto L,S∼√N, el exponente mejora a −1/4. Por la cota elemental $\|F\|_2\ll_W \sqrt L S\log N$ y la desigualdad triangular para Z, se puede comparar también sus energías. Junto a (28.6), la diferencia entre $\sum_t|Z(t)|^2$ y $\mathscr D_{I,J}(N)$ es $O(LS^2N^{-1/10+\epsilon})$ en todo el rango, y $O(N^{5/4+\epsilon})$ en balance estricto. Se trata de un error en una identidad de reducción, no de una cota superior de las energías.

## P23. Dos objetivos espectrales, uno de energía y otro unilateral

Una condición suficiente bajo GRH es

$$\boxed{\sum_{t\in I_L}|Z(t)|^2\ll_{W,g,\kappa,\sigma}LS^2N^{-2\sigma},\qquad 0<\sigma<1/20}\tag{O12}$$

uniformemente en los bloques. Por (29.5) y Cauchy (28.1) esto implicaría $|B_{I,J}|\ll N^{1-\sigma+\epsilon}$ y, al sumar los bloques, Goldbach eventual bajo GRH por (24.10). En balance O12 permitiría un σ mayor, pero este no se extrapola al resto. O11 y O12 son equivalentes **como criterios de cota superior con esos márgenes de potencia**, usando (28.6) y L61 (se puede disminuir σ para absorber constantes y logaritmos). No se demuestra ninguna de las dos cotas.

La expansión de la energía (29.4) es una interacción de dos ceros: el coeficiente de una pareja (χ mod u, ψ mod v) es

$$\frac{\mu(u)\mu(v)\overline{\chi(N)}\psi(N)}{\varphi(u)\varphi(v)}\sum_{t\in I_L,(t,N)=1}w_u(t)w_v(t)K_{u,t}(1/2+i\gamma)\overline{K_{v,t}(1/2+i\eta)}.\tag{29.6}$$

Se suman los u,v coprimos con N y las ordenadas hasta los cortes respectivos. La fase contiene $\gamma\log(N-ut)-\eta\log(N-vt)$ en la aproximación de centro, pero el núcleo exacto conserva toda la ventana. Si u≠v, depende de dos escalas y de dos módulos; no basta una medida de diferencias de ordenadas de un solo módulo. La conjetura conjunta de Languasco–Perelli (1996), cuyo resumen se contrastó, controla otra función de correlación para un módulo q fijo y conduce a una cota de excepciones; no se dispone de una deducción de O12 a partir de ella. El lema de Cauchy no autoriza a suponer independencia cruzada.

Alternativa sin pérdida por valor absoluto: sea $\mathcal Z_N=\sum_{I,J}\sum_{t\in I_L}\beta_V(t)Z(t)$, sobre la misma partición disjunta de (24.3). Por (29.5), $\sum\beta_V(t)E(t)=O(N^{9/10+\epsilon})$ después de sumar los bloques. Usando (24.8), (24.10) y la retirada de potencias de L27,

$$\boxed{G(N)\ge D_NN\mathfrak S(N)-\mathcal Z_N-O_{W,g,\kappa,\epsilon}(N^{9/10+\epsilon}).}\tag{29.7}$$

Bastaría, por ejemplo, demostrar $\mathcal Z_N\le(1-c)D_NN\mathfrak S(N)$ para algún c>0 fijo (menor que 1), uniformemente, o una cota con margen $N^{9/10+\eta}$ y 0<η<1/10. Esta es una vía que conserva el signo original; no se ha acotado $\mathcal Z_N$ de esa manera. No hay mejora de la cota inferior global, ni umbral efectivo, ni conclusión universal. La contribución positiva viene del mismo principal de tipo I de la ronda 11, no se añade una segunda serie singular.
