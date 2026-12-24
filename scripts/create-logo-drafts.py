from pathlib import Path
import json,shutil,html
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/brand/logo-drafts/v1'
OUT.mkdir(parents=True,exist_ok=True)
# All coordinates use the established 128-unit YSI/Clonalyzer grid.
logos=[
('cellsplit','CellSplit','Dos células hijas; geometría hexagonal tomada de CellBlock.',
 [('M40 14 64 28V54L40 68 16 54V28Z M88 60 112 74V100L88 114 64 100V74Z','9')],
 '<circle cx="40" cy="41" r="7" stroke-width="5.5"/><circle cx="88" cy="87" r="7" stroke-width="5.5"/>'),
('pulsegrowth','PulseGrowth','Una P abierta y una curva de crecimiento entre dos muestras.',
 [('M22 110V18H62C106 18 106 62 62 62H42','9'),('M42 103C70 103 60 78 82 78H108 M42 97v12 M108 72v12','5.5')],''),
('molarprep','MolarPrep','Una M abierta que contiene un matraz con nivel de líquido.',
 [('M20 110V18L64 62 108 18V110','9'),('M56 76v12L44 108h40L72 88V76 M56 76h16 M50 98h28','5.5')],''),
('diluteit','DiluteIt','Una D abierta y tres niveles decrecientes de concentración.',
 [('M22 110V18H54C124 18 124 110 54 110H42','9'),('M44 44h36 M44 64h26 M44 84h16','5.5')],''),
('flowjo-sweetspot','FlowJo SweetSpot','Una F abierta junto a un pico que representa la selección de señal.',
 [('M24 110V18H106 M24 58h40','9'),('M44 106C65 106 62 74 78 70S90 96 108 96','5.5')],''),
('kinetic-drive','Kinetic Drive','Una K abierta y una pendiente ascendente para las tasas cinéticas.',
 [('M22 18V110 M104 18 58 64 104 110','9'),('M40 98 48 37 M39 44 48 37 55 47','5.5')],''),
('microbial-kinetics','Microbial Kinetics Lab','Una célula hexagonal abierta con una curva de saturación para el crecimiento microbiano.',
 [('M104 40 64 16 22 40V88L64 112 104 88','9'),('M42 88C44 55 54 45 85 45','5.5')],''),
('bioreact-lite','BioReact Lite','Una B abierta y una trayectoria que alcanza el estado estacionario.',
 [('M22 110V18 M44 18h22C110 18 110 60 66 60H44 M44 60h28C118 60 118 110 72 110H44','9'),('M44 98C62 98 58 82 76 82H92','5.5')],''),
('empowerquant','EmpowerQuant','Una E abierta con un pico cromatográfico.',
 [('M106 18H22V110H106 M22 64h28','9'),('M44 92h16L72 44 84 92h24','5.5')],''),
]
manifest=[]
for slug,name,concept,paths,extra in logos:
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" fill="none">
  <title>{html.escape(name)}</title>
  <desc>{html.escape(concept)}</desc>
  <g stroke="#1a73e8" stroke-linecap="round" stroke-linejoin="round">
