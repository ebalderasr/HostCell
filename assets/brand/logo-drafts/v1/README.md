# HostCell · Logos, versión 1 aprobada

Nueve símbolos nuevos y Clonalyzer como control de consistencia. Los originales de
YSI Processor y CellBlock se incluyen como referencias y no se modifican.

La propuesta combina el trazo azul abierto de YSI con la geometría celular de CellBlock.
Cada app tiene un fenómeno propio: división, crecimiento, molaridad, dilución,
selección de señal, pendiente, saturación, estado estacionario o cromatografía.

- Maestros: SVG de 128 × 128, transparentes, azul #1a73e8.
- Jerarquía: trazo principal de 9 y motivo de 5.5, extremos redondeados.
- Exportaciones: PNG transparentes a 16, 32, 180, 192 y 512 px.
- Revisión: `logos.html`, fondo claro/oscuro, monocromo y cabecera a 32 px.
- Estado: aprobados e instalados en cabeceras, favicons, iconos PWA y portal.

Kinetic Drive usa una pendiente ascendente; Microbial Kinetics usa una célula
hexagonal con saturación, para distinguir ambas apps también en tamaños pequeños.

Las formas fueron aprobadas por el autor. Los maestros de producción se encuentran en
`assets/brand/logos` y en cada repositorio. Las versiones maskable de producción usan
el 72 % del lienzo y fondo blanco para mantener el símbolo dentro del círculo seguro.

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
