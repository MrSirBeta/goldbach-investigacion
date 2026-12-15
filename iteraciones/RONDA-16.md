# Ronda 16 — 100 ciclos (131–230)

Fecha: 2026-12-10. Base: ZIP completo de v0.15 (81 archivos regulares). Objetivo: mejorar la ruta unilateral, localizar errores evitables y controlar el residuo sin presupuestar Goldbach. Cada ciclo es una unidad concreta de desarrollo y revisión A/B dentro de una misma sesión; no son agentes autónomos, ni 100 teoremas nuevos. Los cierres analíticos se desarrollan en los capítulos 36–40. Se registran también verificaciones de un paso y vías rechazadas. Las hipótesis de RH/GRH se mantienen explícitas.

## Bloque 1 — Factores omitidos y caracteres (131–140)

131. **A:** volver a la fórmula explícita (29.2) antes de usar Cauchy. **B:** distingue error del polo, ceros triviales, imprimitivez, potencias y cola. **Cierre:** objetivo L1 de la suma con β, no de la energía.
132. **A:** restringir u a libres de cuadrados. **B:** μ(u)=0 excluye exactamente los restantes; no se pierde un término. **Cierre:** factorización CRT de los caracteres de u.
133. **A:** identificar conductor como producto de primos locales no principales. **B:** un carácter primitivo mod p distinto del principal tiene conductor p; p=2 no presenta no principales. **Cierre:** incluye q=1.
134. **A:** para p|u, agrupar caracteres cuyo conductor no contiene p. **B:** la familia tiene tamaño φ(u/p), no φ(u). **Cierre:** biyección por el factor local principal.
135. **A:** usar χ*(p^j) como valor del carácter mod h=u/p. **B:** no vale en general en no unidades; aquí p^j y N son unidades de h. **Cierre:** evaluación legítima.
136. **A:** aplicar ortogonalidad mod h. **B:** revisa la conjugación de χ(N) y el residuo p^j−N. **Cierre:** indicador de h|N−p^j.
137. **A:** normalizar por φ(u). **B:** φ(u)=(p−1)φ(h), no pφ(h). **Cierre:** factor 1/(p−1) de (36.1).
138. **A:** reconstruir la contribución de Euler. **B:** L(s,χ) = L(s,χ*) multiplicada por factores Euler omitidos; −L'/L resta las potencias omitidas. **Cierre:** signo negativo de (36.2).
139. **A:** considerar u=p y u=1. **B:** h=1 significa congruencia vacía; en u=1 no hay primo divisor. **Cierre:** no hay división por cero ni excepción omitida.
140. **A:** verificar (36.1) mediante caracteres locales explícitos. **B:** confronta 4.488 comprobaciones de ortogonalidad, no una asintótica. **Cierre:** L79, identidad exacta; código de ronda 16.

## Bloque 2 — Suma de imprimitivez (141–150)

141. **A:** sumar primero en t para cada p^j y u. **B:** el soporte de g en (−1/2,1/2) asegura como máximo un t. **Cierre:** no aparece un factor L.
142. **A:** acotar p^j por 2N. **B:** m central y u=o(N) implican p^j= m+O(u). **Cierre:** j≤log(2N)/log p.
143. **A:** usar divisores de N−p^j. **B:** descarta N=p^j porque p|u y (u,N)=1. **Cierre:** divisor de entero no nulo de tamaño O(N).
144. **A:** contar módulos u=ph. **B:** para p fijo, h determina u; se pueden ignorar restricciones para una cota superior. **Cierre:** a lo sumo τ(|N−p^j|).
145. **A:** estimar τ por N^ε. **B:** la dependencia en ε es uniforme para argumento O(N), usar ε auxiliar. **Cierre:** suma ponderada sobre p,j.
146. **A:** cancelar log p de la contribución con la cota de j. **B:** la suma restante es log N·Σ 1/(p−1), no Σ log p. **Cierre:** O(log² N) por armónica elemental.
147. **A:** retirar los pesos μ, w_N y β en la cota del error. **B:** |μ|≤1, w_N acotado y β≤log N. **Cierre:** se absorben logaritmos en ε.
148. **A:** intentar extender a módulos repetidos. **B:** el factor de Euler local cambia si u no es cuadrado libre; no hace falta. **Cierre:** alcance explícito para μ(u)≠0.
149. **A:** comprobar (36.2) completo con una ventana racional sintética. **B:** 552 casos válidos, se usa peso 1 en vez de log p para probar la identidad. **Cierre:** ninguna discrepancia numérica en esos casos.
150. **A:** contrastar el coste agregado con L61. **B:** el viejo O(S log² N) sumaba cada módulo sin ortogonalidad; el nuevo O(N^ε) es L1 global de la imprimitivez, no del espectro completo. **Cierre:** L80.

