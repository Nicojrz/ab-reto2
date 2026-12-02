"""Búsqueda Armónica (Harmony Search) con manejo de restricciones por ranking estocástico."""

import random

from rankingEstocastico import rankingEstocastico


def evaluarSolucion(problema, x):
    """Evalúa una solución: calcula f, g, la violación phi y la factibilidad.

    Parámetros:
    - problema: diccionario de problemas.py.
    - x: lista con los valores de las variables.

    Retorna: diccionario con claves "x", "f", "g", "phi" y "factible".
    phi = suma de max(0, gi)^2; la solución es factible si phi == 0.
    """
    f = problema["funcion"](x)
    g = problema["restricciones"](x)
    phi = sum(max(0.0, gi) ** 2 for gi in g)
    return {"x": x, "f": f, "g": g, "phi": phi, "factible": phi == 0}


def crearArmonia(problema, rng):
    """Crea una solución aleatoria uniforme dentro de los límites del problema.

    Parámetros:
    - problema: diccionario de problemas.py.
    - rng: instancia de random.Random.

    Retorna: solución evaluada (diccionario de evaluarSolucion).
    """
    x = []
    for lo, hi in zip(problema["limInf"], problema["limSup"]):
        x.append(lo + (hi - lo) * rng.random())
    return evaluarSolucion(problema, x)


def calcularAnchoBanda(generacion, parametros):
    """Calcula la fracción del rango que se usa como ancho de banda en una generación.

    El ancho de banda decrece de forma exponencial, desde bwInicial en la generación 0
    hasta bwFinal en la generación maxIter, como en la búsqueda armónica mejorada de
    Mahdavi et al. (2007): al inicio permite saltos grandes y al final ajustes finos.

    Parámetros:
    - generacion: número de la generación actual (0 a maxIter).
    - parametros: diccionario con "bwInicial", "bwFinal" y "maxIter".

    Retorna: fracción del rango de cada variable, como float.
    """
    bwInicial = parametros["bwInicial"]
    bwFinal = parametros["bwFinal"]
    avance = generacion / parametros["maxIter"]
    return bwInicial * (bwFinal / bwInicial) ** avance


def generarArmonia(problema, hm, parametros, generacion, rng):
    """Improvisa una nueva armonía a partir de la memoria armónica.

    Para cada variable j:
    - con probabilidad HMCR toma el valor de una armonía aleatoria de la memoria;
      luego, con probabilidad PAR, le suma bw_j * (2u - 1), con
      bw_j = calcularAnchoBanda(generacion) * rango_j;
    - en otro caso, genera un valor aleatorio dentro de los límites.
    El valor final se recorta a [limInf_j, limSup_j].

    Parámetros:
    - problema: diccionario de problemas.py.
    - hm: lista de soluciones evaluadas (memoria armónica).
    - parametros: diccionario con "hmcr", "par", "bwInicial", "bwFinal" y "maxIter".
    - generacion: número de la generación actual; define el ancho de banda.
    - rng: instancia de random.Random.

    Retorna: solución evaluada (diccionario de evaluarSolucion).
    """
    hmcr = parametros["hmcr"]
    par = parametros["par"]
    bwFraccion = calcularAnchoBanda(generacion, parametros)
    x = []
    for j, (lo, hi) in enumerate(zip(problema["limInf"], problema["limSup"])):
        if rng.random() < hmcr:
            valor = hm[rng.randrange(len(hm))]["x"][j]
            if rng.random() < par:
                bw = bwFraccion * (hi - lo)
                valor += bw * (2 * rng.random() - 1)
        else:
            valor = lo + (hi - lo) * rng.random()
        valor = min(max(valor, lo), hi)
        x.append(valor)
    return evaluarSolucion(problema, x)


def seleccionarMejorFactible(hm):
    """Devuelve la solución factible con menor f de la memoria.

    Parámetros:
    - hm: lista de soluciones evaluadas.

    Retorna: diccionario de la mejor solución factible, o None si no hay ninguna.
    """
    factibles = [s for s in hm if s["factible"]]
    if not factibles:
        return None
    return min(factibles, key=lambda s: s["f"])


def ejecutarBusquedaArmonica(problema, pf, semilla, parametros):
    """Ejecuta una corrida completa de Búsqueda Armónica con ranking estocástico.

    Pasos:
    1. Crear HMS armonías aleatorias y ordenarlas con el ranking estocástico.
    2. Por cada generación: improvisar una armonía, agregarla a la memoria,
       reordenar con el ranking y eliminar la última (la peor según el ranking).
    3. Registrar el historial de la generación (mejor de la memoria y porcentaje de factibles).

    Parámetros:
    - problema: diccionario de problemas.py.
    - pf: probabilidad del ranking estocástico (0.2, 0.45 o 0.8 en el experimento).
    - semilla: entero para random.Random; hace la corrida reproducible.
    - parametros: diccionario con "hms", "hmcr", "par", "bwInicial", "bwFinal" y "maxIter".

    Retorna: diccionario con
    - "historial": lista de diccionarios con "generacion", "f", "factible" y "porcentajeFactibles" (0 a 100);
    - "mejor": primera solución de la memoria final según el ranking;
    - "mejorFactible": mejor solución factible final, o None;
    - "factiblesFinal": número de factibles en la última generación.
    """
    rng = random.Random(semilla)
    hms = parametros["hms"]
    hm = [crearArmonia(problema, rng) for _ in range(hms)]
    hm = rankingEstocastico(hm, pf, rng)

    historial = []
    for generacion in range(1, parametros["maxIter"] + 1):
        nueva = generarArmonia(problema, hm, parametros, generacion, rng)
        hm.append(nueva)
        hm = rankingEstocastico(hm, pf, rng)
        hm.pop()  # se descarta la peor armonía según el ranking

        mejor = hm[0]
        factiblesActuales = sum(1 for s in hm if s["factible"])
        historial.append({
            "generacion": generacion,
            "f": mejor["f"],
            "factible": mejor["factible"],
            "porcentajeFactibles": 100 * factiblesActuales / len(hm),
        })

    factiblesFinal = sum(1 for s in hm if s["factible"])
    return {
        "historial": historial,
        "mejor": hm[0],
        "mejorFactible": seleccionarMejorFactible(hm),
        "factiblesFinal": factiblesFinal,
    }
