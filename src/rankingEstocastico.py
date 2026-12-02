"""Ranking estocástico de Runarsson y Xin Yao (2000) para manejar restricciones.

Cada solución es un diccionario con las claves "f" (valor objetivo),
"phi" (violación total de restricciones) y "factible" (booleano).
"""


def rankingEstocastico(poblacion, pf, rng):
    """Ordena la población con pasadas tipo burbuja probabilísticas.

    Para cada par adyacente (a, b):
    - si ambos son factibles o u < pf, se intercambian si a.f > b.f;
    - en otro caso, se intercambian si a.phi > b.phi.
    Se repite hasta len(poblacion) pasadas o hasta que una pasada no haga intercambios.

    Parámetros:
    - poblacion: lista de diccionarios de soluciones (se modifica en su lugar).
    - pf: probabilidad de comparar por valor objetivo, en [0, 1].
    - rng: instancia de random.Random para generar u.

    Retorna: la misma lista ordenada, con la mejor solución según el ranking primero.
    """
    n = len(poblacion)
    for pasada in range(n):
        huboIntercambio = False
        for j in range(n - 1):
            a = poblacion[j]
            b = poblacion[j + 1]
            u = rng.random()
            if (a["factible"] and b["factible"]) or u < pf:
                debeIntercambiar = a["f"] > b["f"]
            else:
                debeIntercambiar = a["phi"] > b["phi"]
            if debeIntercambiar:
                poblacion[j], poblacion[j + 1] = b, a
                huboIntercambio = True
        if not huboIntercambio:
            break
    return poblacion