## Bloque 3 — Triviales y reconstrucción firmada (151–160)

151. **A:** promediar ceros triviales antes de estimarlos. **B:** para no principal su paridad determina j; zeta no tiene cero en 0. **Cierre:** corregir j=0.
152. **A:** expandir indicador de paridad como (1+(-1)^jχ(-1))/2. **B:** el valor de un carácter en −1 es real ±1. **Cierre:** fórmula de ortogonalidad con dos indicadores.
153. **A:** quitar el principal en j=0. **B:** su valor en N es 1 y sólo hay uno mod u. **Cierre:** resta 1/φ(u) en (36.3).
154. **A:** revisar u=1, j impar y j=0. **B:** la expresión reproduce exactamente zeta; j impar puede tener coeficiente negativo para otros u. **Cierre:** no afirmar positividad trivial.
155. **A:** estimar K(-j) por (u/N)(N/8)^(-j). **B:** el soporte queda separado de cero y uno cuando u=o(N). **Cierre:** suma geométrica absoluta.
156. **A:** sumar t y usar u|N±1. **B:** O(N/u) muestras cancelan u/N; queda τ(N±1) más Σ1/φ(u). **Cierre:** (36.5), O(N^ε).
157. **A:** contrastar con tablas finitas de caracteres. **B:** 5.215 comprobaciones de paridad, incluidas corrección del principal y caracteres complejos. **Cierre:** L81 validado algebraicamente y en ejemplos.
158. **A:** sumar polos con μ antes de valor absoluto. **B:** expandir u/φ(u) y usar Mertens coprimo; la suma de 1/(sqrt h φ(h)) converge. **Cierre:** (36.6), coste N/√S.
159. **A:** retirar potencias no primas por factorizaciones de N−p^j. **B:** el peso es cero fuera del centro; τ(N−p^j) uniforme, masa de potencias O(√N). **Cierre:** error O(N^(1/2+ε)).
160. **A:** combinar polos, triviales, Euler, potencias y truncación sin L2. **B:** confirma signo de los ceros, β≤log N, u=o(N) y O(log² N) bloques. **Cierre:** (36.7), desaparece N/√V sólo de la ruta lineal.

## Bloque 4 — Optimización de los umbrales (161–170)

