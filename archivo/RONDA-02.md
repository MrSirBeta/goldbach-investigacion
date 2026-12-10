# Ronda 02 — Certificados y barreras de positividad

Revisión por dos roles simulados. No constituye una prueba de Goldbach.

## 8. Certificado de intersección
A: Sea P el conjunto de primos en [1,N-1], y J(P) su reflejo respecto de N/2. Si ambos conjuntos ocupan más de la mitad de un universo modular simétrico U, necesariamente se intersectan.
B: Correcto por inclusión-exclusión, pero la densidad prima en un universo filtrado por un módulo fijo tiende a cero. El argumento no funciona con módulo fijo. Si se filtra hasta sqrt(N), los candidatos restantes mayores que 1 son primos (salvo los primos pequeños excluidos); demostrar que queda un candidato es precisamente el problema de criba binaria.
A: Se conserva como certificado suficiente, no como estimación demostrada.

## 9. Contraejemplo a una inferencia por distribución marginal
A: ¿Basta una discrepancia acumulada pequeña para asegurar intersección?
B: No. Para N múltiplo de 4, tome A={m: 1<=m<N, m=1 mod 4}. Su conteo en cualquier intervalo difiere de un cuarto de la longitud en O(1), pero A y N-A son disjuntos. Este ejemplo solo refuta la inferencia a partir de densidad global, no GRH ni la distribución en todas las progresiones.
A: La información modular es necesaria, pero no se ha demostrado suficiente.

## 10. Certificado por aproximación en norma
A: Sea a el vector de pesos primos, b una aproximación espectral real, J la reflexión. Si ||a-b||_2<=r, entonces

    <a,Ja> >= <b,Jb> - 2r||b||_2 - r^2.

B: Correcto: expandir a=b+d y aplicar Cauchy-Schwarz, pues J es isométrico. Si el lado derecho es positivo, certifica Goldbach para N. No requiere que b sea no negativo.
A: Para una aproximación con ||b||_2=O(sqrt(N log N)) y <b,Jb>>=cN, basta r=o(sqrt(N/log N)).
B: Correcto. Una fórmula explícita truncada permite aproximar a para N fijo, pero no garantiza esa cota uniforme ni el término principal positivo. No confundir convergencia puntual con control uniforme.

## 11. Truncación y coste de resolución
A: Para cada entero m>=2 se puede aplicar la fórmula explícita en m+-1/4, evitando discontinuidades. La estimación clásica del resto truncado, para alturas admisibles T>=N y puntos a distancia fija de enteros, da un error O(N log^2(NT)/T) uniformemente para m<=N (RH asumida). La inversión de Möbius sobre exponentes introduce a lo sumo O(log N) factores.
B: Con esa estimación, el error euclídeo es O(N^(3/2) log^3(NT)/T). Elegir T=N^2 hace que sea o(sqrt(N/log N)). Esto solo certifica precisión de reconstrucción; no demuestra positividad del vector reconstruido. La estimación clásica citada debe verificarse con una referencia formal antes de usarla en un manuscrito.
A: Separar rigurosamente precisión de reconstrucción y positividad. El segundo problema permanece abierto.

## 12. Objetivo revisado
Buscar una estimación independiente para <b,Jb> >= cN con truncación y error certificados. Evitar sustituirla por una hipótesis equivalente a la conclusión. No se ha demostrado que Montgomery, GRH o las correlaciones locales de orden superior impliquen dicha estimación.
