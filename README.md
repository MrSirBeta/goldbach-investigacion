# Goldbach — investigación y migración Lean (v0.21)

**Nueva formalización en desarrollo (sin compilación confirmada).** Consultar [LEAN-README.md](LEAN-README.md), [inventario de los 53 capítulos](formalizacion/INVENTARIO.md) y [estado de la auditoría](formalizacion/ESTADO.md). Goldbach y la desigualdad O20 siguen abiertas.

---

# Goldbach — programa de investigación espectral

**Versión 0.20 · 11 de diciembre de 2026 · Investigación abierta; no es una demostración de Goldbach.**

Proyecto: estudiar Goldbach binaria mediante fórmulas explícitas de Riemann, caracteres de Dirichlet, correlaciones entre ceros y certificados de positividad. Se distingue cuidadosamente entre resultados clásicos, deducciones verificadas algebraicamente, hipótesis y heurísticas. No se reivindica originalidad de los lemas sin revisión bibliográfica especializada. La revisión alterna dos roles simulados (investigador y verificador), no agentes independientes ni una certificación formal.

## Ronda 20 — Comparacion espectral a dos escalas

Se retoma el archivo ZIP completo de v0.19; se preservan todos los archivos anteriores. Se introduce una ruta puntual alternativa, no una estimacion del complemento angular O19.

Para N par, sobre caracteres impares modulo N y bajo GRH, las sumas de ceros de $L(s,\chi^*)$ y $L(s,(\chi^2)^*)$ con pesos de Mellin $W$ y $V$ satisfacen

$$|\langle Z^W,Y^V\rangle_-|\ll_{W,V}N^{-1/4}\log^2(2N),\quad \|Y^V\|_-^2=\tfrac12J_V\log N+K_V+O_V(N^{-1/4}\log^3(2N)).$$

El peso emparejado $U(t)=2t^{1/4}W(t)$ cancela exactamente tanto el coeficiente de log N como el termino constante de las dos energias de referencia. Bajo GRH,

$$\frac{G_W(N)}N=\underbrace{\|Y^U_{\chi^2}\|_-^2-\|Z^W_\chi\|_-^2}_{\Delta_W(N)}+O_W(N^{-1/4}\log^3(2N)).$$

Objetivo O20: demostrar una cota inferior positiva uniforme para Delta_W que domine el error, por ejemplo Delta_W >= N^(-1/4+delta) para algun 0<delta<1/4. El objetivo sigue abierto. La referencia espectral no mejora el error de la identidad original de caracteres impares; su ventaja es estructural. En la variante O21, mantener la diagonal exacta y sustraer potencias pares de primos da una formula de transferencia con error O(N^(1/3) log^2 N). O22 usa la proyeccion sobre las fibras del mapa chi -> chi^2 para eliminar exactamente el sector de cuadrados en determinadas clases, sin concluir positividad en esas clases.

- [50 — Correlaciones mixtas y momento reescalado](matematica/50-correlaciones-mixtas.md)
- [51 — Comparacion de energias espectrales](matematica/51-comparacion-espectral.md)
- [52 — Proyeccion exacta sobre fibras cuadraticas](matematica/52-fibras-cuadraticas.md)
- [Registro de la ronda](iteraciones/RONDA-20.md) · [Codigo](experimentos/verificar_ronda20.py) · [Resultados](experimentos/RESULTADOS-RONDA-20.txt).

Se ejecutaron 11.434 aserciones numericas auxiliares, todas aprobadas; 255 modulos pares de 4 a 512 y 143 muestras mayores hasta 2^20. No se calcularon ceros reales en esta ronda. Se conserva la condicion GRH, no se afirma originalidad ni se dispone de una auditoria externa. Las afirmaciones historicas sobre anuncios de RH/GRH no se revalidan aqui. No se modifico GitHub.

## Ronda 19 — Certificados racionales y caracteres al cuadrado

La serie singular torcida por $e(an/q)$ admite una descomposición multiplicativa en la que aparecen denominadores $L(2s,\chi^2)$. Sus posibles polos reescalados son $s=\rho_{\chi^2}/2$. Para cada racional fijo, bajo GRH,

$$J_{a/q}(t)=\frac{\mu(q)^2}{\varphi(q)^2t^2}-\frac1{2t}+O_{q,\epsilon}(t^{-1/4-\epsilon}).$$

El residuo secundario $-1/2$ es independiente del racional. El mismo desarrollo con error $O_{q,\epsilon}(t^{-1/2-\epsilon})$ es incondicional. Las proyecciones radiales de los cuadrados espectrales son semidefinidas positivas solo en ciertas clases; no son certificados puntuales.

Bajo GRH, si $h=H/X$, $H\ge1$ y $32HQ^2\le X$, el error integrado sobre arcos de anchura $2h$ con denominadores hasta Q satisface

$$\int_{U(Q,h)}|\mathcal E|\ll Q\sqrt{XH}\log(2X)+HQ^2\log^3(2X).$$

Esto mejora el capítulo 43 al sumar sobre los numeradores antes de estimar. Con $Q=\lfloor\sqrt N/\log^2(2N)\rfloor$, $h=1/N$, se obtiene $G(N)=N\mathfrak S(N)+\mathcal R_{19}(N)+O(N/\log N)$, pero la contribución firmada restante sigue abierta. No se prueba positividad universal ni se suman los ahorros de otras rutas.

- [47 — Serie singular torcida y caracteres al cuadrado](matematica/47-serie-singular-dirichlet.md)
- [48 — Certificados locales de signo](matematica/48-certificados-racionales.md)
- [49 — Cota colectiva de arcos racionales](matematica/49-arcos-racionales-promedio.md)
- [Ronda 19](iteraciones/RONDA-19.md) · [Código](experimentos/verificar_ronda19.py) · [Resultados](experimentos/RESULTADOS-RONDA-19.txt)

