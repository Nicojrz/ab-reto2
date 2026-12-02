#!/usr/bin/env bash
# Compila reporte_reto2.tex con latexmk y mueve los archivos generados a la carpeta output/.
# Parámetros: ninguno. Retorna código 0 si la compilación y el movimiento terminan bien.
set -euo pipefail

# Agrega las herramientas de MacTeX al PATH (VS Code y otras apps no siempre lo heredan).
export PATH="/Library/TeX/texbin:${PATH}"

# Ubica la carpeta del script para que las rutas relativas funcionen desde cualquier lugar.
cd "$(dirname "$0")"

archivoFuente="reporte_reto2.tex"
nombreBase="${archivoFuente%.tex}"
carpetaSalida="output"

# Compila el documento; latexmk genera el PDF y los archivos auxiliares.
latexmk -pdf "${archivoFuente}"

mkdir -p "${carpetaSalida}"

# Mueve el PDF final y los archivos auxiliares (si existen) a output/.
for extension in pdf aux log out fdb_latexmk fls synctex.gz; do
    if [ -f "${nombreBase}.${extension}" ]; then
        mv "${nombreBase}.${extension}" "${carpetaSalida}/"
    fi
done

echo "Listo: archivos generados en ${carpetaSalida}/"
