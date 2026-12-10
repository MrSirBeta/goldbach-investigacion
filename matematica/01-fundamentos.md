# 1. Fundamentos y normalización

## Definiciones

Para N entero, $N\ge4$:

$$a(m)=\log m\,1_{m\;\mathrm{primo}},\quad \Lambda(m)=\begin{cases}\log p&m=p^j,\ j\ge1,\\0&\text{otro caso},\end{cases}$$

$$G(N)=\sum_{m=1}^{N-1}a(m)a(N-m),\qquad R(N)=\sum_{m=1}^{N-1}\Lambda(m)\Lambda(N-m).$$

Se cuentan parejas ordenadas. Goldbach fuerte equivale a $G(N)>0$ para cada N par >=4. El caso p=N/2 se cuenta una vez. Para contar sin pesos se sustituyen a(m) por indicadores; la positividad es equivalente.

**Lema 1.** $0\le R(N)-G(N)\ll\sqrt N\log^2 N$.

Prueba: cada término de la diferencia tiene una potencia prima de exponente >=2 en al menos una coordenada. Hay $O(\sqrt N)$ de ellas: los cuadrados aportan a lo sumo $\sqrt N$, los exponentes >=3 a lo sumo $N^{1/3}\log_2 N=O(\sqrt N)$. Cada término pesa <= $\log^2 N$. Por simetría se multiplica por 2. La misma cota vale con un peso acotado entre 0 y 1.

## Reflexión y operadores positivos

En $\mathbb R^{N-1}$ defina $J_Ne_m=e_{N-m}$, $D_N=\mathrm{diag}(a(m))$, $B_N^{ref}=D_N^{1/2}J_ND_N^{1/2}$.

$$G(N)=\langle a,J_Na\rangle=\operatorname{tr}((B_N^{ref})^2).$$

$J_N$ es una involución autoadjunta, y $(B_N^{ref})^2$ es diagonal semidefinida positiva con entradas $a(m)a(N-m)$. Sus proyecciones $P_\pm=(I\pm J_N)/2$ dan

$$G(N)=\|P_+a\|^2-\|P_-a\|^2.$$

Son identidades incondicionales. La traza es estrictamente positiva si y solo si hay al menos una pareja de primos. No se deduce de la semidefinición.

## Estructura modular

Para q cuadrado libre, $A_q(N)=\{r\bmod q:(r,q)=(N-r,q)=1\}$. Por el teorema chino del resto:

$$|A_q(N)|=\prod_{\ell\mid q}(\ell-\nu_\ell(N)),\quad\nu_\ell(N)=1\ (\ell\mid N),\ 2\ (\ell\nmid N).$$

La densidad normalizada es $\mathfrak S_q(N)=q|A_q(N)|/\varphi(q)^2$. Para N par y 2|q,

$$\mathfrak S_q(N)\ge 2\prod_{p>2}(1-(p-1)^{-2})=2C_{tw}\approx1.3203236.$$

En efecto cada factor para p>2 es $(p-1)^{-2}p(p-2)$ si p no divide N, y $p/(p-1)$ si divide N; el segundo es mayor. El producto mínimo infinito converge a un número positivo por convergencia de $\sum_{p>2}(p-1)^{-2}$. La serie singular completa es

$$\mathfrak S(N)=2C_{tw}\prod_{p\mid N,p>2}\frac{p-1}{p-2}.$$

El término esperado de Hardy–Littlewood es $N\mathfrak S(N)$; para G y R el mismo término principal es compatible con el lema 1. No se dispone de esa asintótica puntual para todo N. La positividad local no prueba la existencia de primos entre los candidatos; los primos que dividen q son excepciones al filtro.