161. **A:** permitir U≠V en (24.1). **B:** la identidad algebraica no depende de igualdad de cortes. **Cierre:** conservar los tres términos P−J+B.
162. **A:** evaluar P_U uniformemente con GRH. **B:** soporte central y d≤U<N/4 excluyen residuos no reducidos; log((N-m)/d) tiene variación O(log N). **Cierre:** error NU^(-1/2)+U√N salvo N^ε.
163. **A:** usar (24.5) con U libre. **B:** si p|a, φ(ap^j)=φ(a)φ(p^j)p/(p−1); μ(pa')=−μ(a'). **Cierre:** signo positivo de la corrección A_{Np}/[p(p−1)].
164. **A:** evaluar J con suma sobre ab≤UV. **B:** |c(h)|≤log h, error de progresión O(√N log²N); el principal no se supone cero. **Cierre:** error NU^(-1/2) y UV√N.
165. **A:** insertar (36.7). **B:** B ya es la suma no centrada; no restar de nuevo b_N. **Cierre:** identidad (37.1) para R_star y cota inferior para G.
166. **A:** escribir U=N^a,V=N^b. **B:** E=max(1−a/2,1/2+a+b), no incluye 1−b/2 en la ruta lineal. **Cierre:** objetivo de optimización correcto.
167. **A:** minimizar para b fijo. **B:** una recta decrece y otra crece; se igualan para a=(1−2b)/3. **Cierre:** E=5/6+b/3, comprobado con aritmética racional.
168. **A:** elegir b=1/20, a=3/10. **B:** UV=N^(7/20) y E=17/20. **Cierre:** mejora respecto de 9/10 sin longitud polilogarítmica.
169. **A:** elegir V=ceil(log²(2N)), U=N^(1/3). **B:** V→∞ garantiza u=o(N) y UV<N/4; no garantiza las hipótesis de la ruta cuadrática antigua. **Cierre:** (37.2), E=5/6 con epsilon.
170. **A:** pedir margen N^(5/6+η). **B:** se exige uniformidad y ε<η; Z ha cambiado con los parámetros. **Cierre:** O15 abierta; no se anuncia mejora sobre el valor del residuo.

## Bloque 5 — Parte aritmética y alternativa BV (171–180)

171. **A:** expandir β_V(t)=log t−Σ_{b≤V,b|t}Λ(b). **B:** sigue de Σ_{b|t}Λ(b)=log t; no se aproxima β. **Cierre:** (37.3).
172. **A:** para u fijo, transformar t en primo m=N−ut. **B:** extremos de t se convierten en intervalo de m y módulo u; el peso depende de u pero con variación uniforme. **Cierre:** aplicación de PNT-AP.
173. **A:** incluir b|t. **B:** el módulo es ub, no mcm(u,b), porque ut es múltiplo de ub. **Cierre:** clase N módulo ub.
174. **A:** eliminar clases no reducidas. **B:** cuando ub<N/4 el divisor común es menor que m; fuera de ese rango no se afirma. **Cierre:** rango SV=o(N).
175. **A:** sumar errores de GRH sobre u,b. **B:** número O(SV), pesos Λ y log N se absorben en N^ε. **Cierre:** SV√N N^ε.
176. **A:** estimar integral principal I(u). **B:** los extremos dependen linealmente de u y w_N es acotado; el log t añade variación O(log N). **Cierre:** sup/variación O(N log N).
177. **A:** expandir uφ(b)/φ(ub). **B:** sólo p|u,p∤b aportan 1+1/(p−1); φ(ub) no es multiplicativa si hay divisores comunes. **Cierre:** identidad verificada en 3.017 casos.
178. **A:** Mertens con peso I(u)/u. **B:** tras expandir divisores, la serie Σ1/(√h φ(h)) converge; Σ Λ(b)/φ(b)≪log V. **Cierre:** principal O(N/√S N^ε), y (37.4).
179. **A:** retirar S≤N^(1/3+δ). **B:** se paga N^(5/6+δ+ε), no se suma con un cambio de U como si fuera un ahorro independiente. **Cierre:** opción de recorte, no cota para S≈√N.
180. **A:** elegir U=√N/(log N)^(B+3) y V=log² N usando BV. **B:** UV≤√N/log^B; error max sobre clases/extremos y pesos de variación log se absorbe aumentando B. **Cierre:** (37.5), alternativa RH+BV con error logarítmico.

## Bloque 6 — Sumar módulos inducidos antes de estimar (181–190)

