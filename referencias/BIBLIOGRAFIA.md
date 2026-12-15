# Referencias y alcance

Consultas del 09-12-2026. Los enlaces se ofrecen para que se puedan auditar las fuentes. Consultamos páginas de instituciones/editoriales, resúmenes y repositorios; no reproducimos todas las pruebas ni certificamos código Lean.

## Prioridad alta: precedentes directos

1. A. Languasco, A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, Mathematika (1996). DOI: https://doi.org/10.1112/S0025579300011827 . Registro de la Universidad de Padua: https://hdl.handle.net/11577/122141 . GMC(theta) y conjunto excepcional en intervalos cortos. El resumen permite verificar la hipótesis y el alcance; la demostración completa queda por revisar.
2. N. Kandhil, A. Languasco, P. Moree, *Pair correlation of zeros of Dirichlet L-functions: a possible path towards the conjectures of Chowla, Elliott-Halberstam and Montgomery*, Math. Ann. 394, 43 (13-02-2026). https://doi.org/10.1007/s00208-026-03383-y . Correlaciones cruzadas y estimaciones de distribución en progresiones; no resuelve Goldbach. Consultada la introducción y el resumen editorial.
3. J. Li, J. Liu, *A Conditional Proof of the Goldbach Conjecture* (anuncio 13-11-2026, Shandong University). https://mrc.sdu.edu.cn/english/info/1018/1514.htm . Resultado condicionado a GRH más hipótesis espectral R o S; extracción con caracteres impares. La nota no sustituye la lectura del manuscrito.
4. L. Fu, *The Li–Liu spectral hypotheses in Lean* (noviembre 2026). https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean . Reporte del autor: R refutada formalmente, S abierta. No se ejecutaron Lean ni los chequeos de este repositorio.
5. Proyecto comunitario `goldbach-spectral-bridge`, estado publicado 09-12-2026. https://shoal.club/shoal/goldbach-spectral-bridge . Reporta criterios y resultados parciales relativos a S. Tratar como estado de un proyecto de investigación, no como validación independiente de toda la teoría.
6. G. Bhowmik, K. Halupczok, K. Matsumoto, Y. Suzuki, *Goldbach representations in arithmetic progressions and zeros of Dirichlet L-functions*, Mathematika 65 (2019), 57–97. https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/gautami_bhowmik/Publications/gap.pdf . Resultados sobre promedios y ceros de L. Lectura del resumen; pendiente auditoría de teoremas y rangos.

## Fórmulas explícitas, correlaciones, contexto

7. A. Languasco, A. Zaccagnini, *A Cesàro average of Goldbach numbers*, Forum Math. 27 (2015), 1945–1960. https://arxiv.org/abs/1206.0251 . Fórmula explícita con peso normalizado k>1, no puntual. DOI: https://doi.org/10.1515/forum-2012-0100 .
8. H. L. Montgomery, *The pair correlation of zeros of the zeta function*, Proc. Sympos. Pure Math. 24 (1973), 181–193. Desarrollos y formulación en D. A. Goldston, *Notes on Pair Correlation of Zeros and Prime Numbers*, https://arxiv.org/abs/math/0412313 .
9. D. A. Goldston, H. L. Montgomery, *Pair correlation of zeros and primes in short intervals* (1987). Relación entre correlación y varianza de conteos en intervalos cortos, no identidad de correlación aditiva reflejada. Véanse las notas del punto 8 y la introducción del punto 2.
10. Z. Rudnick, P. Sarnak, *Zeros of principal L-functions and random matrix theory*, Duke Math. J. 81 (1996), 269–322. Anuncio de resultados n-nivel: https://www.math.tau.ac.il/~rudnick/papers/RudnickSarnakCRAS1994.pdf . Correlaciones para clases restringidas de funciones test, no uniformidad automática de nuestros núcleos.
11. T. Oliveira e Silva, S. Herzog, S. Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4 · 10^18*, Math. Comp. 83 (2014), 2033–2060. https://doi.org/10.1090/S0025-5718-2013-02787-1 . Verificación publicada; no se usa como prueba más allá de su rango.
12. H. A. Helfgott, *The ternary Goldbach conjecture is true*, https://arxiv.org/abs/1312.7748 . Precedente para Goldbach débil. Referencia de contexto.
13. Clay Mathematics Institute, *Millennium Prize Problems Update*, 04-12-2026. https://www.claymath.org/news/millennium-prize-problems-update/ . Reconoce anuncio de prueba formal de RH el 20-11-2026 y proceso de evaluación. M. Rubinstein, University of Waterloo, https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ , documenta anuncio RH/GRH y comprobaciones. No se ha reproducido esa prueba en este proyecto; las reducciones mantienen las premisas explícitas.

