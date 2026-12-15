# Dependencias de la ruta O20

```mermaid
flowchart TD
  A[Zeta y L de Dirichlet en Mathlib] --> B[Catálogos con multiplicidad correcta y Mellin]
  C[Identidades finitas de reflexión y caracteres] --> D[Transporte OddParseval]
  B --> E[Fórmula explícita uniforme y correcciones]
  D --> F[Momento original 51.1]
  E --> F
  D --> G[Momento reescalado 50.7]
  E --> G
  H[Emparejamiento integral 51.2] --> I[Transferencia comparativa 51.3]
  F --> I
  G --> I
  I --> J[Criterio O20 condicional]
  K[O20: margen positivo uniforme ABIERTO] --> J
  L[Dominar el error] --> J
  J --> M[Goldbach eventual]
  M --> N[Umbral efectivo y certificado finito]
  N --> O[Goldbach fuerte]
```

En la entrega, se incluyen scripts de las implicaciones algebraicas y lógicas, sujetos a compilación. Las cajas analíticas no se consideran formalmente resueltas. En particular, el signo de Delta no sigue de que las dos energías sean no negativas.

## Referencias de API consultadas

- Mathlib, [`NumberTheory/LSeries/RiemannZeta`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/RiemannZeta.html): `riemannZeta`, `RiemannHypothesis`.
- Mathlib, [`NumberTheory/LSeries/DirichletContinuation`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/DirichletContinuation.html): `DirichletCharacter.LFunction`.
- Mathlib, [`NumberTheory/DirichletCharacter/Orthogonality`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DirichletCharacter/Orthogonality.html): `sum_char_inv_mul_char_eq`.
- Mathlib, [`NumberTheory/ArithmeticFunction/VonMangoldt`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/ArithmeticFunction/VonMangoldt.html): `vonMangoldt`, identidad de potencias y convolución con zeta.
- Mathlib, [`NumberTheory/ArithmeticFunction/Moebius`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/ArithmeticFunction/Moebius.html): inversión de Möbius.
- [`leanprover/lean-action`](https://github.com/leanprover/lean-action): flujo de compilación y CI.

La documentación pública consultada puede corresponder a una revisión posterior a la versión fijada. Los nombres y tipos deben confirmarse al compilar la revisión fijada. Las referencias matemáticas de la investigación se mantienen en `referencias/BIBLIOGRAFIA.md` sin atribuir a esta ronda una auditoría de esos trabajos.