181. **A:** fijar inductor ξ y un cero ρ de él. **B:** u libre de cuadrados obliga q|u libre de cuadrados; q coprimo con N. **Cierre:** otros q no aportan.
182. **A:** escribir u=qj. **B:** (j,qN)=1 y μ(u)=μ(q)μ(j); φ(u)=φ(q)φ(j). **Cierre:** agrupación (38.1).
183. **A:** extraer χ(N) del sumatorio. **B:** N es unidad en u, luego valor de inducido e inductor coinciden. **Cierre:** la fase χ(N) no depende de j.
184. **A:** usar corte por bandas común. **B:** un corte arbitrario dependiente de u podría romper el uso de sumación parcial; se retiene corte común dentro de bloque. **Cierre:** conjuntos de ceros independientes de j.
185. **A:** escribir K/u=∫g(z)(N−u(t−z))^{ρ−1}dz. **B:** dx=u dz; con GRH el exponente real es −1/2. **Cierre:** amplitud O(N^−1/2).
186. **A:** calcular variación respecto de u. **B:** derivada trae (ρ−1)(t−z)/(N−u(t−z)); es O((1+H)/(S√N)). **Cierre:** variación O((1+H)/√N).
187. **A:** multiplicar por w_u(t). **B:** se necesita sólo BV uniforme, no suavidad de orden alto; extender por cero fuera del centro. **Cierre:** misma escala de variación.
188. **A:** aplicar Mertens coprimo a μ(j)j/φ(j). **B:** el entero de coprimalidad qN≤O(N²), factor q/φ(q) se absorbe; j~S/q puede ser pequeño. **Cierre:** (38.2) por cero.
189. **A:** contar caracteres y ceros. **B:** a lo sumo q caracteres y O(H log N) ceros; no se cuentan ceros repetidos como independientes. **Cierre:** Σ√q ≪Q^(3/2) y (38.3).
190. **A:** sumar t con β≤log N. **B:** L/√L=√L, no L. **Cierre:** (38.4); nueva cota en bajas alturas, no resuelve la banda alta.

## Bloque 7 — Corte combinado y fase discreta (191–200)

191. **A:** comparar (38.4) con (33.3) para H≤L. **B:** cociente de escalas sqrt(QH³/S); no suponer ahorro para H≈L. **Cierre:** mejora sólo si QH³<S con margen.
192. **A:** despejar Q en la cota de energía con error N^(5/6). **B:** Q√(NH)(1+H/L)^−2≤N^(5/6). **Cierre:** Q1=N^(1/3)H^−1/2(1+H/L)².
193. **A:** despejar Q en Mertens agrupado. **B:** Q^(3/2)H²√L≤N^(5/6). **Cierre:** Q2=(N^(5/6)/(H²√L))^(2/3).
194. **A:** usar máximo de Q1 y Q2. **B:** los conjuntos q≤Q son anidados; tomar la cota que corresponde al mayor, no duplicar términos. **Cierre:** recorte por banda.
195. **A:** controlar redondeo. **B:** si Q<1, retirar q=1 cuesta N/√S≤N^(5/6) por (33.3), S≥U. **Cierre:** corte válido incluso en bloques extremos.
196. **A:** sustituir L=S=√N y H=N^b. **B:** Q1 tiene exponente 1/3−b/2; Q2 7/18−4b/3, cruce b=1/15. **Cierre:** 101 comparaciones racionales verificadas.
197. **A:** caso de dos potencias y E=17/20. **B:** Q1=N^(7/20)H^−1/2(1+H/L)²; Q2 a H=1 tiene exponente (17/20−1/4)*2/3=2/5. **Cierre:** opción distinta; (38.5) para E=5/6.
198. **A:** aplicar Van der Corput a t=bk en la expansión de β. **B:** segunda derivada |γ|b²/L², longitud L/b; se conserva cota trivial si mejor. **Cierre:** O(√H+L/(b√H)).
199. **A:** sumar b ponderados por Λ y usar sumación parcial. **B:** Chebyshev controla V y log V; K lleva u/√N, y no se divide por cero en γ=0. **Cierre:** (38.6).
200. **A:** intentar sumar (38.6) absolutamente sobre todos los ceros. **B:** en balance y H~L el segundo término total llega a N^(5/4); todavía demasiado grande. **Cierre:** vía absoluta descartada como solución; O16 abierta.

## Bloque 8 — Sector sin factores pequeños (201–210)

