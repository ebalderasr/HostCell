# HostCell · Logos, propuesta 1

Nueve símbolos nuevos y Clonalyzer como control de consistencia. Los originales de
YSI Processor y CellBlock se incluyen como referencias y no se modifican.

La propuesta combina el trazo azul abierto de YSI con la geometría celular de CellBlock.
Cada app tiene un fenómeno propio: división, crecimiento, molaridad, dilución,
selección de señal, pendiente, saturación, estado estacionario o cromatografía.

- Maestros: SVG de 128 × 128, transparentes, azul #1a73e8.
- Jerarquía: trazo principal de 9 y motivo de 5.5, extremos redondeados.
- Exportaciones: PNG transparentes a 16, 32, 180, 192 y 512 px.
- Revisión: `logos.html`, fondo claro/oscuro, monocromo y cabecera a 32 px.
- Estado: propuestas; no sustituyen todavía favicons, iconos PWA ni logos instalados.

Kinetic Drive usa una pendiente ascendente; Microbial Kinetics usa una célula
hexagonal con saturación, para distinguir ambas apps también en tamaños pequeños.

La guía `Clonalyzer-2/DESIGN.md`, sección 8, pide aprobar la forma antes de publicarla
como identidad de las aplicaciones. Esta galería publica las propuestas para esa revisión.
Los iconos PWA maskable y sus márgenes se prepararán al elegir las formas definitivas.

## Regeneración

Desde HostCell, con los repositorios hermanos disponibles:

```sh
python3 scripts/create-logo-drafts.py
python3 -m http.server 8765
```

En otra terminal, con Playwright instalado:

```sh
HOSTCELL_CHROMIUM=/usr/bin/google-chrome node scripts/render-logo-drafts.cjs
```

`HOSTCELL_CHROMIUM` es opcional si Playwright ya tiene su navegador instalado.
El renderizador exporta los PNG y verifica la galería a 1440, 900 y 390 px.