La revisión bibliográfica incluye el preprint de T. Z. Liu, *The Goldbach problem and random matrix theory* (10 diciembre 2026), sobre el factor de forma de ceros de caracteres impares. Se documentan seis ciclos de revisión y 55.230 comprobaciones finitas. No se reivindica originalidad, no hay auditoría independiente ni publicación en GitHub.

## Ronda 18 — Las tres frecuencias en una transformada común

La revisión de v0.17 identifica una estructura de cuadrado en la transformada de Laplace del residuo $K_o$. Bajo RH,

$$t\mathcal K(t)=\tfrac12+(\sqrt\pi/2+Z(\log(1/t)))^2+O(t^{1/6}\log^2(2/t)),\quad Z(u)=\sum_\rho\Gamma(\rho)e^{i\gamma u}.$$

La cota $\liminf_{t\to0^+}t\mathcal K(t)\ge1/2$ es incluso incondicional por el término de la serie singular y la identidad de cuadrado. Las frecuencias de pares tienen un residuo de Abel explícito; el modo cero es positivo. La familia $\gamma/2$ pertenece a una escala menor en la transformada de la serie singular. Una perturbación artificial demuestra que estas estimaciones suavizadas no bastan para controlar coeficientes individuales.

Bajo RH, la contribución del residuo de los arcos de radio $\log^{-3}(2N)$ centrados en 0 y 1/2 es $O(N/\log N)$. El complemento firmado sigue abierto; no se ha obtenido margen puntual uniforme ni la envolvente de raíz cuadrada.

- [44 — Laplace, Mellin y residuos de Abel](matematica/44-tres-espectros-Laplace.md)
- [45 — Arcos centrados ampliados](matematica/45-arcos-centrados-ampliados.md)
- [46 — Obstrucción y objetivos](matematica/46-obstruccion-y-objetivo-espectral.md)
- [Ronda 18](iteraciones/RONDA-18.md) · [Código](experimentos/verificar_ronda18.py) · [Resultados](experimentos/RESULTADOS-RONDA-18.txt)

Se documentan seis pares de desarrollo/revisión en esta ronda. Se ejecutaron 4.129 aserciones auxiliares, con ocho ordenadas de ceros calculadas numéricamente (no certificadas) y sumas sobre primos reales. No se modifica GitHub ni se reclama originalidad o una prueba de Goldbach. Los errores de rutas distintas no se suman.

## Nueva ruta: envolvente de Goldbach análoga a Riemann (v0.17)

La propuesta de estudiar el cometa de Goldbach normalizado motiva una ruta paralela, con pesos de primos sin suavizar. Conservamos el historial de 230 ciclos de v0.16 y agregamos una nueva ronda de seis pares desarrollo/revisión, sin reinterpretar este número como progreso hacia la solución.

- [41 — Envolvente y corrección de cuadrados](matematica/41-analog-RH-Goldbach.md): la cota puntual de raíz cuadrada propuesta implica RH y Goldbach eventual. Bajo RH, se deduce de Languasco–Zaccagnini una corrección acumulada de $-4X^{3/2}/3$ para eliminar las potencias de primos. El centrado por paridad da una identidad puntual exacta y $\sum_{N\le X,2|N}K_o(N)=O(X\log^3 X)$.
- [42 — Serie singular y ceros reescalados](matematica/42-serie-singular-espectral.md): producto de Euler, posibles polos y media aditiva uniforme en frecuencias racionales.
- [43 — Descomposición angular](matematica/43-arcos-del-error-normalizado.md): bajo GRH se retiran del error los arcos estrechos de denominadores hasta $N^{1/4}$ con cota $O(N^{7/8}\log^2 N+N^{3/4}\log^4N)$. El complemento sigue abierto.
- [Registro de la ronda](iteraciones/RONDA-17.md) · [Código](experimentos/verificar_ronda17.py) · [Resultados](experimentos/RESULTADOS-RONDA-17.txt).

**Objetivo O17:** para algún $0<\delta<1/2$, demostrar $K_o(N)/\mathfrak S(N)\ge -N+N^{1/2+\delta}$ uniformemente, o la cota angular suficiente del capítulo 43. RH por sí sola no se ha demostrado suficiente. Los resultados son parciales y no se suman al ahorro de la ruta de Vaughan. El experimento llega a 4.194.304 y no es una certificación asintótica.

## Estado histórico y ruta paralela (v0.16)

230 ciclos acumulados según el registro del proyecto; 100 ciclos nuevos (131–230) de desarrollo y revisión, agrupados en diez bloques. La versión conserva todos los archivos históricos del ZIP de v0.15, pero la ruta unilateral nueva usa umbrales distintos. Se han ejecutado 63.001 grupos de comprobaciones finitas, todas las aserciones pasaron. No se han evaluado ceros reales ni certificado cotas asintóticas mediante software.

**Mejora principal bajo GRH:** con $U=\lfloor N^{1/3}\rfloor$, $V=\lceil\log^2(2N)\rceil$, agrupando factores de Euler omitidos y ceros triviales mediante ortogonalidad y utilizando una estimación L1 de la reconstrucción, el error de la ruta unilateral pasa de $N^{9/10+\epsilon}$ a $N^{5/6+\epsilon}$. Tras el nuevo recorte combinado de conductor y altura:

$$G(N)\ge D_NN\mathfrak S(N)-\mathcal Z^{\rm nuevo}_{>Q_H}(N)-O_{W,g,\epsilon}(N^{5/6+\epsilon}).$$

