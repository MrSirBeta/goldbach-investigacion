# Goldbach — formalización Lean 4, versión 0.21

**Estado: borrador de formalización; pendiente de compilar con Lean. Goldbach no está demostrada.**

Este proyecto migra el programa de investigación de la versión local 0.20 a Lean 4 + Mathlib. Los 53 capítulos matemáticos, sus registros, referencias y experimentos permanecen en el repositorio original. La cobertura de cada capítulo se detalla en [`formalizacion/INVENTARIO.md`](formalizacion/INVENTARIO.md). No equivale a portar íntegramente todos sus teoremas.

## La regla principal

Hay tres niveles distintos: (1) definiciones y scripts de pruebas algebraicas, (2) enunciados de estimaciones analíticas pendientes, y (3) teoremas condicionales que usan esos enunciados como argumentos explícitos. Ningún resultado pendiente se introduce como axioma del proyecto ni mediante una prueba admitida. La ausencia de esos atajos en el texto no significa que el código compile o que todos los resultados estén probados.

## Organización

| Módulo | Objeto |
|---|---|
| `Basic.lean` | Goldbach fuerte, representaciones ordenadas y comprobador finito. |
| `Reflection.lean` | Reflexión, proyecciones par/impar, energías finitas. |
| `Weights.lean` | Pesos primos, von Mangoldt, cuadrados, puente de positividad. |
| `LocalFactors.lean` | Serie singular, factores locales, modos de Ramanujan. |
| `Vaughan.lean` | Identidad de Vaughan en el anillo de funciones aritméticas de Mathlib. |
| `Characters.lean` | Caracteres de Dirichlet, ortogonalidad y núcleo de paridad. |
| `Fibres.lean` | Proyección sobre fibras de chi -> chi² y eliminación exacta de funciones constantes sobre fibras. |
| `Spectra.lean` | RH, GRH, catálogos de ceros reales de funciones L (en el sentido de pertenencia a los ceros de Mathlib), transformadas de Mellin, Z, Y y Delta. |
| `Criteria.lean` | Criterios de positividad eventual y universal condicionada. |
| `AnalyticStatements.lean` | Enunciados de Languasco–Zaccagnini, Montgomery, momentos, arcos y envolvente. |
| `ComparisonObligations.lean` | (50.6), (50.7), (51.1), (51.3), O20 y O21; composición de las dos energías. |
| `RouteStatements.lean` | Rutas históricas O1, O5–O8, O10/O14, O16, O17, O19 y O22; fases y núcleos. |
| `Examples.lean` | Ejemplos finitos de conteo exacto, a comprobar por el kernel. |
| `Audit.lean` | Impresión de dependencias lógicas de los teoremas principales. |

## Construir y verificar

Se fija Lean **v4.35.0** y Mathlib **v4.35.0**. Es una elección de migración; la compatibilidad debe confirmarse al ejecutar CI. No se importa ningún supuesto paquete de prueba externa de RH/GRH. Ambos permanecen como proposiciones explícitas.

1. Instalar [elan](https://github.com/leanprover/elan) y, opcionalmente, la extensión Lean 4 para VS Code.
2. Abrir la carpeta raíz de este repositorio (la que contiene `lakefile.toml`).
3. Ejecutar:

```sh
lake update
lake exe cache get
lake build
lake env lean Goldbach/Audit.lean
python3 scripts/check_lean_sources.py
```

El workflow `.github/workflows/lean.yml` realiza la compilación al hacer push, al crear una pull request o al ejecutarlo manualmente. Si falla, corregir los errores de elaboración con el diagnóstico del compilador antes de afirmar que una prueba está formalizada. Conservar el `lake-manifest.json` que produzca `lake update` en un commit posterior para fijar también las dependencias transitivas.

El auditor estático local comprueba rutas de imports y detecta declaraciones o tácticas que admiten pruebas. **No sustituye a Lean.** El archivo `Audit.lean` imprime las dependencias de las pruebas compiladas; deben revisarse individualmente.

## Objetivo prioritario O20

La definición `Goldbach.delta W A N` utiliza las sumas de Mellin de ceros de `DirichletCharacter.LFunction`, con la operación de cuadrar el carácter. No reemplaza los ceros por variables aleatorias ni usa conjuntos arbitrarios de números reales. Los catálogos tienen condiciones de pertenencia y cobertura, pero aún se requiere formalizar que cuentan cada cero con su multiplicidad correcta, además de la convergencia y la fórmula explícita.

Se propone probar en este orden:

- `OddParseval` (transporte del núcleo de caracteres a las energías de los pesos).
- `MellinSummability`, la fórmula explícita uniforme (50.4) y su auditoría de multiplicidades.
- `MixedCorrelation`, `RescaledSecondMoment`, `OriginalSecondMomentTransfer`, `MatchedMoments`.
- `comparisonTransfer_of_moments` (combina los dos momentos y el emparejamiento, con una prueba Lean escrita que requiere compilarse).
- `O20` y `PowerLogDominance`: el margen positivo uniforme y la dominación efectiva del error.
- `strong_from_O20_at` con un umbral efectivo B y una verificación de todos los pares inferiores a ese mismo B.

La última desigualdad de O20 sigue abierta. `conditional_comparison` tiene hipótesis explícitas: no es un teorema incondicional de Goldbach. Las versiones O21 y O22 conservan sus propios pesos y no heredan automáticamente los ahorros de O19.

## Integración con GitHub

El repositorio previo referido en la conversación es `MrSirBeta/goldbach-investigacion`. No se pudo acceder a su contenido remoto ni escribir en él desde esta sesión. La base comprobada es el archivo local v0.20.

Para conservar posibles cambios de GitHub que no estén en la copia local, utilizar el complemento ZIP que contiene únicamente los archivos nuevos. Desde una copia local del repositorio, revisar conflictos y copiar los archivos del complemento a la raíz. Luego:

```sh
git switch -c formalizacion-lean-v21
# copiar los archivos nuevos a la raiz del repositorio
git add Goldbach.lean Goldbach lean-toolchain lakefile.toml LEAN-README.md .github/workflows/lean.yml scripts formalizacion
git commit -m "Start Lean 4 formalization of spectral Goldbach research"
git push -u origin formalizacion-lean-v21
```

Revisar la pestaña **Actions** y abrir una pull request cuando se haya logrado una compilación limpia. El paquete integrado v0.21 es una copia de trabajo, no un reemplazo automático del contenido remoto.
