# Ronda 04 — cota unilateral y ruta por cocientes

Fecha: 09-12-2026. Cuatro ciclos A/B simulados, no agentes independientes. Detalles matematicos en `matematica/08-cota-unilateral.md`.

## 18. Especializar y usar Montgomery
A: fijar q=2 para separar el efecto modular de la correlacion reflejada; aplicar el teorema de Goldston--Montgomery a una ventana en N.
B: la discrepancia de impares debe descontar potencias de 2 y el peso W depende de N. Congelar el peso cuesta O(H log X) por termino, por Cauchy--Schwarz. La varianza se aplica a intervalos con extremos enteros gracias a la constancia por tramos.
A: L5 (8.3) aceptado bajo RH + Montgomery fuerte; no es una estimacion puntual.

## 19. Identificar una transferencia existente
A: revisar la conjetura de cocientes de Dirichlet y el preprint de Gou--Wang--Xu (13-11-2026). Su seccion 3.4, (3.18), permite recuperar pesos compactos.
B: la estimacion no ponderada del teorema 1.1 no implica automaticamente el mismo ahorro con W compacto. Usar (3.18) con f=g=sqrt(W); el error es o(N S(N)), no necesariamente o(N). No sustituir la conjetura de cocientes por Montgomery.
A: transferencia aceptada de manera condicional, con alcance y referencia explicitos.

## 20. Cerrar la desigualdad bajo la hipotesis adicional
A: deducir liminf C/(NI)>=2 C_tw-2 y elegir c=I/2. Generalizar para q primorial fijo.
B: verificar el margen sin depender de redondeos: producto de Wallis C_tw>=2/pi>5/8. Restar las potencias de 2; luego eliminar todas las potencias primas mediante L1. Para q primorial, usar el error relativo con signo y S_q<=M_z; no dejar crecer q con N.
A: P3 (8.6) y extension (8.8) aceptadas, ambas bajo GRH + RC_D. Umbral finito pendiente. Esta es una consecuencia de un resultado externo, no un nuevo teorema independiente que resuelva Goldbach.

## 21. Reducir el objetivo analitico
A: estudiar el promedio de cocientes firmado por paridad; recuperar el producto de derivadas mediante diferenciacion e identificar la estimacion integrada en (3.12).
B: la division por h_0-h_1 puede perder exponencialmente en alturas opuestas. No usar una cota promedio de ceros sin incorporar los pesos de Mellin. RC_D no ha sido demostrada y el control integrado tampoco. La prueba completa del preprint no ha sido auditada.
A: O4 formulado con la referencia precisa. Prioridad: intentar probar una estimacion integrada suficiente para un detector fijo y todos los conductores relevantes, conservando fase y paridad. O1 sigue abierto bajo las hipotesis iniciales.

**Cierre:** 21 ciclos acumulados. Cota puntual transferida bajo una hipotesis adicional no demostrada; cota promediada bajo Montgomery fuerte. No hay prueba de Goldbach a partir de RH/GRH/Montgomery. Sin publicacion remota ni auditoria formal independiente.