La desigualdad pendiente O16 es $\mathcal Z^{\rm nuevo}_{>Q_H}(N)\le D_NN\mathfrak S(N)-N^{5/6+\eta}$, para algún $0<\eta<1/6$ fijo y todo N par suficientemente grande. No está demostrada. El residuo cambia al cambiar U,V; esta mejora del error auxiliar no constituye una mejora demostrada del margen global. Se conserva una opción de dos umbrales polinómicos con exponente 17/20. O14, con sus parámetros antiguos, sigue como ruta paralela.

En una segunda ruta (RH+BV, U casi sqrt N), se ha demostrado incondicionalmente una cota inferior sublineal para el sector compuesto cuyos factores primos superan U. Queda el sector mixto. Los dos residuos no son el mismo y no se acumulan sus ahorros.

**Leer primero:** [registro 131–230](iteraciones/RONDA-16.md), [errores de Euler y paridad](matematica/36-errores-euler-paridad.md), [umbrales asimétricos](matematica/37-umbrales-asimetricos.md), [corte combinado](matematica/38-mertens-en-inductores.md), [sector rugoso y barrera de paridad](matematica/39-paridad-y-sector-rugoso.md), [auditoría y dependencias](matematica/40-auditoria-y-proximos-objetivos.md). [Resultados de las pruebas](experimentos/RESULTADOS-RONDA-16.txt).

## Estado histórico de la versión 0.15

130 ciclos documentados, incluidos 30 nuevos ciclos de desarrollo, objeción y revisión. Todos los resultados analíticos que necesitan RH o GRH se mantienen explícitamente condicionales. En la ruta de Vaughan, la desigualdad unilateral actual es

$$G(N)\ge D_NN\mathfrak S(N)-\mathcal Z_N^{\mathrm{rest}}-O_{W,g,\epsilon}(N^{9/10+\epsilon}).$$

El criterio suficiente sigue abierto: demostrar $\mathcal Z_N^{\mathrm{rest}}\le D_NN\mathfrak S(N)-N^{9/10+\eta}$ uniformemente, con 0<η<1/10 y ε<η. D_N es el peso exacto del capítulo 17. No se prueba la cota inferior global. En la ruta cuadrática alternativa, O14 pide una **cota superior firmada** del Gram residual $\mathcal C_{I,J}$ de módulos alejados y órbitas primitivas distintas, a escala $LS^2N^{-2\sigma}$ (0<σ<1/20). No se puede reemplazar por una cota inferior ni sumar las dos rutas como si fueran ganancias independientes.

**Novedades comprobadas de la ronda:** el error del fondo modular firmado se reduce de $LS^{3/2}N^\epsilon$ a $LSN^\epsilon$; las frecuencias bajas admiten cortes de conductor más altos; se retira la máscara exterior por identidad aritmética, y en la ruta cuadrática se retiran módulos cercanos y órbitas repetidas. Las pruebas discretas de derivada controlan núcleos individuales, pero no su suma conjunta. Las pruebas finitas (9.333 grupos, todas las aserciones pasaron) no certifican las cotas asintóticas ni los ceros reales. El estado de los capítulos históricos se conserva como historial; para esta ronda las definiciones vigentes son las de los capítulos 32–35.

**Leer primero:** [registro de los 30 ciclos](iteraciones/RONDA-15.md), [corte espectral y criterio unilateral](matematica/33-altura-conductor.md), [criterio de energía y frontera](matematica/34-diagonales-espectrales.md) y [auditoría de las fases](matematica/35-fases-y-barrera-global.md).

## Lectura recomendada