## Herramientas clásicas utilizadas

Ortogonalidad de caracteres, teorema chino del resto, fórmula explícita de von Mangoldt, suma parcial, Parseval, Hausdorff–Young, gran criba multiplicativa y desigualdad de Bernstein. Se han incluido las deducciones algebraicas necesarias en las notas; quedan por incorporar referencias de manual precisas para fórmulas explícitas truncadas y cotas uniformes. No se declara originalidad de identidades estándar ni de los lemas de esta investigación sin una búsqueda exhaustiva.

## Ronda 04: fuentes añadidas

14. H. Gou, V. Y. Wang, M. W. Xu, *Landau’s problems through ratios of L-functions*, preprint 13-11-2026, https://arxiv.org/abs/2611.18825 . Se consultaron hipótesis 1.1, teorema 1.1 y secciones 3.1–3.5, en especial (3.3), (3.12), (3.18), (3.24). La hipótesis RC_D es adicional a GRH; no se afirma haber comprobado toda la prueba.
15. A. Languasco, A. Perelli, *Pair correlation of zeros, primes in short intervals and exponential sums over primes*, J. Number Theory 84 (2000), 292–304, https://doi.org/10.1006/jnth.2000.2511 ; resumen institucional https://research.unipd.it/handle/11577/2457531 . Para la implicación Goldston–Montgomery en longitudes polinomiales usada en L5.

## Ronda 05

16. Fórmula explícita clásica de von Mangoldt: notas de KTH, *Prime Numbers*, sección 8, https://www.math.kth.se/math/GRU/2008.2009/SF2724/primenumbers.pdf . Para L7 se utiliza su versión suavizada por Mellin, con la derivada de la corrección de ceros triviales. El argumento específico y las cotas de truncación están desarrollados en capítulo 09. Referencia adicional para conteo de ceros: E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, 2.ª edición, revisada por D. R. Heath-Brown, capítulo 9.
17. Se volvió a consultar el registro arXiv de Gou–Wang–Xu, https://arxiv.org/abs/2611.18825 , y el resumen institucional de Languasco–Perelli, https://research.unipd.it/handle/11577/122141 . Los primeros anuncian asintóticas condicionadas a cocientes; los segundos obtienen control del conjunto excepcional, no su vacuidad. No se auditó íntegramente ninguna de las dos pruebas en esta ronda.
18. Se volvió a consultar el comunicado de Clay del 04-12-2026 (referencia 13), que reconoce el anuncio de RH y describe la evaluación y comprensión aún en curso. RH se conserva como premisa explícita; no se deriva GRH de RH ordinaria. No se reivindica novedad científica de L6–L10, ni se ha buscado exhaustivamente una formulación idéntica en la literatura.

## Ronda 06 — estimaciones oscilatorias y conteo local

19. Universidad de Bonn, notas *Oscillatory Integrals and Stationary Phase*, sección 4, lema 4.21 (van der Corput con amplitud), https://www.math.uni-bonn.de/ag/ana/WiSe1415/V4B5_notes.pdf . Se consultó el extracto del lema, no se auditó todo el documento. Se usa en L12 para derivadas de orden dos y tres, con amplitud de variación acotada.
20. Riemann–von Mangoldt, error O(log T) y conteo local O((d+1)log T). Además del manual de Titchmarsh citado en 16, véase el apéndice B, teorema B.1 de *Riemann and his zeta function*, Morfismos 9 (2005), https://math-sites.uncg.edu/number-theory/wp-content/uploads/sites/6/2018/01/rie.pdf . Se usa la cota superior del conteo, no una asintótica para cada intervalo unitario.
21. J. Pintz, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem*, Acta Arith. 210 (2023), 53–94, DOI https://doi.org/10.4064/aa220728-31-3 . El resumen editorial se refiere a una fórmula aproximada de la contribución de arcos mayores con ceros excepcionales generalizados. No establece nuestra cota puntual O6 ni se presenta como una demostración de Goldbach. Precedente relevante para comparar métodos espectrales; falta lectura completa.
22. L18 incluye una deducción directa de fase estacionaria de orden dos a partir del cambio exacto de fase, la integral de Fresnel y la regularidad específica de W. No se atribuye originalidad a esta técnica clásica. Las pruebas se incluyen en los capítulos 12–14; los resultados computacionales de la ronda no sustituyen la revisión externa. No se hizo una nueva auditoría de los anuncios de 2026 archivados en versiones anteriores; RH sigue siendo una premisa explícita.

