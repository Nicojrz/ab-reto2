"""Punto de entrada: ejecuta los experimentos y guarda resultados en la carpeta resultados/.

Uso: python src/main.py
"""

import os

from problemas import problemaResorte, problemaViga
from busquedaArmonica import ejecutarBusquedaArmonica
from resultados import (
    calcularDesviacion,
    calcularPromedio,
    graficarComparacion,
    graficarConvergencia,
    guardarCsv,
    guardarHistorial,
)

# Parámetros del algoritmo (ver AGENTS.md, sección 3.1).
# El ancho de banda es una fracción del rango de cada variable que decrece
# de bwInicial a bwFinal a lo largo de las generaciones.
PARAMETROS = {
    "hms": 20,
    "hmcr": 0.8,
    "par": 0.85,
    "bwInicial": 0.2,
    "bwFinal": 0.001,
    "maxIter": 20000,
}
VALORES_PF = [0.2, 0.45, 0.8]
NUM_CORRIDAS = 30
RAIZ_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA_RESULTADOS = os.path.join(RAIZ_PROYECTO, "resultados")


def calcularEstadisticas(corridas):
    """Calcula las estadísticas de un conjunto de corridas de un mismo caso.

    Parámetros: corridas, lista de tuplas (semilla, resultado) de ejecutarBusquedaArmonica.
    Retorna: diccionario con "promedioOptimo", "desvEstandar", "corridasSinFactibles"
    y "promedioFactiblesUltimaGen". Las corridas sin factibles no entran al promedio de f.
    """
    valoresF = []
    sinFactibles = 0
    for semilla, resultado in corridas:
        if resultado["mejorFactible"] is None:
            sinFactibles += 1
        else:
            valoresF.append(resultado["mejorFactible"]["f"])
    factiblesFinal = [resultado["factiblesFinal"] for _, resultado in corridas]
    return {
        "promedioOptimo": calcularPromedio(valoresF),
        "desvEstandar": calcularDesviacion(valoresF),
        "corridasSinFactibles": sinFactibles,
        "promedioFactiblesUltimaGen": calcularPromedio(factiblesFinal),
    }


def indiceMediana(corridas):
    """Devuelve el índice de la corrida mediana según su mejor factible final.

    Las corridas sin factibles cuentan como infinito. Con 30 corridas, la mediana es la de posición 15.

    Parámetros: corridas, lista de tuplas (semilla, resultado).
    Retorna: índice entero dentro de la lista corridas.
    """
    valores = []
    for _, resultado in corridas:
        if resultado["mejorFactible"] is None:
            valores.append(float("inf"))
        else:
            valores.append(resultado["mejorFactible"]["f"])
    orden = sorted(range(len(corridas)), key=lambda i: valores[i])
    return orden[len(corridas) // 2]


def ejecutarCaso(problema, pf):
    """Ejecuta las 30 corridas de un problema con un valor de Pf.

    Parámetros:
    - problema: diccionario de problemas.py.
    - pf: valor de Pf.

    Retorna: lista de tuplas (semilla, resultado) con todas las corridas.
    """
    corridas = []
    for semilla in range(1, NUM_CORRIDAS + 1):
        print(f"{problema['nombre']} | Pf={pf} | corrida {semilla}/{NUM_CORRIDAS}")
        resultado = ejecutarBusquedaArmonica(problema, pf, semilla, PARAMETROS)
        corridas.append((semilla, resultado))
    return corridas


def main():
    """Ejecuta todos los casos y guarda CSV y gráficas en resultados/."""
    os.makedirs(CARPETA_RESULTADOS, exist_ok=True)
    resumen = []
    detalle = []

    for problema in [problemaResorte(), problemaViga()]:
        historialesMedianos = {}
        for pf in VALORES_PF:
            corridas = ejecutarCaso(problema, pf)

            for semilla, resultado in corridas:
                mejorF = resultado["mejorFactible"]["f"] if resultado["mejorFactible"] else ""
                detalle.append({
                    "problema": problema["nombre"],
                    "pf": pf,
                    "semilla": semilla,
                    "mejorFactibleF": mejorF,
                    "factiblesFinal": resultado["factiblesFinal"],
                })

            estadisticas = calcularEstadisticas(corridas)
            resumen.append({"problema": problema["nombre"], "pf": pf, **estadisticas})

            indice = indiceMediana(corridas)
            semillaMediana, resultadoMediana = corridas[indice]
            historial = resultadoMediana["historial"]
            historialesMedianos[pf] = historial

            nombreBase = f"{problema['nombre']}_pf{pf}"
            guardarHistorial(os.path.join(CARPETA_RESULTADOS, f"historial_{nombreBase}.csv"), historial)
            graficarConvergencia(
                os.path.join(CARPETA_RESULTADOS, f"convergencia_{nombreBase}.png"),
                problema["nombre"], pf, historial,
            )
            print(f"Mediana de {nombreBase}: semilla {semillaMediana}")

        graficarComparacion(
            os.path.join(CARPETA_RESULTADOS, f"comparacion_{problema['nombre']}.png"),
            problema["nombre"], historialesMedianos,
        )

    guardarCsv(
        os.path.join(CARPETA_RESULTADOS, "resumen_resultados.csv"),
        ["problema", "pf", "promedioOptimo", "desvEstandar", "corridasSinFactibles", "promedioFactiblesUltimaGen"],
        resumen,
    )
    guardarCsv(
        os.path.join(CARPETA_RESULTADOS, "corridas_detalle.csv"),
        ["problema", "pf", "semilla", "mejorFactibleF", "factiblesFinal"],
        detalle,
    )
    print(f"Resultados guardados en {CARPETA_RESULTADOS}")


if __name__ == "__main__":
    main()
