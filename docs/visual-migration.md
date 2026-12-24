# Identidad visual compartida · diciembre de 2026

La fuente es `../Clonalyzer-2/assets/brand` y su generador `scripts/hostcell_sync.py`.
El portal, sus once fichas, la copia integrada de YSI y las aplicaciones hermanas
usan cabecera clara, azul #1a73e8, superficies blancas, tipografía del sistema y
firma oscura con textura. Los iconos existentes se conservan; no se han diseñado logos nuevos.

`compat.css` adapta los tokens de las pantallas anteriores y conserva sus controles,
identificadores y cálculos. Las PWA incluyen los recursos nuevos en una caché versionada.
Los proyectos sin licencia no muestran un enlace a una licencia inventada.
BioReact Lite usa su versión actual de navegador; se conservan el simulador y
los controles incorporados en los cambios recientes de GitHub.

Las animaciones nuevas quedan pendientes mediante `animation: "pending"`; no se
monta un gráfico ni aparece un botón de pausa vacío. YSI conserva su animación
existente, también en la copia integrada. El repositorio original de YSI y CellBlock
no se modifican. La revisión y personalización de cada programa se hará por separado.

Desde este repositorio:

```sh
python3 scripts/sync-brand.py
python3 scripts/sync-brand.py --check
```

El segundo comando no escribe. Se requieren los repositorios hermanos en sus rutas
locales actuales. Los archivos de compatibilidad se mantienen en Clonalyzer, no en
las copias. YSI original queda excluido para conservar su identidad ya aprobada.

Validación: 25 páginas HTML a 1440, 900 y 390 px, sin desbordamiento horizontal ni
excepciones JavaScript; apertura y cierre de diálogos; pruebas del generador;
verificación de las calculadoras MolarPrep y DiluteIt y uso offline de las cuatro PWA. Los JavaScript de cálculo no cambian.
