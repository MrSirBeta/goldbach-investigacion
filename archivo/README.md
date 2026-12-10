# Programa espectral de Goldbach

## Resultado consolidado

Se estudia Goldbach fuerte bajo RH, GRH y correlación de Montgomery. No se ha obtenido una demostración. Las hipótesis estadísticas usuales no proporcionan directamente las estimaciones puntuales requeridas. La revisión siguiente alterna roles simulados, no agentes independientes.

## Formulación exacta

Sea a(n)=log(n) si n es primo y 0 en otro caso. Sea J_N la reflexión k -> N-k sobre R^(N-1), y D_N=diag(a(1),...,a(N-1)). Entonces B_N=D_N^(1/2) J_N D_N^(1/2) es simétrico y

    G(N)=tr(B_N^2)=sum_{k=1}^{N-1} a(k)a(N-k).

Goldbach equivale a B_N != 0 para cada N par >=4. La semidefinición positiva no garantiza esto.

## Reconstrucción espectral

Para 0<h<1/2 y m>=2, la fórmula explícita de Riemann da

    Lambda(m)=b_h(m)-lim_{T->infty} sum_{|gamma|<=T} K_h(m,gamma),
    K_h(m,gamma)=integral_{m-h}^{m+h} x^(-1/2+i gamma) dx,
    b_h(m)=2h-(1/2)log((1-(m+h)^(-2))/(1-(m-h)^(-2))).

Se supone RH y se toman truncaciones simétricas admisibles. La inversión de Möbius sobre exponentes recupera a(m): sum_{d<=log_2(m)} mu(d) Lambda(m^(1/d)), con Lambda=0 en argumentos no enteros. Las sumas finitas en m permiten tomar límites comunes sin presuponer convergencia absoluta.

## Criterio unilateral suficiente

Sea S(N)=2 C_tw prod_{p|N,p>2}(p-1)/(p-2), C_tw=prod_{p>2}(1-1/(p-1)^2). Para N par, S(N)>=2 C_tw>0. Defina E(N)=G(N)-N S(N), E_-(N)=max(0,-E(N)).

Si para algún eta>0 y C efectivo se demuestra

    sum_{X/2<=N<=X, N par} E_-(N)^4 <= C X^(4-eta),

entonces G(N)>=2 C_tw N-C^(1/4) N^(1-eta/4)>0 para N suficientemente grande. Una demostración universal exige cubrir el intervalo restante. Este criterio no se ha deducido de RH, GRH o Montgomery.

## Referencias de partida (no auditadas en esta sesión)

- H. L. Montgomery, The pair correlation of zeros of the zeta function (1973).
- D. A. Goldston y H. L. Montgomery, Pair correlation of zeros and primes in short intervals (1987).
- Z. Rudnick y P. Sarnak, Zeros of principal L-functions and random matrix theory (1996).
- A. Languasco y A. Zaccagnini, A Cesàro average of Goldbach numbers.

Ver REVISION.md para las objeciones y el punto exacto de bloqueo.

## Continuación

Ver [RONDA-02.md](RONDA-02.md): certificado de aproximación en norma y separación entre reconstrucción y positividad.
