# AGENTS.md

Instrucciones para implementar el proyecto "Búsqueda Armónica con manejo de restricciones por jerarquías estocásticas". Sigue este documento al pie de la letra. Si algo no está claro, detente y pregunta antes de improvisar.

## 1. Objetivo del proyecto

Resolver dos problemas de optimización continua con restricciones (minimización) usando Búsqueda Armónica (Harmony Search, HS, Geem et al., 2001). El manejo de restricciones se hace con el **ranking estocástico** de Runarsson y Xin Yao (2000), que usa un parámetro de probabilidad `Pf` para decidir cómo comparar dos soluciones: por valor objetivo o por grado de violación de restricciones.

El proyecto debe:
1. Implementar HS con ranking estocástico.
2. Ejecutarlo en los dos problemas descritos en la sección 2.
3. Probar tres valores de Pf: **0.2, 0.45 y 0.8**.
4. Realizar **30 corridas independientes** por cada combinación problema–Pf (cada una con una semilla distinta).
5. Guardar resultados numéricos y gráficas en `resultados/` para usarlos en el reporte.

## 2. Problemas a resolver

### 2.1 Problema 1: Diseño de un resorte de compresión

Minimizar el peso del resorte.

**Variables** (vector `x = [x1, x2, x3]`):
- `x1` = diámetro del alambre `d`, rango [0.05, 2.0].
- `x2` = diámetro medio de la espira `D`, rango [0.25, 1.30].
- `x3` = número de espiras activas `N`, rango [2.0, 15.0].

> **Aviso de inconsistencia:** el PDF del reto describe `t1` como diámetro medio y `t2` como diámetro del alambre, pero las fórmulas y los rangos corresponden a `x1` = alambre y `x2` = diámetro medio. Implementa las **fórmulas tal como se listan aquí** y documenta esta decisión en el README y en el reporte.

**Objetivo:**
`f(x) = (x3 + 2) · x2 · x1²`

**Restricciones** (factible si todas son ≤ 0):
- `g1 = 1 − (x2³ · x3) / (71785 · x1⁴)`
- `g2 = (4·x2² − x1·x2) / (12566 · (x2·x1³ − x1⁴)) + 1 / (5108 · x1²) − 1`
- `g3 = 1 − (140.45 · x1) / (x2² · x3)`
- `g4 = (x1 + x2) / 1.5 − 1`

**Óptimo conocido:** f ≈ 0.012665 en x ≈ [0.05169, 0.35673, 11.2871].

### 2.2 Problema 2: Diseño de una viga soldada

Minimizar el costo de fabricación de una viga soldada de acero 1010 que soporta una carga P en su extremo.

**Variables** (vector `x = [x1, x2, x3, x4]`):
- `x1` = altura de la soldadura `h`, rango [0.1, 2.0].
- `x2` = longitud de la soldadura `l`, rango [0.1, 10.0].
- `x3` = altura de la barra `t`, rango [0.1, 10.0].
- `x4` = espesor de la barra `b`, rango [0.1, 2.0].

**Constantes:**
- `P = 6000` lb (carga)
- `L = 14` in (longitud de la viga)
- `E = 30 × 10⁶` psi (módulo de Young)
- `G = 12 × 10⁶` psi (módulo de corte)
- `τmax = 13 600` psi (esfuerzo cortante admisible)
- `σmax = 30 000` psi (esfuerzo de flexión admisible)
- `δmax = 0.25` in (deflexión admisible)

**Objetivo:**
`f(x) = 1.10471·x1²·x2 + 0.04811·x3·x4·(14 + x2)`

**Restricciones** (factible si todas son ≤ 0):
- `g1 = τ(x) − τmax`
- `g2 = σ(x) − σmax`
- `g3 = x1 − x4`
- `g4 = 0.10471·x1² + 0.04811·x3·x4·(14 + x2) − 5`
- `g5 = 0.125 − x1`
- `g6 = δ(x) − δmax`
- `g7 = P − Pc(x)`

**Cantidades auxiliares:**
- `τ' = P / (√2 · x1 · x2)`
- `M = P · (L + x2/2)`
- `R = √(x2²/4 + ((x1 + x3)/2)²)`
- `J = 2 · √2 · x1 · x2 · (x2²/12 + ((x1 + x3)/2)²)`
- `τ'' = M · R / J`
- `τ(x) = √(τ'² + τ'·τ''·x2/R + τ''²)`
- `σ(x) = 6·P·L / (x4 · x3²)`
- `δ(x) = 4·P·L³ / (E · x3³ · x4)`
- `Pc(x) = (4.013 · E · √(x3² · x4⁶ / 36)) / L² · (1 − (x3 / (2L)) · √(E / (4G)))`

