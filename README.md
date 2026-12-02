# Búsqueda Armónica con jerarquías estocásticas

Implementación de Búsqueda Armónica (Harmony Search) con manejo de restricciones mediante ranking estocástico de Runarsson y Xin Yao. Resuelve el diseño de un resorte de compresión y de una viga soldada, con Pf en {0.2, 0.45, 0.8} y 30 corridas por caso.

## Requisitos

- Conda (recomendado) o Python 3.11
- `matplotlib`

## Ejecución

Con el script incluido:

```bash
./reto2.sh
```

O manualmente con conda:

```bash
conda env create -f environment.yml
conda activate busquedaArmonica
python src/main.py
```

Los resultados se guardan en `resultados/`.