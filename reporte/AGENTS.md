# AGENTS.md

Instrucciones para redactar el reporte del reto 2 (Búsqueda Armónica con manejo de restricciones por jerarquías estocásticas).

## Archivos

- `reporte_reto2.tex`: archivo principal con la plantilla de artículo de la ACM (`acmart`, formato `acmsmall`). Contiene el título, los autores y los `\input` de las partes. Es el único que compila `compilarReporte.sh`.
- `secciones/resumen.tex`: resumen en español e inglés y palabras clave en ambos idiomas.
- `secciones/introduccion.tex`: sección de Introducción.
- `secciones/trabajosRelacionados.tex`: sección de Trabajos relacionados (al menos tres).
- `secciones/desarrollo.tex`: incluye los archivos de `secciones/desarrollo/` (problemas, propuesta de solución, pruebas y resultados, discusión).
- `secciones/conclusiones.tex`: sección de Conclusiones.
- `secciones/trabajoFuturo.tex`: sección de Trabajo a futuro.
- `secciones/referencias.tex`: bibliografía con el estilo `ACM-Reference-Format`.
- `referencias.bib`: fuentes en formato BibTeX.

Redacta cada parte en su archivo. No cambies la estructura de archivos sin que el usuario lo pida.

## Extensión

El artículo debe tener exactamente 12 páginas, incluidas las referencias. Cada párrafo debe ocupar como máximo 5 líneas en el PDF. Sé breve. Explica el porqué de las decisiones y los conceptos antes que los detalles técnicos. No expliques algo que no sea necesario para entenderlo.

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
- El pseudocódigo va en entornos `algorithm` con `algpseudocode`, con título y palabras reservadas en español. No pongas código dentro del párrafo.

## Contenido

El desarrollo debe cubrir, en este orden:
1. Descripción de los problemas (resorte de compresión y viga soldada).
2. Propuesta de solución, la sección más importante, con los pasos de la búsqueda armónica con ranking estocástico y su pseudocódigo.
3. Pruebas y resultados, con los valores de Pf solicitados, 30 corridas por combinación, las tablas de resultados y las gráficas de convergencia.
4. Discusión de resultados, respondiendo qué comportamiento tienen las gráficas, qué valor de Pf fue mejor en cada problema y cómo se distribuyen las soluciones factibles e infactibles en la corrida mediana.

La introducción presenta el problema y el objetivo. Las conclusiones resumen los hallazgos y los aspectos a mejorar, y el trabajo a futuro propone mejoras al diseño algorítmico y otras técnicas. Las referencias van en `referencias.bib`.

## Verificación

Antes de terminar, compila con `./compilarReporte.sh` y confirma que el PDF tiene 12 páginas. La clase `acmart`, `algorithm` y `algpseudocode` se instalaron en el árbol de usuario de TeX (`~/Library/texmf`).