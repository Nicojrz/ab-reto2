"""Cálculo de estadísticas, escritura de CSV y gráficas PNG de los experimentos."""

import csv
import math

import matplotlib

matplotlib.use("Agg")  # gráficas sin interfaz gráfica
import matplotlib.pyplot as plt  # noqa: E402


def calcularPromedio(valores):
    """Calcula el promedio de una lista.

    Parámetros: valores, lista de números.
    Retorna: promedio como float, o NaN si la lista está vacía.
    """
    if not valores:
        return float("nan")
    return sum(valores) / len(valores)


def calcularDesviacion(valores):
    """Calcula la desviación estándar muestral (divide entre n - 1).

    Parámetros: valores, lista de números.
    Retorna: desviación como float; NaN si hay menos de 2 valores.
    """
    n = len(valores)
    if n < 2:
        return float("nan")
    promedio = calcularPromedio(valores)
    varianza = sum((v - promedio) ** 2 for v in valores) / (n - 1)
    return math.sqrt(varianza)


def guardarCsv(ruta, columnas, filas):
    """Escribe una lista de diccionarios en un archivo CSV.

    Parámetros:
    - ruta: ruta del archivo a crear o sobrescribir.
    - columnas: lista con los nombres de las columnas, en orden.
    - filas: lista de diccionarios con las claves de columnas.
    """
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)


def guardarHistorial(ruta, historial):
    """Guarda el historial de una corrida en CSV.

    Parámetros:
    - ruta: archivo CSV de salida.
    - historial: lista de diccionarios con "generacion", "f", "factible" y "porcentajeFactibles".
    """
    columnas = ["generacion", "f", "factible", "porcentajeFactibles"]
    guardarCsv(ruta, columnas, historial)


def graficarConvergencia(ruta, nombreProblema, pf, historial):
    """Grafica la convergencia de una corrida: mejor f por generación.

    Los puntos no factibles se marcan con una X roja. El eje vertical usa escala
    logarítmica porque f cambia varios órdenes de magnitud durante la corrida.

    Parámetros:
    - ruta: archivo PNG de salida.
    - nombreProblema: texto para el título.
    - pf: valor de Pf usado en la corrida.
    - historial: lista de diccionarios del historial de la corrida.
    """
    generaciones = [h["generacion"] for h in historial]
    valores = [h["f"] for h in historial]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(generaciones, valores, color="tab:blue", label="Mejor f")
    noFactibles = [h for h in historial if not h["factible"]]
    ax.scatter([h["generacion"] for h in noFactibles], [h["f"] for h in noFactibles],
               marker="x", color="red", s=12, label="No factible")
    ax.set_title(f"Convergencia: {nombreProblema}, Pf = {pf}")
    ax.set_xlabel("Generación")
    ax.set_ylabel("Mejor f (escala logarítmica)")
    ax.set_yscale("log")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def graficarComparacion(ruta, nombreProblema, historialesPorPf):
    """Compara en una gráfica las curvas de convergencia de cada Pf.

    Parámetros:
    - ruta: archivo PNG de salida.
    - nombreProblema: texto para el título.
    - historialesPorPf: diccionario {pf: historial} de las corridas medianas.

    El eje vertical usa escala logarítmica para comparar curvas de distinta magnitud.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    for pf, historial in historialesPorPf.items():
        generaciones = [h["generacion"] for h in historial]
        valores = [h["f"] for h in historial]
        linea, = ax.plot(generaciones, valores, label=f"Pf = {pf}")
        noFactibles = [h for h in historial if not h["factible"]]
        ax.scatter([h["generacion"] for h in noFactibles], [h["f"] for h in noFactibles],
                   marker="x", color=linea.get_color(), s=12)
    ax.set_title(f"Comparación de Pf: {nombreProblema} (corridas medianas)")
    ax.set_xlabel("Generación")
    ax.set_ylabel("Mejor f (escala logarítmica)")
    ax.set_yscale("log")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)