## Ronda 07

- Goldston, Gonek, Özlük, Snyder, *On the Pair Correlation of Zeros of the Riemann Zeta-Function*, Proc. London Math. Soc. 80 (2000), 31–49. https://doi.org/10.1112/S0024611500012211. Consultado el resumen para distinguir los rangos demostrado y conjetural de la función de pares.
- Kandhil, Languasco, Moree, *Pair correlation of zeros of Dirichlet L-functions: a possible path towards the conjectures of Chowla, Elliott-Halberstam and Montgomery*. https://doi.org/10.1007/s00208-026-03383-y. Introducción, (2)–(3). La cota de Montgomery–Goldston se usa en el rango N<=U<=N²; la cota para sqrt(N)<=U<=N se condiciona a la versión fuerte de Montgomery. No se supone ni se demuestra dicha conjetura.
- Languasco–Perelli (1996), https://doi.org/10.1112/S0025579300011827: se volvió a contrastar el resumen institucional; bajo GRH y una hipótesis de correlación conjunta se obtienen cotas del conjunto excepcional en intervalos cortos, no su desaparición. No se utiliza como prueba puntual en esta ronda.

## Referencias de la ronda 08

- H. L. Montgomery y R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge, 2007, Teorema 13.7 (estimaciones uniformes para theta(x,chi) bajo GRH). Es el insumo estándar de (18.1); la expansión por caracteres y los cálculos de arcos se desarrollan en capítulo 18.
- *The prime number theorem for primes in arithmetic progressions at large values*, Q. J. Math. 74 (2023), p. 1505 ss., https://academic.oup.com/qjmath/article/74/4/1505/7240642 . Corolario 4.4: versión explícita condicionada en su rango. No se trasladan sus constantes a un umbral efectivo del proyecto.
- L. Grimmelt y G. Bhowmik, *The exceptional set of the Goldbach problem*, https://arxiv.org/abs/2607.27282 . Contexto histórico y alcance de las estimaciones del conjunto excepcional. El exponente de capítulo 18 no se reivindica como récord.
- A. Languasco y A. Perelli, *On Linnik's theorem on Goldbach numbers in short intervals and related problems*, Ann. Inst. Fourier 44 (1994), 307–322, https://www.numdam.org/item/AIF_1994__44_2_307_0/ . Contexto: existencia de números de Goldbach en intervalos cortos no implica todos los pares.

Las fuentes se consultaron para delimitar los métodos clásicos; no se realizó una revisión exhaustiva de originalidad o una auditoría formal de todas las versiones anteriores.

## Ronda 09

- A. Languasco y A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, Mathematika 43 (1996), 349–361. DOI: https://doi.org/10.1112/S0025579300011827 . Resumen institucional: https://research.unipd.it/handle/11577/122141 . Antecedente de la hipótesis de correlación conjunta para conjuntos excepcionales; no se usa su resultado como prueba de P13.
- G. Bhowmik y L. Grimmelt, *The exceptional set of the Goldbach problem*, Analysis Mathematica 52 (2026), 767–808, publicado el 23 de septiembre de 2026. https://doi.org/10.1007/s10476-026-00191-z . Consultado el resumen y las referencias para contextualizar resultados conocidos, no una auditoría del artículo completo.
- H. Davenport, *Multiplicative Number Theory*, y H. L. Montgomery y R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, capítulo 12: fórmula explícita y conteo local de ceros de Dirichlet. P13 deriva la estimación L2 a partir de estas entradas clásicas.
- C. McDiarmid, *On the method of bounded differences*, en *Surveys in Combinatorics 1989*, London Mathematical Society Lecture Note Series 141, pp. 148–188. Desigualdad de concentración utilizada en L40.