| Archivo | Contenido |
|---|---|
| [00-historia](matematica/00-historia.md) | Reconstrucción cronológica de las ideas del chat, desde Goldbach débil hasta los certificados |
| [01-fundamentos](matematica/01-fundamentos.md) | Notación, equivalencias, criba local y serie singular |
| [02-ceros](matematica/02-ceros.md) | Fórmula explícita, inversión de Möbius, operadores y núcleo de dos ceros |
| [03-dirichlet](matematica/03-dirichlet.md) | Caracteres, correlación conjunta, método del círculo y momentos |
| [04-certificados](matematica/04-certificados.md) | Cotas suficientes, proyecciones, errores de truncación y límites |
| [05-direccion](matematica/05-direccion.md) | Ronda nueva: identidad de paridad de caracteres y reducción escalar suave |
| [06-obstruccion](matematica/06-obstruccion.md) | Lema nuevo para el proyecto: perturbación que preserva masa por pareja y casi preserva sumas lineales, pero anula Goldbach en un N fijo |
| [07-frontera](matematica/07-frontera.md) | Resultados conocidos, obstáculos y siguientes objetivos falsables |
| [08-cota-unilateral](matematica/08-cota-unilateral.md) | Ronda 04: cota promedio bajo Montgomery fuerte y transferencia puntual bajo la conjetura de cocientes de Dirichlet |
| [09-espectro-finito](matematica/09-espectro-finito.md) | Ventana multiplicativa, fórmula explícita y truncación uniforme bajo RH |
| [10-criterio-espectral](matematica/10-criterio-espectral.md) | Separación de una contribución determinista positiva y criterio direccional |
| [11-alias-modular](matematica/11-alias-modular.md) | Poisson modular, cola de modos y objetivo finito U_N |
| [12-bloques-inferiores](matematica/12-bloques-inferiores.md) | Cotas sublineales de frecuencias bajas, bandas diagonales y zonas no estacionarias |
| [13-forma-continua-puntual](matematica/13-forma-continua-puntual.md) | Alternativa puntual por soportes, constantes inferiores |
| [14-suma-de-cosenos](matematica/14-suma-de-cosenos.md) | Fase estacionaria uniforme, suma F_N y objetivo O6 |
| [15-banda-critica](matematica/15-banda-critica.md) | Energía por bandas, Montgomery–Goldston, cotas de las colas y reducción a F_N^crit |
| [16-coherencia-modular](matematica/16-coherencia-modular.md) | Peso de solapamiento, contribución positiva modular, covarianza residual y promedio diádico |
| [17-peso-exacto](matematica/17-peso-exacto.md) | Peso exacto, variación uniforme, error RH de raíz cuadrada y objetivo sublineal O7 |
| [18-margen-casi-todos](matematica/18-margen-casi-todos.md) | Margen explícito N/2000 para la covarianza, salvo un conjunto excepcional cuantificado bajo GRH |
| [19-obstruccion-de-fase](matematica/19-obstruccion-de-fase.md) | Secuencias homométricas y límites de la información de diferencias |
| [20-arcos-cuadraticos](matematica/20-arcos-cuadraticos.md) | Mejora bajo GRH: arcos mayores en L2, conjunto excepcional O(X^1/2 log^7 X) para nuestro peso |
| [21-excepcion-aislada](matematica/21-excepcion-aislada.md) | Modelo cribado artificial con una única excepción y asintótica en los demás objetivos |
| [22-divisores-pequenos](matematica/22-divisores-pequenos.md) | Inversión de Möbius: serie singular completa en el bloque de divisores pequeños bajo GRH |
| [23-cola-mobius-primos](matematica/23-cola-mobius-primos.md) | Corte por Bombieri–Vinogradov, fondo de la cola y correlación firmada Z_Y (O8 abierto) |
| [24-tipo-ii-vaughan](matematica/24-tipo-ii-vaughan.md) | Identidad de Vaughan, evaluación de tipo I y residuo con dos factores grandes |
| [25-cotas-dispersion](matematica/25-cotas-dispersion.md) | Diagonal sublineal, factores cruzados locales y cota inferior de una rama de semiprimos |
| [26-ramanujan-local](matematica/26-ramanujan-local.md) | Factores locales como Gram de Ramanujan, truncación uniforme fuera de la diagonal |
| [27-dispersion-centrada](matematica/27-dispersion-centrada.md) | Retirada firmada del fondo bajo GRH, correlaciones mixtas y orientación por variable larga |
| [28-gram-firmado](matematica/28-gram-firmado.md) | Cota del principal local firmado en todos los bloques, incluido el balance |
| [29-ventanas-dirichlet](matematica/29-ventanas-dirichlet.md) | Ventanas de progresiones, espectro finito por módulo, objetivos O11/O12 |
| [30-conductores-pequenos](matematica/30-conductores-pequenos.md) | Energia muestreada y retirada uniforme de conductores pequenos bajo GRH |
| [31-truncacion-y-alias-dirichlet](matematica/31-truncacion-y-alias-dirichlet.md) | Ventana Gevrey, corte polilogaritmico y resonancias discretas |
| [32-gram-mertens-torcido](matematica/32-gram-mertens-torcido.md) | Gram de Ramanujan en escala diagonal bajo GRH |
| [33-altura-conductor](matematica/33-altura-conductor.md) | Retirada de máscara, selección por banda y nuevo criterio unilateral |
| [34-diagonales-espectrales](matematica/34-diagonales-espectrales.md) | Módulos próximos, inductores repetidos y criterio de energía O14 |
| [35-fases-y-barrera-global](matematica/35-fases-y-barrera-global.md) | Derivadas discretas, cotas de núcleo y rutas insuficientes |
| [36-errores-euler-paridad](matematica/36-errores-euler-paridad.md) | Correcciones agregadas por ortogonalidad y reconstrucción lineal L1 |
| [37-umbrales-asimetricos](matematica/37-umbrales-asimetricos.md) | Exponente de error 5/6 bajo GRH, opción BV y evaluación de bloques |
| [38-mertens-en-inductores](matematica/38-mertens-en-inductores.md) | Agrupamiento por inductor, corte de conductores a alturas bajas y O16 |
| [39-paridad-y-sector-rugoso](matematica/39-paridad-y-sector-rugoso.md) | Cota inferior del sector rugoso, modelos de paridad y certificado de Chen |
| [40-auditoria-y-proximos-objetivos](matematica/40-auditoria-y-proximos-objetivos.md) | Dependencias, límites de resultados y próximos objetivos |
| [Ronda 16](iteraciones/RONDA-16.md) | Ciclos 131–230, desarrollo, objeciones y pruebas ejecutadas |
| [Ronda 15](iteraciones/RONDA-15.md) | Ciclos 101–130, objeciones y pruebas reproducibles |
| [Ronda 14](iteraciones/RONDA-14.md) | Ciclos 95–100, pruebas y nueva frontera |
| [Ronda 13](iteraciones/RONDA-13.md) | Ciclos 89–94, revisión y pruebas auxiliares |
| [Ronda 12](iteraciones/RONDA-12.md) | Ciclos 84–88, pruebas y frontera O10 |
| [Ronda 11](iteraciones/RONDA-11.md) | Ciclos 76–83, desarrollo y revisión de cotas parciales |
| [Ronda 10](iteraciones/RONDA-10.md) | Ciclos 69–75, control de errores y argumentos descartados |
| [Ronda 09](iteraciones/RONDA-09.md) | Ciclos 61–68 y auditoría de las deducciones |
| [Ronda 08](iteraciones/RONDA-08.md) | Ciclos 41–60: lemas, controles y argumentos descartados |
| [Ronda 07](iteraciones/RONDA-07.md) | Ciclos 35–40 y auditoría de las nuevas cotas |
| [Ronda 06](iteraciones/RONDA-06.md) | Ciclos 28–34: desarrollo y objeciones |
| [Ronda 05](iteraciones/RONDA-05.md) | Ciclos 22–27, revisión y falsación |
| [Ronda 04](iteraciones/RONDA-04.md) | Ciclos 18–21: revisión y nueva frontera |
| [Bibliografía](referencias/BIBLIOGRAFIA.md) | Fuentes con enlaces, alcance y estado de verificación |
| [Ronda 03](iteraciones/RONDA-03.md) | Intercambio A/B, aceptación y descarte de argumentos |
| [Agentes](agentes/PROTOCOLO.md) | Reglas para futuras revisiones |
| [Experimentos](experimentos/README.md) | Código reproducible, pruebas y resultados |
| [Archivo histórico](archivo/) | Documentos anteriores sin reescribir; para la ruta activa prevalecen los capítulos 36–40 de la versión 0.16 |

