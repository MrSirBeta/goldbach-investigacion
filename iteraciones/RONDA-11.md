# Ronda 11 — ciclos 76–83

Revisión alternada de dos roles simulados, con conclusiones escritas y pruebas auxiliares; no son dos agentes independientes ni certificación formal. Se preserva la versión anterior. No se reivindica originalidad.

| Ciclo | Investigador (A) | Verificador (B) | Resolución |
|---|---|---|---|
| 76 | Reorganizar la cola usando Vaughan con U,V. | ¿Se conserva todo el peso y el soporte? | (24.1) exacta; primer término n<=V fuera del soporte. |
| 77 | Evaluar el segundo término de tipo I. | phi(ab) no es multiplicativa si p divide a. | (24.5) incorpora la corrección; L47 controla la suma. |
| 78 | Extender cortes con BV. | Verificar coeficientes, error acumulado y dependencia de B. | P17: U=V~N^1/4/log^(B/2); GRH permite N^1/5 con error N^9/10+epsilon. |
| 79 | Retirar el promedio de tipo II. | El fondo constante ignora las clases prohibidas por N. | L48 restringe ambos factores coprimos con N y controla el fondo con M_N bajo RH. |
| 80 | Usar dispersión y Cauchy–Schwarz. | No perder el término cruzado al sumar. | L49: diagonal sublineal; (25.2) queda abierta. |
| 81 | Tratar parejas centradas como independientes. | Los primos que dividen k−l hacen coincidir raíces locales. | L50: factores exactos (25.4); O9 sólo es condición suficiente, no demostrada. |
| 82 | Reagrupar la cola original por n=pk, con p grande. | No confundir cofactor pequeño con k de la suma residual original. | L51: identidad exacta por n, se anulan todos los k no potencias de primo. |
| 83 | Aplicar criba superior uniforme a la rama negativa. | Verificar las dos formas y su serie singular; no añadir el ahorro dos veces. | (25.7)–(25.9) y cota relativa de un cuarto del término principal para delta pequeño. No se acota el resto. |

## Control de la lógica

- Los lemas L46 y la parte algebraica de L47–L48 no necesitan RH. P17 usa RH/BV o GRH según el corte. La diagonal L49 y las cotas L51/P18 para la rama, antes de transferirlas a G, son incondicionales. La transferencia (25.9) usa GRH.
- No se atribuye al residuo total el ahorro de la diagonal. Ni las correlaciones locales ni la no negatividad del Gram implican O9.
- La cota para la rama pequeña se refiere al conjunto de n seleccionado, no a todo el bloque con k pequeño de Z_Y. El término de tipo II y la cola original no se suman como residuos independientes.
- Los cortes de Vaughan con error N^9/10 son menos precisos que el error de potencia N^5/6 anterior: el avance es estructural. La cota excepcional P13 no cambia.
- El criterio O7, O8, O9 y el control restante de (25.9) siguen abiertos. No existe un umbral efectivo ni demostración condicional de Goldbach desde RH/GRH solamente.
- Se verificaron identidades mediante código reproducible; las pruebas usan un peso triangular de ensayo, no reconstruyen d_N ni calculan ceros de zeta. No se ha reauditado toda la literatura ni los capítulos históricos.

## Registro reproducible

El archivo `experimentos/RESULTADOS-RONDA-11.txt` contiene las cuentas verificadas: 25.000 identidades de Vaughan, 1.000 correcciones de phi, 200 identidades de Mertens restringido, 1.701 factores locales, 2.000 identidades de la rama grande-primo/cofactor pequeño, 12 casos ponderados con tres identidades cada uno y 6 identidades Gram. Pasaron todas las aserciones implementadas. No se han verificado asintóticas a partir de las pruebas numéricas.