## Ronda 10

- E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, 2.ª ed., Teorema 14.25(c): consecuencia clásica de RH para la función de Mertens. Se contrastó con la introducción de Hu et al., *On a Mertens-type conjecture for number fields*, DOI https://doi.org/10.1017/S0305004124000306 , y la deducción por sumación parcial está desarrollada en L42.
- K. S. Kedlaya, *Analytic Number Theory*, MIT 18.785 (2007), notas sobre Bombieri–Vinogradov: https://kskedlaya.org/18.785/bombieri.pdf . Para la forma maximal de BV, véase también Davenport, *Multiplicative Number Theory*, capítulo del teorema de Bombieri–Vinogradov, y https://mathworld.wolfram.com/Bombieri-VinogradovTheorem.html . En L44 se especifica la forma utilizada y la retirada de potencias; no se atribuye BV a GRH.
- *The prime number theorem for primes in arithmetic progressions at large values*, Q. J. Math. 74 (2023), 1505 ss., https://academic.oup.com/qjmath/article/74/4/1505/7240642 . Entrada para la cota uniforme GRH (teorema 4.3 y corolario 4.4); no se importan constantes numéricas.
- D. A. Goldston y C. Y. Yıldırım, *Higher correlations of divisor sums related to primes II: variations of the error term in the prime number theorem*, Proc. London Math. Soc. 95 (2007), 199–247, https://doi.org/10.1112/plms/pdm010 . Antecedentes sobre aproximaciones mediante divisores y correlaciones mixtas. No se afirma que sus sumas truncadas sean exactamente P_Y ni que resuelvan O8. Falta una revisión exhaustiva de originalidad.
- A. Languasco y A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem* (1996), https://doi.org/10.1112/S0025579300011827 . Contrastado de nuevo el resumen institucional: bajo GRH y GMC(theta), E(X,X^(2theta)) es O_epsilon(X^epsilon); esto no implica ausencia de excepciones. No se modifica P13 ni se reivindica un récord de conjunto excepcional.


## Ronda 11

- Kevin Ford, *Sieve Methods Lecture Notes*, Spring 2023, Theorems 2.5 and 2.7, pp. 19–22. https://ford126.web.illinois.edu/sieve2023.pdf . Verificado el enunciado y la prueba del teorema 2.5 en las páginas 19–20: cota superior de dos formas lineales primitivas admisibles, constante dependiente sólo del número de formas, con serie singular explícita. El teorema 2.7 da Brun–Titchmarsh. Aplicados en L49 y L51; no proporcionan una cota inferior de dos primos.
- Identidad clásica de Vaughan (derivada directamente por convolución en L46); para el contexto de las sumas de tipo I y II, A. Granville, *An alternative to Vaughan’s identity*, https://dms.umontreal.ca/~andrew/PDF/RevisedVaughanId.pdf . Referencia de contexto, no se aplica su teorema de dispersión al problema puntual.


## Ronda 12

- Lynnelle Ye, *Bounding sums of the Möbius function over arithmetic progressions*, arXiv:1406.7326v1 (2014), https://arxiv.org/abs/1406.7326 . Se verificó el teorema 1.1, p. 4, directamente en https://arxiv.org/pdf/1406.7326 . Proporciona bajo GRH la entrada uniforme de Mertens utilizada en L54; se emplea sólo su consecuencia débil O_ε(x^(1/2+ε)). No se auditó íntegramente la prueba.
- P. Gao y L. Zhao, *Mean squares of quadratic twists of the Möbius function*, J. Number Theory 247 (2023), 1–14, https://doi.org/10.1016/j.jnt.2022.12.007 . Contexto sobre GRH y Mertens torcido; no se usa una evaluación de momentos de este artículo para O10.
- Se utilizan también la fórmula explícita GRH para primos en progresiones y Brun–Titchmarsh, ya referenciados en rondas 10–11. Las identidades de Ramanujan y la cota de cola se derivan en L52–L53. No se reivindica novedad de estos métodos en la literatura.


## Ronda 13