## Resultado central de esta versión

Para N par, sea $a(m)=\log m$ si m es primo y 0 si no. Sea $f(m)=a(m)1_{(m,N)=1}w(m/N)$, con w suave, no negativa, simétrica y soportada dentro de (1/3,2/3). Con $F_\chi=\sum_{m=1}^{N-1} f(m)\chi(m)$ y $G_w(N)=\sum_m f(m)f(N-m)$, la ortogonalidad da exactamente

$$G_w(N)=\frac{1}{\varphi(N)}\left(\sum_{\chi(-1)=1}|F_\chi|^2-\sum_{\chi(-1)=-1}|F_\chi|^2\right).$$

El único primo del soporte que puede dividir N es N/2: si p>N/3 y p<N, el cociente entero N/p solo puede ser 2. La condición de coprimalidad excluye ese caso. Este caso **debe contabilizarse**: si N/2 es primo, Goldbach ya es verdadera, y el término diagonal eliminado puede ser $(\log(N/2))^2 w(1/2)^2$. Para otros N no hay pérdida en ese soporte. En general, la identidad se refiere al conteo restringido a coprimos y su positividad implica Goldbach.

La identidad conserva exactamente el contraste de fase relevante; no proporciona por sí sola una cota positiva. La ronda 03 demuestra además un obstáculo para deducir esa positividad solamente de sumas lineales en intervalos y progresiones.

**Siguiente objetivo:** obtener una cota unilateral sublineal para la covarianza reflejada centrada de [05-direccion](matematica/05-direccion.md), con estimaciones independientes de la conclusión. No asumirla bajo otro nombre.

## Resultado de la versión 0.4

Bajo RH y Montgomery fuerte se demuestra L5, una cota para la covarianza reflejada promediada en ventanas de longitud polinomial. No elimina excepciones individuales.

Bajo GRH y la conjetura adicional RC_D de Gou–Wang–Xu (arXiv:2611.18825), la ecuación (3.18) de ese preprint implica la desigualdad (5.4) para q=2, c=I/2, y todo N par suficientemente grande. Es una transferencia condicional, no una prueba independiente de la conjetura de cocientes ni de Goldbach. La nueva prioridad O4 es el error integrado de la correlación firmada por paridad de derivadas logarítmicas. Véase el capítulo 08 para demostraciones, alcances y referencias.

## Resultado de la versión 0.5

Bajo RH se prueba una reconstrucción uniforme de Mangoldt por una suma finita de ceros hasta altura $T=O_A(N\log N)$ con error $O_A(N^{-A})$, para todo entero $2\le m<N$. Esto resuelve la parte de truncación de O2. La ventana tiene transformada real no negativa y masa estable; no convierte por sí sola la correlación reflejada en una forma positiva.

Con el mismo peso W de v0.4 ($I=8/45$), q=2 y los ceros de zeta (no se requieren ceros de Dirichlet para esta reducción), L8–L10 separan la contribución determinista y dan P5:

$$G(N)\ge U_N+\frac{I}{10}N-O_W(\sqrt N\log^2 N+\log^4 N).$$

$U_N$ es la suma explícita (11.3) de parejas de frecuencias y $O(\log N)$ modos de Poisson. Basta $U_N\ge-IN/20$ para todo N par grande. Esta condición sigue abierta bajo RH, GRH y Montgomery. El criterio es menos exigente que la meta histórica (5.4), que se conserva en el archivo y se obtiene condicionalmente en v0.4 bajo RC_D. No se ha probado la conjetura de cocientes ni la positividad eventual desde las hipótesis iniciales.

La ruta de investigación prioritaria se concentra en el bloque estacionario de U_N, incluyendo modos no nulos y posibles degeneraciones cúbicas. Las comprobaciones de la ronda 05 son algebraicas y con frecuencias sintéticas; no calculan ceros de zeta. Consulte [la frontera](matematica/07-frontera.md) y [la ronda 05](iteraciones/RONDA-05.md). Quedan pendientes las constantes efectivas y la cobertura del intervalo finito incluso si se obtiene la positividad eventual.

## Resultado de la versión 0.6

Se completan siete ciclos de revisión (28–34), con tres capítulos nuevos. Bajo RH, L11–L14 prueban que las parejas con frecuencias bajas, las bandas cercanas a alturas iguales o conjugadas y las regiones no estacionarias con margen Y aportan conjuntamente o(N) a U_N. El núcleo restante U_N^* conserva las fases relevantes. O5 sigue abierto.

La nueva ruta no descarta sin justificación los modos de Poisson: una ventana de soporte menor que la unidad permite construir una integral de solapamiento que conserva exactamente n+r=N. Bajo RH, L15–L19 prueban que, para J=124/2835,