201. **A:** agrupar coeficientes de Vaughan por n=ut. **B:** el peso f_N(n) depende sólo del producto, luego no se pierden signos. **Cierre:** b_{U,V}(n).
202. **A:** analizar n con todos sus divisores primos >U>V. **B:** el único divisor ≤U es 1; ningún divisor primo-potencia ≤V. **Cierre:** b=Λ(n)−log n.
203. **A:** separar n primo de n compuesto. **B:** para primo b=0; para compuesto b≤0, incluidos p^j. **Cierre:** (39.1), comprobación de coeficientes con siete cortes.
204. **A:** usar U casi √N de la variante BV. **B:** U³>N para C fijo y N grande, luego n≤N tiene como máximo dos factores primos. **Cierre:** sólo cuadrados y semiprimos distintos.
205. **A:** estimar cuadrados por trivialidad. **B:** hay O(√N) y cada peso O(log²N), sin contar un cuadrado como primo. **Cierre:** O(√N log²N).
206. **A:** para n=pr, elegir p<r. **B:** p≤√N y p>U; no hay doble conteo. Si p|N, el primo central N−pr sería múltiplo de p y mayor que p. **Cierre:** (p,N)=1.
207. **A:** aplicar criba de dos formas r, N−pr. **B:** primitivas y distintas, pN par; comprueba el teorema 2.5 de Ford y su constante uniforme. **Cierre:** O(S(pN)N/(p log²(N/p))).
208. **A:** calcular S(pN)/S(N). **B:** para p impar no divisor de N, factor (p−1)/(p−2)≤2; todos los demás locales iguales. **Cierre:** S(pN)≤2S(N).
209. **A:** sumar p en (√N/log^C N,√N]. **B:** por Chebyshev y sumación parcial, suma recíproca O(loglog N/log N), no O(1/log^C N). **Cierre:** cota relativa sublineal (39.2).
210. **A:** retirar sector rugoso de (37.5). **B:** S(N)≪loglog N; error absoluto o(N), pero la conclusión exige RH+BV para el resto y no se combina con (38.5). **Cierre:** nueva cota inferior parcial; B_mixto abierto.

## Bloque 9 — Paridad y obstáculos a la transferencia (211–220)

211. **A:** usar λ como detector de número de factores. **B:** λ(p)=-1, λ(p²)=+1, λ(pq)=+1; cuenta multiplicidad. **Cierre:** definir Ω exactamente.
212. **A:** deducir Mertens de λ bajo RH. **B:** ζ(2s)/ζ(s) en σ>1, desplazar a 1/2+δ; ζ(2s) converge absolutamente allí. **Cierre:** O(x^(1/2+ε)), vía Perron con los mismos cuidados que L67.
213. **A:** construir v_±=1±λ. **B:** ambos son no negativos; uno se anula en primos, otro los duplica. **Cierre:** modelo explícito, no secuencia de primos.
214. **A:** contar múltiplos de d. **B:** λ(dm)=λ(d)λ(m) incluso si gcd(d,m)>1. **Cierre:** (39.3), sin restricción de coprimalidad.
215. **A:** sumar errores sobre d≤D. **B:** Σd^−1/2≤2√D, no D. **Cierre:** (39.4), ahorro para D≤x^(1−δ) y ε<δ/2.
216. **A:** inferir que datos de divisibilidad casi hasta nivel uno no garantizan primos. **B:** no es independencia lógica de RH ni refutación de tipo II; es un modelo de barrera para estos datos. **Cierre:** alcance corregido.
217. **A:** usar Chen para candidatos con Ω≤2. **B:** excluir n=1 y no exigir peso central sin referencia adicional. **Cierre:** conjunto A_N no ponderado con v=1.
218. **A:** expresar masa prima mediante M y L. **B:** λ=-1 para primo, +1 para dos factores; la fórmula es (M−L)/2, no (M+L)/2. **Cierre:** (39.5), 4.998 comprobaciones con enteros pares.
219. **A:** intentar transferir resultados de patrones λ(m)λ(N−m) de Mangerel. **B:** no exigen que m sea primo ni que N−m sea P2; no aseguran el signo en A_N. **Cierre:** transferencia descartada.
220. **A:** proponer L≤(1−c)M. **B:** M>0 por Chen (v=1), pero la cota restringida a candidatos es nueva y no se deduce de sumas de λ; L<M equivale a Goldbach eventual para v=1. **Cierre:** condición abierta, no solución por otro nombre.

