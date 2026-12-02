set -euo pipefail

cd "$(dirname "$0")"

nombreEntorno="busquedaArmonica"

if command -v conda >/dev/null 2>&1; then
    if ! conda env list | grep -qE "^${nombreEntorno}[[:space:]]"; then
        echo "Creando el entorno conda '${nombreEntorno}'..."
        conda env create -f environment.yml
    fi
    echo "Ejecutando src/main.py con el entorno '${nombreEntorno}'..."
    conda run --no-capture-output -n "${nombreEntorno}" python src/main.py
else
    echo "Conda no encontrado; ejecutando con python3..."
    python3 src/main.py
fi