- Lynnelle Ye, arXiv:1406.7326 (2014), entrada uniforme (27.1), reutilizada en L58; no se reclama una nueva estimación de Mertens.
- *Dirichlet L-function*, Encyclopedia of Mathematics, https://encyclopediaofmath.org/wiki/Dirichlet_L-function . Fórmula explícita para caracteres primitivos, ortogonalidad y conteo de ceros; se consultó la entrada para L60. Se usa integración por partes con test suave y se restan explícitamente los factores de Euler omitidos.
- NIST DLMF, §25.15, https://dlmf.nist.gov/25.15 . Ceros triviales y función de Dirichlet. Las estimaciones del test y de la cola de ordenadas se desarrollan en L60.
- Languasco–Perelli (1996), https://doi.org/10.1112/S0025579300011827 , resumen institucional https://research.unipd.it/handle/11577/122141 . Consultado de nuevo; su hipótesis de correlación conjunta con pesos de Gauss tiene un módulo q común y conduce a resultados de excepciones, no a O12, que acopla diferentes módulos y ventanas dependientes del producto. No se atribuye a ese trabajo una cota puntual universal.

No se ha auditado de forma independiente el conjunto histórico de demostraciones ni la originalidad de los nuevos pasos.


## Ronda 14

- M. A. Bennett, G. Martin, K. O'Bryant, A. Rechnitzer, *Counting zeros of Dirichlet L-functions*, Mathematics of Computation 90 (2021), 1455–1482. https://doi.org/10.1090/mcom/3599 . Se verifico el resumen AMS con la cota explicita de conteo; se usa unicamente la consecuencia clasica de conteo local O(log(q(|t|+2))). No se audito el articulo completo. Para zeta se usa Riemann–von Mangoldt clasico.
- Las pruebas de muestreo y regularidad Gevrey de esta ronda estan desarrolladas en los capitulos 30 y 31; no se atribuye originalidad bibliografica a esas tecnicas.


## Ronda 15 (10-12-2026)

- P. Gao y L. Zhao, *Mean squares of quadratic twists of the Möbius function*, J. Number Theory 247 (2023), 1–14, https://arxiv.org/abs/2212.09241 ; introducción de la versión de revista https://www.sciencedirect.com/science/article/abs/pii/S0022314X23000094 . Entrada clásica de Mertens torcido bajo GRH; se usa la forma polinómicamente uniforme (32.1), no la evaluación de momentos del artículo. Se explicita su deducción débil por Perron en L67, usando la cota clásica de recíprocos de L fuera de la línea crítica.
- L. Ye, *Bounding sums of the Möbius function over arithmetic progressions*, https://arxiv.org/abs/1406.7326 . Antecedente del control uniforme de Möbius; ya utilizado en rondas 12–14. No confundir la estimación de una clase individual con Parseval multiplicativo de (32.3).
- Noam D. Elkies, *Math 259: Exponential sums III: the van der Corput inequalities*, https://people.math.harvard.edu/~elkies/M259.06/vdc.pdf . Se verificaron las desigualdades II y III en p. 1 (texto y captura); se aplican en L75 tras separar niveles de derivadas y normalizar Φ/(2π). Son cotas de sumas discretas, no de integrales; no se deduce una cota global de ceros.
- A. Languasco y A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, Mathematika 43 (1996), 349–361, https://hdl.handle.net/11577/122141 , DOI https://doi.org/10.1112/S0025579300011827 . Verificado el resumen institucional con hipótesis GMC(θ) y cota O_ε(X^ε) de excepciones. No se atribuye al artículo O14.
- Clay Mathematics Institute, *Millennium Prize Problems Update*, 04-12-2026, https://www.claymath.org/news/millennium-prize-problems-update/ . Consultado el comunicado oficial: reconoce anuncio de RH y describe evaluación y comprensión posteriores. No se usa como certificación de la prueba ni de GRH. Las hipótesis se mantienen expresas.

No se pretende originalidad bibliográfica ni auditoría completa de las pruebas o referencias anteriores.


## Ronda 16 (10-12-2026)