**Óptimo conocido:** f ≈ 1.7249 en x ≈ [0.2057, 3.4705, 9.0366, 0.2057].

**Nota:** el PDF tiene texto ambiguo en algunas fórmulas y constantes. Las fórmulas de arriba son las de referencia (NEORL). Si tu implementación no alcanza el óptimo conocido, revisa primero las fórmulas, no el algoritmo.

## 3. Algoritmo: Búsqueda Armónica con ranking estocástico

### 3.1 Parámetros

| Parámetro | Valor | Justificación |
|---|---|---|
| HMS (tamaño de la memoria armónica) | 20 | Diversidad suficiente sin que el ranking sea costoso. |
| HMCR (tasa de consideración de memoria) | 0.8 | Con 0.9 la memoria perdía diversidad; 0.8 da más selección aleatoria sin dejar de aprovechar la memoria. |
| PAR (tasa de ajuste de tono) | 0.85 | Con 0.3 la búsqueda se estancaba en la frontera factible; un ajuste de tono frecuente mueve varias variables a la vez. |
| bw (ancho de banda) | Decrece exponencialmente de `bwInicial` = 20 % a `bwFinal` = 0.1 % del rango de cada variable | Saltos amplios al inicio y refinamiento al final (Mahdavi et al., 2007). |
| Generaciones (maxIter) | 20000 | Con 5000 las corridas no terminaban de refinar; 180 corridas toman cerca de 1.5 minutos. |
| Pf | 0.2, 0.45, 0.8 | Valores requeridos por el reto. |

Estos valores van en un diccionario `parametros` definido en `main.py` y se pasan a las funciones; no deben quedar escritos como números sueltos dentro del algoritmo.

### 3.2 Evaluación de una solución

Para cada solución `x`:
1. Calcular `f(x)`.
2. Calcular la lista `g(x)`.
3. Calcular la violación total `phi(x) = Σ max(0, gi(x))²`.
4. Marcarla como **factible** si `phi(x) == 0` (es decir, todas las `gi ≤ 0`).

Cada solución se guarda como diccionario con las claves `x`, `f`, `g`, `phi` y `factible`.

### 3.3 Inicialización

Crear HMS soluciones con valores aleatorios uniformes dentro de los límites de cada variable (`limInf + (limSup − limInf) · u`, con `u ~ U(0,1)`). Evaluarlas y ordenarlas con el ranking estocástico (sección 3.5).

### 3.4 Improvisación (generación de una nueva armonía)

Para cada variable `j`:
1. Con probabilidad **HMCR**, tomar el valor de `j` de una armonía elegida al azar de la memoria. Después, con probabilidad **PAR**, sumarle `bw_j · (2u − 1)`, donde `bw_j = bwInicial · (bwFinal / bwInicial)^(g / maxIter) · (limSup_j − limInf_j)` y `g` es la generación actual.
2. Con probabilidad `1 − HMCR`, generar un valor aleatorio dentro de los límites.
3. Recortar el valor a `[limInf_j, limSup_j]`.

Evaluar la nueva armonía.

### 3.5 Ranking estocástico (Runarsson y Xin Yao)

Ordenar la lista de soluciones con pasadas tipo burbuja:
- Repetir hasta `len(lista)` pasadas. Si una pasada no realiza ningún intercambio, terminar.
- Para cada par adyacente `(a, b)` en las posiciones `j` y `j+1`:
  - Generar `u ~ U(0,1)`.
  - Si **ambas son factibles** o si **`u < Pf`**: intercambiar si `a.f > b.f`.
  - En otro caso: intercambiar si `a.phi > b.phi`.
- El primer elemento de la lista ordenada es el mejor según el ranking.

### 3.6 Ciclo principal

Para cada generación `g = 1..maxIter`:
1. Generar una nueva armonía (3.4).
2. Agregarla al final de la memoria.
3. Ordenar la memoria con el ranking estocástico (3.5).
4. Eliminar el último elemento (la peor armonía según el ranking).
5. Registrar en el historial: número de generación, `f` del primer elemento, si ese elemento es factible, y el porcentaje de armonías factibles en la memoria.

Al terminar, devolver el historial, el mejor de la última generación (primer elemento), el mejor factible (menor `f` entre las factibles, o `None` si no hay ninguna) y el número de factibles en la última generación.

## 4. Experimentos