## Bloque 10 — Auditoría, pruebas y frontera (221–230)

221. **A:** revisar la bibliografía de correlación conjunta. **B:** resumen institucional de Languasco–Perelli usa un mismo módulo y conclusión O_ε(X^ε) excepciones. **Cierre:** no extrapolar a cero excepciones ni a O16.
222. **A:** revisar la fuente de criba superior. **B:** páginas 19–20 del texto de Ford verificadas; hipótesis y constante uniforme corresponden a r,N−pr. **Cierre:** referencia localizada para P34.
223. **A:** revisar resultados de Ford–Maynard y exposición de Tao. **B:** sus marcos explican la necesidad de datos tipo II, no prueban la cota para nuestros pesos. **Cierre:** bibliografía contextual y límite explícito.
224. **A:** ejecutar pruebas de coeficientes asimétricos en todo n≤30.000. **B:** siete vectores con tolerancia numérica, 280 convoluciones ponderadas con mismo N. **Cierre:** identidad implementada; no prueba de distribución prima.
225. **A:** verificar el agrupamiento μ y φ. **B:** 5.000 pruebas de μ y 4.064 de φ coprima; 3.017 de expansión φ(ub). **Cierre:** consistencia de la reagrupación.
226. **A:** revisar pruebas de paridad y exponentes. **B:** 3.000 identidades de divisibilidad de λ, 4.998 de Chen, 119 optimizaciones y 101 cruces de cortes. **Cierre:** validación de identidades finitas y parámetros.
227. **A:** contar grupos de pruebas desde salida real. **B:** total 63.001, todas las aserciones ejecutadas pasaron; no son 63.001 pruebas de Goldbach ni cálculos de ceros. **Cierre:** resultados reproducibles conservados.
228. **A:** verificar la cadena de desigualdades activa. **B:** R_star difiere de conteo primo por error de potencias; O16 necesitaría margen que domina error con ε<η; antiguos parámetros no se mezclan. **Cierre:** capítulo 40 y estado abierto.
229. **A:** preparar actualización local conservando historia. **B:** se parte del ZIP completo, no de los archivos sueltos incompletos; añadir capítulos, pruebas, índice y frontera. **Cierre:** verificar ZIP y número de ciclos; no publicar en GitHub.
230. **A:** seleccionar siguiente problema falsable. **B:** queda la banda H≈L de grandes conductores y el control firmado de B_mixto; no basta seguir reduciendo errores deterministas. **Cierre:** prioridad de correlación conjunta con fases y tipo II; sin cota uniforme positiva, sin umbral efectivo ni auditoría independiente. No se afirma trabajo posterior a esta sesión.

## Resultado acumulado de esta ronda

- Nuevas identidades exactas (36.1), (36.2), (36.3) y cotas agregadas de correcciones O(N^ε).
- Nuevo error unilateral de reconstrucción (36.7), sin pérdida N/√V; variante GRH (38.5) con N^(5/6+ε) y umbrales asimétricos; variante con dos factores polinómicos N^(17/20+ε).
- Corte conjunto por banda (P33), en balance altura constante conductor hasta N^(7/18) en la opción logarítmica, mediante agrupamiento de Möbius; banda crítica no resuelta.
- Cota inferior (39.2) incondicional para el sector rugoso de la alternativa BV. Resto compuesto y correlación espectral crítica abiertos.
- Obstrucción de paridad (39.4) y contraste con literatura; sin reivindicación de novedad externa.
- 100 ciclos de desarrollo y revisión documentados, 230 acumulados según el registro previo. El número de ciclos no equivale a un porcentaje de demostración. No se dispone de una prueba de Goldbach, ni siquiera bajo las hipótesis iniciales sin una cota adicional.