- Kevin Ford, *Sieve Methods Lecture Notes*, https://ford126.web.illinois.edu/sieve2023.pdf , teorema 2.5, pp. 19–20. Se revisaron ambas páginas; constante dependiente sólo del número de formas. Aplicación al sector rugoso en P34, no una asintótica.
- Kevin Ford y James Maynard, *On the theory of prime producing sieves*, https://arxiv.org/abs/2407.14368 (2024). Resumen consultado; contexto sobre necesidad y alcance de rangos de tipo I/II. No se invoca un resultado específico no auditado para nuestros pesos.
- Terence Tao, *A general parity problem obstruction*, https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ (2014). Discusión de barrera de paridad para problemas aditivos, incluido Goldbach y Chen.
- Alexander P. Mangerel, *On a Goldbach-Type Problem for the Liouville Function*, IMRN 2024, no. 16, https://academic.oup.com/imrn/article/2024/16/11865/7704606 . Se consultó la estrategia y se distingue la correlación de λ de la correlación restringida a primos; no se deduce Goldbach.
- A. Languasco y A. Perelli, referencia 1; resumen institucional https://research.unipd.it/handle/11577/122141 reconsultado. GMC(θ) bajo GRH implica O_ε(X^ε) excepciones en intervalos de longitud X^(2θ); no se deduce una cota puntual sin excepción.

Las noticias y preprints históricos sobre RH/GRH y demostraciones condicionales no se reauditaron en esta ronda. RH y GRH se usan exclusivamente como premisas explícitas. No se atribuye originalidad a los nuevos lemas sin revisión especializada.

## Ronda 17: analogía con RH

- A. Languasco y A. Zaccagnini, *The number of Goldbach representations of an integer*, Proc. AMS (2012), https://arxiv.org/abs/1011.3198. Fórmula acumulada bajo RH; abstract del autor e institucional consultados.
- G. Bhowmik e I. Z. Ruzsa, *Average Goldbach and the Quasi-Riemann Hypothesis*, Anal. Math. 44 (2018), https://arxiv.org/abs/1711.06442; G. Bhowmik y K. Halupczok, *Asymptotics of Goldbach Representations*, https://arxiv.org/abs/1809.06920. Equivalencia acumulada con RH (Theorem 2 de la segunda referencia).
- D. A. Goldston y A. I. Suriajaya, *A singular series average and the zeros of the Riemann zeta-function*, Acta Arith. 200 (2021), 71–90, https://arxiv.org/abs/2007.16099. Contexto de los polos de la serie singular.
- A. Languasco y A. Zaccagnini, *A Cesàro average of Goldbach numbers*, Forum Math. 27 (2015), https://arxiv.org/abs/1206.0251. Solo se utiliza la forma del término doble de ceros de su fórmula suavizada.
- A. Languasco y A. Perelli, *On Linnik’s theorem on Goldbach numbers in short intervals and related problems*, Ann. Inst. Fourier 44 (1994), DOI 10.5802/aif.1399. El resultado RH de ventanas de orden log² es más fuerte que nuestra deducción directa de (41.6).
- A. Languasco y A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach’s problem*, Mathematika 43 (1996), https://research.unipd.it/handle/11577/122141. La hipótesis GMC controla excepciones, no demuestra positividad universal.
- J. Pintz, *A new explicit formula in the additive theory of primes with applications I*, Acta Arith. 210 (2023), DOI 10.4064/aa220728-31-3. Fórmula aproximada de arcos mayores, no fórmula completa sin residuo.

Se consultaron fichas y extractos de estas fuentes. Las deducciones de esta ronda no se reivindican como originales; no se realizó una auditoría bibliográfica exhaustiva.

## Ronda 18: tres familias de frecuencias

- A. Languasco y A. Zaccagnini, *A Cesàro average of Goldbach numbers*, https://arxiv.org/abs/1206.0251 , ecuaciones (12)–(15), lema 1. Se utiliza la fórmula explícita de Laplace y Stirling; no se diferencia el error del promedio para obtener un conteo puntual.
- D. A. Goldston y A. I. Suriajaya, *A singular series average and the zeros of the Riemann zeta-function*, https://arxiv.org/abs/2007.16099 , lemas 2.1–2.2, argumento de desplazamiento bajo RH. La fórmula de Laplace ponderada de 44.3 se deduce del producto; no se asume simplicidad de ceros.
- A. Languasco y A. Zaccagnini, *The number of Goldbach representations of an integer*, https://arxiv.org/html/1011.3198v1 , lema 1 (Languasco–Perelli), cota cuadrática uniforme en arcos centrados bajo RH. La entrada se usa en 45.2; la estimación de Lambert se desarrolla en 45.2 del repositorio.
- A. Languasco y A. Perelli, *Pair correlation of zeros, primes in short intervals and exponential sums over primes*, DOI 10.1006/jnth.2000.2511, https://www.research.unipd.it/handle/11577/2457531 . Contexto de Montgomery, no una cota sobre el complemento firmado.
- G. Bhowmik y J.-C. Schlage-Puchta, *Meromorphic Continuation of the Goldbach generating function*, https://arxiv.org/abs/1002.4806 , antecedente sobre frontera natural de la serie con Mangoldt; no se importa una frontera natural para el residuo de primos impares. El registro de Ronda 18 usa residuos de Abel, no una continuación al otro lado de Re s=1.