$$G(N)\ge F_N+JN/64-O_W(N/(\log N)^{3/2}+\sqrt N(\log N)^{14}+(\log N)^{31}).$$

F_N es la suma real de cosenos (14.2), con ceros positivos, alturas altas y comparables, fuera de la banda diagonal. La cota inferior demostrada es F_N >= -(J/64+o(1))N; aún permite cancelación total. Basta demostrar F_N >= -JN/128 uniformemente (O6) o cualquier margen lineal positivo sobre la cota inferior límite. No se requiere probar O5 para utilizar O6. No se ha demostrado ninguno de los dos objetivos a partir de las hipótesis iniciales.

Se mantiene la ruta histórica de la conjetura de cocientes (v0.4), sin considerarla demostrada. Las comprobaciones simbólicas, 8.000 centros reales y 39 integrales sintéticas están documentadas en `experimentos/RESULTADOS-RONDA-06.txt`; no se calcularon ceros de zeta. La nueva prioridad es la suma bilineal de fase no separable de (14.2); ver las derivadas al final del capítulo 14. Las constantes efectivas y la cobertura del intervalo finito siguen pendientes.

## Resultado de la versión 0.7 — antecedente

Se conservan las fórmulas anteriores y se añaden seis ciclos de revisión (35–40). Con RH, sin MC fuerte, la cola alta puede acotarse por O(N⁴ log N/H³) y las interacciones de bandas lejanas por O(log³ N). Para la baja se obtiene O(A log² N), mejorable a O(A log N + sqrt(N) log² N) bajo MC fuerte. Con extremos redondeados a potencias de dos, la nueva suma F_N^crit conserva únicamente A_N < gamma,eta <= H_N, con

- A_N ~ N/(log N)^{5/2}, o N/(log N)^{3/2} bajo MC fuerte;
- H_N ~ N (log N)^{1/2}.

Se prueba F_N=F_N^crit+O(N/sqrt(log N)). Las cotas inferiores de los bloques retirados son sublineales. La cota inferior del bloque retenido continúa siendo −(J/64+o(1))N.

El peso exacto de solapamiento d_N tiene un límite explícito d(t), de integral D=9989/6480−(32/3)log 2+(16/3)log 3≈0.007207959269514. Con el fondo modular q fijo, bajo RH para q=2 (y GRH para las estimaciones cuantitativas en q arbitrario), se demuestra

$$F_N^{\rm crit}=(\mathfrak S_q(N)D-J/64)N+C_q^c(N)+O_{q,W}(N/\sqrt{\log N}).$$

Para q=2, S_2=2, la contribución positiva es aproximadamente 0.013732497N. Además, el promedio ponderado sum F_N^crit / sum N en N pares de [X,2X] converge a esa misma constante. Este promedio no resuelve el mínimo. Basta demostrar C_2^c(N)>=−(2D−c)N para algún c>0 fijo y todos los pares suficientemente grandes para obtener Goldbach eventual; para recuperar el criterio O6 se necesita c>J/128. La cota disponible es C_2^c>=−2DN−o(N), que no ofrece margen positivo. No se ha deducido la desigualdad pendiente de RH, GRH ni MC fuerte. Los nuevos resultados se desarrollan en capítulos 15–16. Las pruebas auxiliares están en `experimentos/RESULTADOS-RONDA-07.txt`; no se calcularon ceros reales.

## Resultado de la versión 0.8 — antecedente

Se añaden veinte microciclos de desarrollo/revisión (41–60), incluidos controles y vías descartadas. Se conservan los resultados históricos y sus condiciones. La revisión no es una certificación independiente ni una auditoría total de versiones anteriores.

- **RH:** conservando $D_N=\int_0^1d_N(Nt)dt$ exacto (en lugar de su límite D), el error del término modular se reduce a $O_W(\sqrt N\log^2N)$. Se demuestra $G(N)\ge C_2^c(N)+2D_NN-O_W(\sqrt N\log^2N)$. El objetivo O7, $C_2^c(N)\ge-2D_NN+N^{1/2+\delta}$ para algún $0<\delta<1/2$, bastaría para la positividad eventual. No se ha demostrado O7.
- **GRH:** en $[X,2X]$, salvo a lo sumo $O(X^{2/3}\log^9X)$ pares, se obtiene la cota $C_2^c(N)\ge-2DN+N/2000$. Es una adaptación del método clásico del círculo al peso central del proyecto, no un récord de conjunto excepcional ni una prueba para todos los N. La cota implica O6 para esos pares.
- **Incondicional, secuencias artificiales:** dos familias de impares tienen espectros de potencia idénticos, autocorrelaciones de diferencias idénticas y las mismas marginales en todo conjunto fijo de módulos; una tiene cero representaciones en cierto objetivo y la otra N/29. Esto descarta inferencias abstractas de fase a partir de energía, pero no demuestra que RH+MC sea lógicamente insuficiente.

La próxima frontera es O7 para todos los pares grandes o una estimación unilateral de fase que descarte las excepciones que deja el capítulo 18. Las constantes efectivas y la cobertura finita permanecen pendientes. Se ejecutaron 1752 grupos de comprobaciones en `experimentos/verificar_ronda08.py`; no se calcularon ceros de zeta ni se probaron hipótesis asintóticas.

## Resultado de la versión 0.9 — antecedente

Se completan ocho ciclos de desarrollo y revisión (61–68). Los lemas L35–L38 y P13, bajo GRH, utilizan la fórmula explícita de Dirichlet, una estimación cuadrática de intervalos cortos y ortogonalidad sobre los numeradores de los arcos mayores. Permiten aumentar el corte de denominadores a $P=\sqrt X/\log^2(2X)$ y reducir la cuenta de excepciones para nuestro margen central de $O(X^{2/3}\log^9 X)$ a $O(X^{1/2}\log^7 X)$:

