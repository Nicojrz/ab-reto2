"""Problemas de diseño: resorte de compresión y viga soldada.

Cada problema se entrega como un diccionario con las claves:
- nombre: identificador corto sin espacios (se usa en nombres de archivo).
- funcion: función objetivo f(x) a minimizar.
- restricciones: función que devuelve la lista g(x). Una solución es factible si todas las gi(x) <= 0.
- limInf, limSup: límites inferior y superior de cada variable.
"""

import math

# Constantes de la viga soldada
VIGA_P = 6000.0          # carga (lb)
VIGA_L = 14.0            # longitud de la viga (in)
VIGA_E = 30e6            # módulo de Young (psi)
VIGA_G = 12e6            # módulo de corte (psi)
VIGA_TAU_MAX = 13600.0   # esfuerzo cortante admisible (psi)
VIGA_SIGMA_MAX = 30000.0 # esfuerzo de flexión admisible (psi)
VIGA_DELTA_MAX = 0.25    # deflexión admisible (in)


def funcionObjetivoResorte(x):
    """Calcula el peso del resorte.

    Parámetros: x = [d, D, N] (diámetro del alambre, diámetro medio, espiras activas).
    Retorna: f(x) = (N + 2) * D * d^2, como float.
    """
    x1, x2, x3 = x
    return (x3 + 2) * x2 * x1 ** 2


def restriccionesResorte(x):
    """Calcula las 4 restricciones del resorte de compresión.

    Parámetros: x = [d, D, N].
    Retorna: lista [g1, g2, g3, g4]. Factible si todas son <= 0.
    """
    x1, x2, x3 = x
    g1 = 1 - (x2 ** 3 * x3) / (71785 * x1 ** 4)
    g2 = (4 * x2 ** 2 - x1 * x2) / (12566 * (x2 * x1 ** 3 - x1 ** 4)) + 1 / (5108 * x1 ** 2) - 1
    g3 = 1 - (140.45 * x1) / (x2 ** 2 * x3)
    g4 = (x1 + x2) / 1.5 - 1
    return [g1, g2, g3, g4]


def esfuerzoCortanteViga(x):
    """Calcula el esfuerzo cortante tau(x) en la soldadura de la viga.

    Parámetros: x = [h, l, t, b].
    Retorna: tau como float (psi).
    """
    x1, x2, x3, x4 = x
    tauPrima = VIGA_P / (math.sqrt(2) * x1 * x2)
    momento = VIGA_P * (VIGA_L + x2 / 2)
    radio = math.sqrt(x2 ** 2 / 4 + ((x1 + x3) / 2) ** 2)
    polar = 2 * math.sqrt(2) * x1 * x2 * (x2 ** 2 / 12 + ((x1 + x3) / 2) ** 2)
    tauPrimaPrima = momento * radio / polar
    return math.sqrt(tauPrima ** 2 + tauPrima * tauPrimaPrima * x2 / radio + tauPrimaPrima ** 2)


def esfuerzoFlexionViga(x):
    """Calcula el esfuerzo de flexión sigma(x) en la barra.

    Parámetros: x = [h, l, t, b].
    Retorna: sigma como float (psi).
    """
    x1, x2, x3, x4 = x
    return 6 * VIGA_P * VIGA_L / (x4 * x3 ** 2)


def deflexionViga(x):
    """Calcula la deflexión en el extremo de la viga delta(x).

    Parámetros: x = [h, l, t, b].
    Retorna: delta como float (in).
    """
    x1, x2, x3, x4 = x
    return 4 * VIGA_P * VIGA_L ** 3 / (VIGA_E * x3 ** 3 * x4)


def cargaPandeoViga(x):
    """Calcula la carga crítica de pandeo Pc(x) de la barra.

    Parámetros: x = [h, l, t, b].
    Retorna: Pc como float (lb).
    """
    x1, x2, x3, x4 = x
    raiz = math.sqrt(x3 ** 2 * x4 ** 6 / 36)
    factor = 1 - (x3 / (2 * VIGA_L)) * math.sqrt(VIGA_E / (4 * VIGA_G))
    return 4.013 * VIGA_E * raiz / VIGA_L ** 2 * factor


def funcionObjetivoViga(x):
    """Calcula el costo de fabricación de la viga soldada.

    Parámetros: x = [h, l, t, b].
    Retorna: f(x) = 1.10471*h^2*l + 0.04811*t*b*(14 + l), como float.
    """
    x1, x2, x3, x4 = x
    return 1.10471 * x1 ** 2 * x2 + 0.04811 * x3 * x4 * (14 + x2)


def restriccionesViga(x):
    """Calcula las 7 restricciones de la viga soldada.

    Parámetros: x = [h, l, t, b].
    Retorna: lista [g1, ..., g7]. Factible si todas son <= 0.
    """
    x1, x2, x3, x4 = x
    g1 = esfuerzoCortanteViga(x) - VIGA_TAU_MAX
    g2 = esfuerzoFlexionViga(x) - VIGA_SIGMA_MAX
    g3 = x1 - x4
    g4 = 0.10471 * x1 ** 2 + 0.04811 * x3 * x4 * (14 + x2) - 5.0
    g5 = 0.125 - x1
    g6 = deflexionViga(x) - VIGA_DELTA_MAX
    g7 = VIGA_P - cargaPandeoViga(x)
    return [g1, g2, g3, g4, g5, g6, g7]


def problemaResorte():
    """Devuelve el diccionario del problema del resorte de compresión.

    Variables: [d, D, N] con límites d [0.05, 2.0], D [0.25, 1.30], N [2, 15].
    """
    return {
        "nombre": "resorte",
        "funcion": funcionObjetivoResorte,
        "restricciones": restriccionesResorte,
        "limInf": [0.05, 0.25, 2.0],
        "limSup": [2.0, 1.3, 15.0],
    }


def problemaViga():
    """Devuelve el diccionario del problema de la viga soldada.

    Variables: [h, l, t, b] con límites [0.1, 0.1, 0.1, 0.1] a [2, 10, 10, 2].
    """
    return {
        "nombre": "viga",
        "funcion": funcionObjetivoViga,
        "restricciones": restriccionesViga,
        "limInf": [0.1, 0.1, 0.1, 0.1],
        "limSup": [2.0, 10.0, 10.0, 2.0],
    }