No se reivindica novedad bibliográfica ni revisión independiente de todas las pruebas. Se mantienen RH y GRH como hipótesis explícitas.


## Referencias consultadas en la ronda 19

- A. Languasco y A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, Mathematika 43 (1996), 349–361. DOI: https://doi.org/10.1112/S0025579300011827. Se consulta la ecuación (25), p. 360, para la cota cuadrática uniforme de caracteres bajo GRH. Repositorio: https://research.unipd.it/handle/11577/122141.
- A. Languasco y A. Zaccagnini, *A Cesàro average of Goldbach numbers*, Forum Math. (2015), DOI: https://doi.org/10.1515/forum-2012-0100.
- D. A. Goldston y A. I. Suriajaya, *A singular series average and the zeros of the Riemann zeta-function*, Acta Arith. 200 (2021), 71–90, DOI: https://doi.org/10.4064/aa200821-24-2.
- J. Pintz, *A new explicit formula in the additive theory of primes with applications I*, Acta Arith. 210 (2023), 53–94, DOI: https://doi.org/10.4064/aa220728-31-3.
- G. Bhowmik y L. Grimmelt, *The exceptional set of the Goldbach problem*, Analysis Mathematica 52 (2026), 767–808, DOI: https://doi.org/10.1007/s10476-026-00191-z. Publicado el 23 septiembre 2026.
- T. Z. Liu, *The Goldbach problem and random matrix theory*, preprint Hexagon 2612.01049v1, 10 diciembre 2026, https://hexagonmath.org/2612.01049v1. El resumen declara una conexión bajo GRH entre Goldbach y estadísticas de ceros de caracteres impares módulo N, y una implicación desde una conjetura refinada del factor de forma. No se ha verificado independientemente la demostración. Es un antecedente especialmente relevante para los capítulos 05 y 48; no confundir su conjetura con un resultado establecido bajo GRH sola.

No se ha realizado una búsqueda exhaustiva de la originalidad de la factorización torcida o de las cotas de la ronda.


## Ronda 20 (11 diciembre 2026)

- T. Z. Liu, *The Goldbach problem and random matrix theory*, https://hexagonmath.org/2612.01049v1 (v1, 10 dic 2026). Consultados el resumen y extractos indexados de la introduccion, incluida (1.2). Utiliza energia sobre caracteres impares; la conjetura refinada del factor de forma implica Hardy-Littlewood. No se ha auditado su prueba completa. La identidad impar (50.1) no se reivindica como original.
- D. A. Goldston y A. I. Suriajaya, *A singular series average and the zeros of the Riemann zeta-function*, Acta Arith. 200 (2021), 71-90, https://arxiv.org/abs/2007.16099 ; https://doi.org/10.4064/aa200821-24-2 . Antecedente de frecuencias reescaladas en la serie singular; no identifica los coeficientes de esa serie con Y de 50.
- NIST DLMF, 25.15, https://dlmf.nist.gov/25.15 : funciones L primitivas, ecuacion funcional y ceros. La formula (50.4) se deduce mediante Mellin con soporte fijo y el contorno descrito; no depende de la validez del preprint de Liu.
- Identidad clasica de Jacobi r_2(N)=4 sum_{d|N} chi_4(d), usada solo para la cota O(tau(N)).

No se vuelve a validar el historial de anuncios de RH/GRH de las rondas anteriores. Todas las deducciones de 50-52 que usan GRH son condicionales. La novedad bibliografica del peso emparejado y de la comparacion O20 no se ha establecido.