- Para cada problema y cada Pf en {0.2, 0.45, 0.8}, ejecutar **30 corridas** con semillas `1..30` usando `random.Random(semilla)`.
- Por cada combinación, calcular sobre las 30 corridas:
  - **Promedio** y **desviación estándar** del `f` de la mejor solución factible final (ignorando corridas sin factibles, y reportando cuántas fueron).
  - **Promedio** del número de factibles en la última generación.
- **Corrida mediana:** ordenar las 30 corridas por su `f` final de mejor factible (las corridas sin factibles cuentan como infinito) y tomar la de posición `15` (índice `len // 2` tras ordenar). Esta es la corrida que se usa para las gráficas y el historial.

## 5. Archivos del proyecto (en la raíz)

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Define parámetros, Pf, número de corridas; recorre problemas y Pf; llama a las demás funciones; imprime progreso. |
| `problemas.py` | Constantes de la viga, funciones objetivo, restricciones y las funciones `problemaResorte()` y `problemaViga()` que devuelven un diccionario con `nombre`, `funcion`, `restricciones`, `limInf` y `limSup`. |
| `busquedaArmonica.py` | `evaluarSolucion`, `crearArmonia`, `generarArmonia`, `ejecutarBusquedaArmonica`, `seleccionarMejorFactible`. |
| `rankingEstocastico.py` | `rankingEstocastico(poblacion, pf, rng)`. |
| `guardarResultados.py` | Cálculo de promedio y desviación estándar, escritura de CSV y gráficas PNG. |
| `environment.yml` | Entorno de conda: Python 3.11 y matplotlib. |
| `README.md` | Descripción breve y cómo ejecutar (menos de 100 palabras). |

Usar nombres de archivo y de funciones en camelCase en español, excepto los nombres de archivo `.py` ya listados, que se mantienen tal cual.

## 6. Resultados que se deben generar

Todo en la carpeta `resultados/` (crearla con `os.makedirs(..., exist_ok=True)`):
- `resumen_resultados.csv`: columnas `problema, pf, promedioOptimo, desvEstandar, corridasSinFactibles, promedioFactiblesUltimaGen`.
- `corridas_detalle.csv`: una fila por corrida con `problema, pf, semilla, mejorFactibleF, factiblesFinal`.
- `historial_<problema>_pf<valor>.csv`: historial de la corrida mediana con `generacion, f, factible, porcentajeFactibles`.
- `convergencia_<problema>_pf<valor>.png`: convergencia de la corrida mediana (6 imágenes). Cada punto es el `f` del mejor por generación; los puntos no factibles se marcan con una X roja.
- `comparacion_<problema>.png`: las tres curvas de Pf en una misma gráfica (2 imágenes), usando las corridas medianas.
- Las gráficas usan `matplotlib.use("Agg")` para no requerir interfaz gráfica.

## 7. Reglas de estilo (obligatorias)

- Código, comentarios, nombres de variables y funciones en **español**.
- **camelCase** para variables y funciones (`ejecutarBusquedaArmonica`, `limInf`). Las constantes globales pueden ir en mayúsculas (`VIGA_P`).
- **Sencillo y directo:** funciones simples y listas o diccionarios básicos.
- **Sin clases** y **sin abstracciones innecesarias** (nada de decoradores, herencia, generadores complejos ni configuraciones con archivos externos).
- **Sin librerías externas**, excepto `matplotlib`. Usar solo `random`, `math`, `os` y `csv`.
- Cada función tiene un comentario que explica qué hace, sus parámetros y lo que retorna.
- Cada función vive en el archivo que corresponde según la sección 5; no mezclar responsabilidades.
- No usar variables globales mutables; pasar parámetros explícitamente.
- Todas las corridas deben ser reproducibles con su semilla.

## 8. Verificación antes de entregar

1. Ejecutar una corrida corta (por ejemplo `maxIter = 500`) para confirmar que el programa corre sin errores.
2. Verificar que `f` y `g` de cada problema coinciden con el óptimo conocido al evaluar el vector óptimo (tolerancia de 1e-3 relativa).
3. Ejecutar el experimento completo y confirmar que se generaron todos los archivos de la sección 6.
4. Verificar que el porcentaje de factibles del historial está entre 0 y 1 (o entre 0 y 100 si se decide expresarlo en porcentaje, pero debe ser consistente en todo el proyecto).
5. Reportar honestamente los resultados, incluidos los casos sin factibles o los que no alcancen el óptimo conocido.

## 9. Entregables de documentación

- `README.md` (menos de 100 palabras): qué es el proyecto, cómo crear el entorno con conda y cómo ejecutar `python main.py`.
- Los comentarios del código deben ser suficientes para que el reporte pueda describir cada función.