$$C_2^c(N)+2D_N N\ge N/2000$$

fuera de ese conjunto en $[X,2X]$. No es un récord frente a los resultados clásicos sobre Goldbach; es un refinamiento del capítulo 18. No se ha eliminado la posibilidad de excepciones aisladas.

Los lemas L39–L40 y P14 construyen pesos artificiales con criba creciente y una única excepción deliberada, aunque los restantes pares del intervalo satisfacen uniformemente la asintótica de Hardy–Littlewood adaptada al peso exacto. Se mantienen fuertes estimaciones de distribución lineal. Esto limita las inferencias abstractas a partir de promedios, sin afirmar que el modelo satisfaga RH, GRH o Montgomery ni que represente primos reales. En un experimento reproducible con Q=210 y X=420000 hay exactamente un cero en 105001 objetivos pares del conteo artificial sin peso. Los resultados auxiliares están en `experimentos/RESULTADOS-RONDA-09.txt`.

La prioridad sigue siendo O7 o una cota unilateral de fase que cubra **todos** los N excepcionales. No se ha demostrado Goldbach eventual ni universal. No hay umbral numérico efectivo ni auditoría externa de las deducciones.

## Resultado de la versión 0.10 — nueva vía aritmética

Se añaden siete ciclos de revisión (69–75) y dos capítulos. El objetivo O7 se mantiene abierto. No se vuelve a estimar solamente el tamaño del conjunto excepcional: se utiliza la identidad aritmética exacta $\Lambda(n)=\sum_{d\mid n}\mu(d)\log(n/d)$ en uno de los dos factores, manteniendo el otro como peso estrictamente primo. Para el peso exacto de los capítulos 16–17,

$$R_\star(N)=P_Y(N)+T_Y(N).$$

Bajo GRH, los divisores pequeños hasta $Y=\lfloor N^{1/3}\rfloor$ aportan

$$P_Y(N)=D_N N\mathfrak S(N)+O_{W,\varepsilon}(N^{5/6+\varepsilon}).$$

La prueba utiliza la evaluación uniforme en N de las sumas de Möbius ponderadas por $1/\varphi(d)$, su producto de Euler y la fórmula explícita para primos en progresiones. Bajo RH y el teorema incondicional de Bombieri–Vinogradov, para cualquier A fijo puede elegirse $Y=\lfloor\sqrt N/(\log N)^B\rfloor$ y obtener error $O_{W,A}(N/(\log N)^A)$ en ese mismo bloque. No se atribuye al conteo total esta estimación del bloque pequeño.

El fondo de la cola se retira mediante la cota de Mertens bajo RH, con error $O_{W,\varepsilon}(N^{1+\varepsilon}/\sqrt Y)$. La correlación firmada que resta, $Z_Y(N)$, está definida en (23.3); sólo utiliza factores complementarios impares y coprimos con N. Con el primer corte, bajo GRH,

$$C_2^c(N)+2D_N N=D_N N\mathfrak S(N)+Z_Y(N)+O_{W,\varepsilon}(N^{5/6+\varepsilon}).$$

Bastaría la cota unilateral O8: $Z_Y(N)\ge-D_NN\mathfrak S(N)+N^{5/6+\eta}$, con $0<\eta<1/6$, para todos los pares grandes (o para los que deja P13). **No se ha demostrado O8**. El nuevo error es mayor que el de O7; el beneficio es aislar una interacción específica de Möbius y primos, no mejorar la cota inferior total. P13 sigue siendo la mejor cota excepcional desarrollada en este repositorio.

Se ejecutaron 3000 comprobaciones exactas racionales de coeficientes de Euler, 11999 identidades de inversión de Möbius en punto flotante y 48 casos (N,Y) para 24 N pares con primos y divisores reales, usando el peso límite d, no la ventana exacta. Todas las aserciones implementadas pasaron. Se registraron las variaciones de P_Y respecto al término principal; no se toman como prueba de la asintótica. Véanse `experimentos/RESULTADOS-RONDA-10.txt` y `iteraciones/RONDA-10.md`. Sin cálculo de ceros reales, auditoría externa, prueba universal ni umbral efectivo.

## Resultado de la versión 0.11 — cotas parciales de tipo II y criba superior

Se añaden ocho ciclos (76–83). La identidad clásica de Vaughan separa la cola en dos términos de tipo I y un residuo de tipo II. Bajo RH y BV incondicional, para cada A>0, escogiendo B suficientemente grande y U=V=floor(N^(1/4)/log^(B/2) N), se obtiene

$$R_\star(N)=D_NN\mathfrak S(N)+\mathcal B_{U,V}(N)+O_{W,A}(N/(\log N)^A).$$

La suma firmada (24.7) utiliza sólo d>U, k>V, (dk,N)=1, con d,k<N/min(U,V), y peso no negativo beta_V(k). Bajo GRH, U=V=floor(N^(1/5)) permite un error O(N^(9/10+epsilon)); éste es mayor que el N^(5/6+epsilon) de v0.10. El beneficio es estructural. La cota diagonal de la dispersión de tipo II aporta O(N^(7/8+epsilon)) en el corte RH+BV, y O(N^(9/10+epsilon)) en el corte GRH. No se ha probado una cota suficiente para los términos cruzados (25.2); sus factores locales (25.4) descartan el supuesto de independencia automática.

En una ruta distinta, se agrupa la cola original T_Y por enteros n=pk con primo p>Y=N^(1/3) (redondeado) y cofactor k<=L<=N^(1/4). Se prueba incondicionalmente