'''+''.join(f'    <path d="{d}" stroke-width="{w}"/>\n' for d,w in paths)+('    '+extra+'\n' if extra else '')+'''  </g>
</svg>
'''
 (OUT/(slug+'-mark.svg')).write_text(svg)
 manifest.append(dict(slug=slug,name=name,concept=concept,status='approved',svg=slug+'-mark.svg'))
# Clonalyzer already shares YSI's vector language; retain its established drawing.
shutil.copyfile(ROOT.parent/'Clonalyzer-2/assets/brand/clonalyzer-mark.svg',OUT/'clonalyzer-mark.svg')
manifest.append(dict(slug='clonalyzer',name='Clonalyzer 2',concept='C abierta con dos curvas de crecimiento. Se conserva el dibujo existente como control de consistencia.',status='existing',svg='clonalyzer-mark.svg'))
shutil.copyfile(ROOT.parent/'ysi-processor/assets/brand/ysi-mark.svg',OUT/'ysi-reference.svg')
shutil.copyfile(ROOT.parent/'CellBlock-Master/apps/web/public/logo-mark.png',OUT/'cellblock-reference.png')
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
(ROOT/'logos.html').write_text('''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HostCell · Logos de las aplicaciones</title><style>
:root{color-scheme:light;font-family:system-ui,-apple-system,Segoe UI,sans-serif;color:#1f2328;background:#f6f8fb}*{box-sizing:border-box}body{margin:0}header{padding:28px max(20px,calc((100% - 1200px)/2));background:#fff;border-bottom:1px solid #d9dfe7}header a{color:#1557b0;font-size:13px;text-underline-offset:3px}h1{font-size:28px;letter-spacing:-.8px;margin:16px 0 8px}p{line-height:1.6;margin:0;color:#59616b}main{max-width:1240px;margin:auto;padding:24px 20px 48px}.intro{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:24px}.reference{display:flex;align-items:center;gap:20px;background:#fff;border:1px solid #d9dfe7;padding:20px;border-radius:10px}.reference img{width:64px;height:64px;object-fit:contain}.reference strong{display:block;font-size:15px}.reference p{font-size:13px}.toolbar{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:20px 0}button{border:1px solid #b7c0cc;background:#fff;border-radius:7px;padding:8px 14px;font:500 14px system-ui;color:#1557b0;cursor:pointer}button[aria-pressed=true]{background:#e8f0fe;border-color:#1a73e8}button:focus-visible,a:focus-visible{outline:2px solid #1a73e8;outline-offset:3px}.toolbar span{font-size:13px;color:#59616b;margin-right:auto}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}article{min-width:0;background:#fff;border:1px solid #d9dfe7;border-radius:10px;overflow:hidden}.display{height:220px;display:flex;align-items:center;justify-content:center;background:#fff;border-bottom:1px solid #d9dfe7}.display>img{width:128px;height:128px;object-fit:contain}.sizes{height:64px;display:flex;gap:20px;align-items:center;justify-content:center;background:#fff;border-bottom:1px solid #d9dfe7}.size{display:flex;align-items:center;gap:6px}.size small{font-size:11px;color:#59616b}.info{padding:20px}.info h2{font-size:17px;margin:0 0 8px}.info p{font-size:13px;min-height:63px}.downloads{display:flex;gap:14px;flex-wrap:wrap;margin-top:16px}.downloads a{font-size:13px;color:#1557b0;text-underline-offset:3px}.caption{font-size:12px;color:#59616b;margin:20px 0}.context{display:flex;align-items:center;gap:10px;background:#f6f8fb;border:1px solid #d9dfe7;padding:12px;margin-top:16px;border-radius:7px}.context img{width:32px;height:32px}.context strong{font-size:14px}.context small{display:block;font-size:12px;color:#59616b}.dark .display,.dark .sizes{background:#10191f}.dark .sizes small{color:#abbcc2}.mono .display img,.mono .sizes img{filter:grayscale(1) brightness(.3)}.dark.mono .display img,.dark.mono .sizes img{filter:brightness(0) invert(1)}@media(max-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){.grid,.intro{grid-template-columns:1fr}.display{height:190px}h1{font-size:24px}.reference{padding:16px}}
</style></head><body><header><a href="index.html">HostCell Lab Suite</a><h1>Una familia de símbolos para HostCell</h1><p>Familia aprobada · Trazos abiertos, una sola tinta y un motivo propio para cada aplicación.</p></header><main><section class="intro" aria-label="Referencias"><div class="reference"><img src="assets/brand/logo-drafts/v1/ysi-reference.svg" alt="Logo actual de YSI Processor"><div><strong>YSI Processor</strong><p>Letra, trazos redondeados y azul #1a73e8.</p></div></div><div class="reference"><img src="assets/brand/logo-drafts/v1/cellblock-reference.png" alt="Símbolo actual de CellBlock"><div><strong>CellBlock</strong><p>Geometría celular y estructura modular.</p></div></div></section><div class="toolbar" aria-label="Opciones de comparación"><span>Comparar legibilidad · <a href="assets/brand/logo-drafts/v1/hostcell-logos-v1.zip" download>Descargar SVG y PNG</a></span><button type="button" id="dark" aria-pressed="false">Fondo oscuro</button><button type="button" id="mono" aria-pressed="false">Monocromo</button></div><section class="grid" aria-label="Propuestas de logos">'''+''.join(f'''<article><div class="display"><img src="assets/brand/logo-drafts/v1/{x['svg']}" alt="{html.escape(x['concept'])}"></div><div class="sizes">'''+''.join(f'<div class="size"><img src="assets/brand/logo-drafts/v1/{x["svg"]}" width="{size}" height="{size}" alt=""><small>{size} px</small></div>' for size in [16,32,48])+f'''</div><div class="info"><h2>{x['name']}</h2><p>{html.escape(x['concept'])}</p><div class="context"><img src="assets/brand/logo-drafts/v1/{x['svg']}" alt=""><div><strong>{x['name']}</strong><small>HostCell Lab Suite</small></div></div><div class="downloads"><a href="assets/brand/logo-drafts/v1/{x['svg']}" download>SVG</a><a href="assets/brand/logo-drafts/v1/{x['slug']}-512.png" download>PNG 512</a></div></div></article>''' for x in manifest)+'''</section><p class="caption">Los SVG son editables. Los nueve símbolos nuevos ya están aprobados para las aplicaciones de HostCell. YSI Processor y CellBlock se conservan como referencias; Clonalyzer mantiene su símbolo actual.</p></main><script>for(const id of ['dark','mono'])document.getElementById(id).addEventListener('click',e=>{const active=document.body.classList.toggle(id);e.currentTarget.setAttribute('aria-pressed',String(active));});</script></body></html>''')
print(len(logos),'new vector proposals; Clonalyzer retained; logos.html created')
