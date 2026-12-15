# 48. Certificados locales de signo y sus limitaciones

Usamos los racionales del capitulo 47 y el centrado de 44. Las identidades finitas son incondicionales; las expansiones espectrales son bajo GRH. En todas las expansiones asintoticas q es fijo. Se cuentan pares ordenados.

## 48.1. Reconstruccion de las frecuencias por residuo

Para q>=2, b unidad mod q, sea P_b(t)=sum_{p congruente b (q)} log p exp(-pt) y

$$A_b(t)=P_b(t)-\frac1{\varphi(q)t};$$

fuera de las unidades se define A_b=0. Tomamos la transformada discreta E_a(t)=sum_b A_b(t)e(ab/q). La suma prima completa en a/q difiere de la restringida a unidades en O(log(2q)), y el termino principal de esta ultima es c_q(a)/(phi(q)t). Si (a,q)=1, c_q(a)=mu(q), y para a no coprimo se reduce la fraccion a su denominador minimo q0, dando c_q(a)/phi(q)=M_{q0}. Esta igualdad sigue del producto de Ramanujan o de la distribucion uniforme de las unidades al reducir modulo q0. Para q fijo la diferencia O(log q) no afecta los limites normalizados que siguen.

Para cada caracter chi mod q, usar su caracter primitivo inductor chi*. Sea

$$Z_\chi(u)=\sum_{\rho_{\chi^*}}\Gamma(\rho_{\chi^*})e^{i\gamma_{\chi^*}u},\qquad u=\log(1/t),$$

con todos los ceros no triviales y multiplicidades, incluyendo ordenada 0 si existe. Bajo GRH la serie converge absolutamente y uniformemente en u por el conteo de ceros y la identidad de Gamma. No se supone independencia de ordenadas ni que un caracter complejo tenga simetria interna; la conjugacion relaciona chi y chi barra.

Sea r_q(b)=numero de soluciones x^2=b mod q entre unidades. Por la formula explicita de Laplace para L(s,chi*) y la ortogonalidad de caracteres, la contribucion de Mangoldt en b tiene termino principal 1/(phi(q)t) y termino de ceros -t^-1/2 sum_chi conj(chi(b)) Z_chi(u)/phi(q). Los factores de Euler omitidos y el posible polo en s=0 de Gamma(s) L'/L(s,chi*) cuestan O_q(log^2(2/t)); se justifica por Mellin desplazando a Re s=-1/2 y usando la ecuacion funcional. Las potencias p^k, k>=3, aportan O(t^-1/3 log^2(2/t)) por Chebyshev. Para los cuadrados, por PNT en progresiones bajo GRH y sumacion parcial con exp(-t x^2), cada clase raiz aporta sqrt(pi)/(2 phi(q) sqrt(t))+O_q(t^-1/4 log^2(2/t)). Se obtiene

$$\sqrt t A_b(t)=-V_b(u)+O_q(t^{1/6}\log^2(2/t)),\tag{48.1}$$
$$\boxed{V_b(u)=\frac{\sqrt\pi}{2\varphi(q)}r_q(b)+\frac1{\varphi(q)}\sum_{\chi\bmod q}\overline{\chi(b)}Z_\chi(u).}$$

V_b es real, por conjugacion. Para b no unidad V_b=0. Los terminos de segundo orden contienen las frecuencias gamma_chi+gamma_psi; los lineales gamma_chi provienen de la interaccion con la correccion de cuadrados. Las frecuencias gamma_{chi^2}/2 del capitulo 47 aparecen en escala inferior.

## 48.2. Un residuo radial en cada racional

Sea P_a^{all}(t)=sum_p log p e(ap/q)e^-pt (tambien sirve el restringido a impares). Sea q0 el denominador reducido de a/q, M=M_{q0}, y definamos el residuo centrado por el termino lineal exacto

$$\mathcal L_{a,q}(t)=P_a^{all}(t)^2-J_{a/q}(t)-\frac{2M}{t}(P_a^{all}(t)-M/t).$$

Entonces por (47.4) y (48.1), bajo GRH:

$$\boxed{t\mathcal L_{a,q}(t)=\tfrac12+\left(\sum_b V_b(u)e(ab/q)\right)^2+O_{q,\epsilon}(t^{1/6}\log^2(2/t)).}\tag{48.2}$$

La contribucion de la familia reescalada queda en el error O_{q,epsilon}(t^{3/4-epsilon}) de tJ, inferior a los errores de potencias de primos. La expresion cuadratica NO es un modulo cuadrado en un racional general. No se puede afirmar Re L>=0 para cada a.

## 48.3. Transformada inversa en las clases modulares

Para r mod q, la ortogonalidad aditiva da

$$\frac1q\sum_{a\bmod q} e(-ar/q)\left(\sum_b V_b e(ab/q)\right)^2=\sum_b V_b V_{r-b}.$$

Por tanto (48.2) se transforma en

$$\boxed{\frac tq\sum_{a\bmod q} e(-ar/q)\mathcal L_{a,q}(t)=\tfrac12\mathbf1_{r=0}+\sum_{b\bmod q}V_b(u)V_{r-b}(u)+O_{q,\epsilon}(t^{1/6}\log^2(2/t)).}\tag{48.3}$$

La misma identidad cuadratica vale exactamente con A_b(t) en lugar de V_b. La involucion b->r-b en todo el grupo tiene autovalores +1 y -1; al restringir a unidades, los pares con un extremo no unidad dan cero. Las clases fijas 2b=r contribuyen V_b^2; cada orbita de dos unidades distintas {b,c} con b+c=r contribuye 2V_b V_c. La forma es semidefinida positiva para todos los vectores reales soportados en unidades si y solo si no existe una orbita de dos unidades distintas (puede ser la forma nula). Para la necesidad basta V_b=1,V_c=-1 y cero en las demas. Para la suficiencia quedan solamente cuadrados.

Ejemplos: q=4,r=2 (dos puntos fijos) y q=6,r=2 o 4 (un punto fijo), dan certificados de no negatividad del termino cuadratico para todos los t reales. Para q=6,r=0 la forma 2V_1 V_5 es indefinida. Incluso el termino 1/2 no garantiza signo para vectores arbitrarios en r=0, aunque los vectores espectrales reales no son arbitrarios. Si r=0, Parseval multiplicativo da explicitamente

$$\sum_{b\in U_q}V_bV_{-b}=\frac1{\varphi(q)}\left(\sum_{\chi(-1)=1}|\widehat V(\chi)|^2-\sum_{\chi(-1)=-1}|\widehat V(\chi)|^2\right),$$

con hat V(chi)=sum_b V_b conj(chi(b)). Esta es la identidad de paridad del capitulo 05 en el nuevo nivel radial. Las resonancias conjugadas no son todas positivas despues de proyectar a un residuo concreto.

## 48.4. Auditoria del puente puntual

La proyeccion aditiva de P^2-J agrupa coeficientes de todos los enteros N congruentes con r, suavizados exponencialmente. (48.3) aplica esa proyeccion despues de restar ademas un centrado radial dependiente de t; no es necesariamente la serie de una sucesion fija. No es una extraccion de un coeficiente N aislado. Ni los cuadrados de q=4 o 6 ni la suma de certificados sobre muchos q implican la positividad de cada coeficiente. Al proseguir en t-2pi i beta se pierde la realidad de A_b; y una eleccion de q que crece con N requiere cotas uniformes en q. Para cubrir este ultimo problema parcialmente usamos el capitulo 49, que no necesita extrapolar (48.2) a q creciente.
