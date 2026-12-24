# Identidad visual compartida · diciembre de 2026

La fuente es `../Clonalyzer-2/assets/brand` y su generador `scripts/hostcell_sync.py`.
El portal, sus once fichas, la copia integrada de YSI y las aplicaciones hermanas
usan cabecera clara, azul #1a73e8, superficies blancas, tipografía del sistema y
firma oscura con textura. Los nueve logos nuevos fueron aprobados e instalados. Los símbolos de YSI,
CellBlock y Clonalyzer se conservan.

`compat.css` adapta los tokens de las pantallas anteriores y conserva sus controles,
identificadores y cálculos. Las PWA incluyen los recursos nuevos en una caché versionada.
Todos los repositorios de la suite tienen licencia MIT y un enlace visible en el pie.
BioReact Lite usa su versión actual de navegador; se conservan el simulador y
los controles incorporados en los cambios recientes de GitHub.

Las animaciones nuevas quedan pendientes mediante `animation: "pending"`; no se
monta un gráfico ni aparece un botón de pausa vacío. YSI conserva su animación
existente, también en la copia integrada. YSI comparte ahora las barras fijas sin cambiar su animación. CellBlock no se modifica. La revisión y personalización de cada programa se hará por separado.

Desde este repositorio:

```sh
python3 scripts/sync-brand.py
python3 scripts/sync-brand.py --check
```

El segundo comando no escribe. Se requieren los repositorios hermanos en sus rutas
locales actuales. Los archivos de compatibilidad se mantienen en Clonalyzer, no en
las copias. YSI conserva su animación específica al sincronizar las barras compartidas.

Validación: 25 páginas HTML a 1440, 900 y 390 px, sin desbordamiento horizontal ni
excepciones JavaScript; apertura y cierre de diálogos; pruebas del generador;
verificación de las calculadoras MolarPrep y DiluteIt y uso offline de las cuatro PWA. Los JavaScript de cálculo no cambian.

## Logos aprobados

Los maestros SVG de producción están en `assets/brand/logos`. Cada app tiene una
copia del suyo en `assets/brand` y su `hostcell.json` apunta al SVG. El catálogo
y las once fichas muestran los mismos símbolos, incluidos los originales de YSI y Clonalyzer.

Para volver a instalar las formas aprobadas y generar sus PNG:

```sh
python3 scripts/apply-approved-logos.py
python3 scripts/sync-brand.py
HOSTCELL_CHROMIUM=/usr/bin/google-chrome node scripts/render-approved-logos.cjs
```

El renderizador requiere Playwright. Los iconos normales y de Apple llevan fondo
blanco. Los maskable usan el 72 % del lienzo y mantienen toda la tinta dentro del
círculo seguro de radio 40 %. Las cuatro PWA tienen caché versionada para estos recursos.

## Barras fijas y texto

La cabecera y el pie se mantienen visibles. `shell.css` define el diseño común y
`hostcell.js` mide ambas barras con `ResizeObserver` para reservar espacio sin tapar
el contenido. La animación original de Clonalyzer está activa. YSI conserva su rack.
Los demás programas mantienen pendiente su animación.

Los selectores existentes de CellSplit, PulseGrowth, MolarPrep, DiluteIt y Kinetic
Drive están en `footer_extra`. Conservan los identificadores y las traducciones
originales. No se impone un idioma único.

El texto de interfaz usa instrucciones breves, verbos directos y términos concretos.
Se evitan el punto y coma, el guion largo y las explicaciones repetidas. Las ecuaciones
y los criterios científicos siguen disponibles en los apartados de métodos.

La comprobación de navegador está en `scripts/verify-suite-shell.cjs`. Con los
repositorios servidos desde su carpeta padre en el puerto 8765:

```sh
HOSTCELL_CHROMIUM=/usr/bin/google-chrome node scripts/verify-suite-shell.cjs
```

Comprueba cinco tamaños de ventana, barras fijas al desplazar, espacio para el
contenido, controles del pie, idiomas, pausa de animación y cuatro PWA sin conexión.

## Márgenes laterales

Las once apps y la copia integrada de YSI usan `.hc-app-content` en el contenedor
principal. El patrón se tomó de FlowJo SweetSpot Web: 20 px interiores y un marco
centrado de hasta 1480 px. La cabecera y el pie comparten la misma alineación.
Los límites de ancho locales de las calculadoras y de las pantallas de carga
ya no añaden márgenes distintos.

Los valores comunes son `--hc-content-gutter` y `--hc-content-max-width` en
`Clonalyzer-2/assets/brand/shell.css`. Para comprobar los márgenes con Playwright:

```sh
HOSTCELL_CHROMIUM=/usr/bin/google-chrome node scripts/verify-suite-margins.cjs
```

La comprobación compara cada app con FlowJo en siete anchos, de 320 a 2560 px,
e incluye las pantallas de carga y resultados de Clonalyzer y YSI.