$$0\ge T_Y^{\rm chico}(N;L)\ge -C_W N\mathfrak S(N)\log(2L)/\log N.$$

Sólo aportan los cofactores que son potencias de primos. Los de exponente >=2 dan O(N S(N)/log N)=o(N), como también da o(N) toda la rama para L=(log N)^A fijo. Para delta>0 suficientemente pequeño y fijo, L=floor(N^delta), la cancelación de esta rama consume a lo sumo un cuarto del término principal D_N N S(N). Bajo GRH queda la cota parcial

$$G(N)\ge\tfrac34D_NN\mathfrak S(N)+T_Y^{\rm resto}(N)-O_{W,\epsilon}(N^{5/6+\epsilon}).$$

El resto sigue abierto; no se afirma que sea no negativo. No se acumulan los ahorros de las dos reorganizaciones del mismo residuo. No se ha mejorado la cota global ni P13. O7–O9 permanecen abiertos. Se comprobaron 25.000 identidades de Vaughan, 1.000 correcciones racionales de phi, 200 identidades de Mertens restringida, 1.701 factores locales, 2.000 identidades de la rama grande-primo/cofactor pequeño, 12 casos ponderados (tres identidades cada uno) y seis identidades Gram. Todas las aserciones implementadas pasaron, con peso triangular de ensayo, no d_N. No se han calculado ceros reales ni verificado las estimaciones asintóticas mediante esos experimentos.

## Estado de publicación

Paquete local preparado para el repositorio público `MrSirBeta/goldbach-investigacion`. La sesión de navegador de otro chat no está disponible en esta sesión; no se ha realizado ningún push con esta versión. No incluye credenciales, datos personales ni una licencia elegida sin autorización.

## Actualización v0.12 — correlaciones locales explotadas explícitamente

El capítulo 26 obtiene una serie absolutamente convergente de Ramanujan para el factor conjunto de cada pareja distinta, con truncación O(R^(-1/2) N^ε), incondicional. El capítulo 27 construye un modelo modular y retira su contribución firmada de Möbius con error O(N^(19/20+ε)) bajo GRH. La orientación de la suma puede variar por bloque, usando la variable larga para el promedio.

Para las correlaciones residuales de dos formas primas, (27.7) separa la desviación respecto del factor local completo, con error O(N^ε(R sqrt N + R² + L/sqrt R)). Ese error tiene ahorro de potencia si L≥N^(1/2+δ) y se escoge R=N^κ adecuadamente. Esto no controla la desviación misma: O10 y los bloques casi balanceados permanecen abiertos. No hay nueva cota inferior global ni una prueba de Goldbach. Se ejecutaron 7.430 comprobaciones exactas de identidades auxiliares (ronda 12). Se mantienen 88 ciclos documentados de roles simulados y no se publica en GitHub.


## Actualización v0.13 — Gram firmado y ventanas adaptadas al módulo

Bajo GRH, se obtiene una cota uniforme para el principal local cruzado firmado, O(LS^(3/2) N^ε), conservando Möbius en la variable interior. La cota funciona en L≈S≈sqrt(N) y no utiliza la estimación mixta (27.5). La desviación real de parejas de primos sigue abierta: (28.6) no acota la energía real por sí sola.

En capítulo 29 se selecciona exactamente un entero de la progresión mediante una ventana suave de ancho u. Bajo GRH se obtiene una reconstrucción espectral de los bloques con corte T_u=(N/u)N^κ (para κ>0 fijo), de orden N^(1/2+κ) en balance. El error L2 cuadrático está acotado por LS² N^ε(1/S+1/L+1/sqrt(N)). No se promedian enteros objetivo ni se supone independencia de ceros. O11 y O12 son condiciones suficientes abiertas, y (29.7) conserva una ruta unilateral sin exigir toda la cancelación de energía. No se modifica el conjunto excepcional P13, no se mejora la cota inferior global ni se obtiene Goldbach eventual. Se ejecutaron 5037 grupos de comprobaciones auxiliares, todos con aserciones satisfechas. Total de ciclos documentados de roles simulados: 94. No hay auditoría independiente ni publicación remota.


## Actualizacion v0.14 — conductores pequenos y corte Gevrey

Bajo GRH, L62 prueba la cota de energia muestreada O(N log^2 N) para una funcion L individual con ventanas de ancho u. L63 y P24 deducen que el residuo firmado de conductores q<=Q aporta a lo sumo O_epsilon(Q N^(1+epsilon)/sqrt(S)) por bloque. Con Q=S^(1/4) se retiran conductores hasta N^(1/8) en balance con error O(N^(7/8+epsilon)), y el error total de (30.7) es O(N^(19/20+epsilon)). El corte alternativo Q=max(1,floor(sqrt(S)N^(-1/10))) conserva el exponente 9/10, y alcanza N^(3/20) en balance.

L64/P25 obtienen un corte uniforme T_u=C_A(N/u)log^2(2N) con error O_A(N^-A) por caracter mediante una ventana Gevrey fija. L65/L66 distinguen la fase de centro de la fase exacta y las resonancias de muestreo: incluso signos opuestos pueden producir modos estacionarios no nulos. O13 (cota superior unilateral de la suma restante de conductores grandes) sigue abierta. No hay mejora de la cota inferior global, ni de P13, ni prueba de Goldbach. Se ejecutaron 3.049 grupos de pruebas auxiliares; todas las aserciones pasaron. Total historico: 100 ciclos documentados de roles simulados, no revisiones independientes. No se han calculado ceros reales ni auditado de nuevo todos los capitulos. Publicacion remota pendiente.
