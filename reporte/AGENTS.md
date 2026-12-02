# AGENTS.md

Instrucciones para redactar el reporte del reto 2 (Búsqueda Armónica con manejo de restricciones por jerarquías estocásticas).

## Archivos

- `reporte_reto2.tex`: archivo principal. Contiene la portada, el índice y los `\input` de las partes. Es el único que compila `compilarReporte.sh`.
- `secciones/introduccion.tex`: capítulo de Introducción.
- `secciones/desarrollo.tex`: capítulo de Desarrollo. Incluye los archivos de `secciones/desarrollo/`.
- `secciones/conclusiones.tex`: capítulo de Conclusiones.
- `secciones/referencias.tex`: sección de Referencias.
- `referencias.bib`: fuentes en formato BibTeX.

Redacta cada parte en su archivo. No cambies la estructura de archivos sin que el usuario lo pida.

## Extensión

El reporte debe tener menos de 15 páginas. Sé breve. Explica el porqué de las decisiones y los conceptos antes que los detalles técnicos. No expliques algo que no sea necesario para entenderlo.

## Estilo de redacción

- Redacta en tono académico e impersonal, en pasado.
- No uses viñetas ni listas con guiones.
- No uses guiones de ningún tipo en el texto, ni cortos ni largos.
- No uses dos puntos en el texto.
- Evita adjetivos innecesarios.
- Usa conectores entre párrafos para dar continuidad al texto.
- No agregues formato al texto: nada de negritas, cursivas ni subrayados.

## Tablas y figuras

- Usa tablas y figuras cuando aporten información que sea más clara en ese formato.
- Cada tabla y cada figura tiene título. El título de la tabla va arriba y el de la figura va abajo.
- Haz referencia a cada tabla y figura desde el texto antes de que aparezca.
- Si se necesita mostrar código o pseudocódigo, colócalo dentro de una figura con título, en tipografía monoespaciada. No pongas código dentro del párrafo.

## Contenido

El desarrollo debe cubrir, en este orden:
1. Descripción de los problemas (resorte de compresión y viga soldada).
2. Búsqueda armónica con ranking estocástico, incluyendo su pseudocódigo como figura.
3. Configuración y resultados experimentales, con la tabla de resultados y las gráficas de convergencia.
4. Análisis de resultados, respondiendo qué comportamiento tienen las gráficas, qué valor de Pf fue mejor en cada problema y cómo se distribuyen las soluciones factibles e infactibles en la corrida mediana.

La introducción presenta el problema y el objetivo. Las conclusiones resumen los hallazgos, mencionan aspectos a mejorar y proponen trabajo a futuro. Las referencias van en `referencias.bib`.

## Verificación

Antes de terminar, compila con `./compilarReporte.sh` y revisa que el PDF tenga menos de 10 páginas y que no queden referencias sin resolver.
