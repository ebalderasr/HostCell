#!/usr/bin/env python3
"""Install the approved HostCell logo family into the local suite repositories."""
from pathlib import Path
import importlib.util
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
DRAFTS = ROOT / 'assets/brand/logo-drafts/v1'
APPS = {
    'cellsplit': ('CellSplit', 'cellsplit.html', 'CellSplit'),
    'pulsegrowth': ('PulseGrowth', 'pulsegrowth.html', 'PulseGrowth'),
    'molarprep': ('MolarPrep', 'molarprep.html', 'MolarPrep'),
    'diluteit': ('DiluteIt', 'diluteit.html', 'DiluteIt'),
    'flowjo-sweetspot': ('flowjo-sweetspot-web', 'flowjo-sweetspot.html', 'Flowjo Sweetspot Web'),
    'kinetic-drive': ('Kinetic-Drive', 'kinetic-drive.html', 'Kinetic Drive'),
    'microbial-kinetics': ('Microbial-Kinetics-Lab', 'microbial-kinetics-lab.html', 'Microbial Kinetics Lab'),
    'bioreact-lite': ('BioReact-Lite', 'bioreact-lite.html', 'BioReact Lite'),
    'empowerquant': ('Empower-Cleaner', 'empower-cleaner.html', 'Empower-Cleaner'),
}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def icons(page, mark, apple):
    page = re.sub(r'^[ \t]*<link\b[^>]*rel="(?:icon|shortcut icon|apple-touch-icon)"[^>]*>\s*\n?', '', page, flags=re.M)
    fallback = mark.replace('-mark.svg', '-favicon-32.png')
    return page.replace('</head>', f'<link rel="icon" type="image/png" sizes="32x32" href="{fallback}">\n'
                        f'<link rel="icon" type="image/svg+xml" sizes="any" href="{mark}">\n'
                        f'<link rel="apple-touch-icon" sizes="180x180" href="{apple}">\n</head>')


def apply():
    spec = importlib.util.spec_from_file_location('hostcell_sync', BASE / 'Clonalyzer-2/scripts/hostcell_sync.py')
    kit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kit)
    portal_marks = ROOT / 'assets/brand/logos'
    portal_marks.mkdir(parents=True, exist_ok=True)
    catalog = (ROOT / 'index.html').read_text()
    configs = json.loads((ROOT / 'hostcell-pages.json').read_text())
    tool_marks = {}
    production = []
    for slug, (folder, tool, label) in APPS.items():
        project = BASE / folder
        brand = project / 'assets/brand'
        mark = f'assets/brand/{slug}-mark.svg'
        shutil.copyfile(DRAFTS / f'{slug}-mark.svg', project / mark)
        shutil.copyfile(DRAFTS / f'{slug}-mark.svg', portal_marks / f'{slug}-mark.svg')
        config = json.loads((project / 'hostcell.json').read_text())
        config['mark'] = mark
        config.pop('legacy_mark', None)
        config.pop('logo_html', None)
        write_json(project / 'hostcell.json', config)
        page = kit.place((project / 'index.html').read_text(), kit.render(config))
        page = icons(page, mark, f'assets/brand/{slug}-icon-180.png')
        (project / 'index.html').write_text(page)
        worker = project / 'sw.js'
        if worker.exists():
            manifest = json.loads((project / 'manifest.json').read_text())
            manifest['theme_color'] = '#1a73e8'
            manifest['background_color'] = '#f6f8fb'
            manifest['icons'] = [
                {'src': f'./icon-{size}.png', 'sizes': f'{size}x{size}', 'type': 'image/png', 'purpose': 'any'}
                for size in (192, 512)
            ] + [
                {'src': f'./icon-maskable-{size}.png', 'sizes': f'{size}x{size}', 'type': 'image/png', 'purpose': 'maskable'}
                for size in (192, 512)
            ]
            write_json(project / 'manifest.json', manifest)
            text = worker.read_text()
            text = re.sub(r'(const CACHE_(?:NAME|VERSION) = [\'"])([^\'"]+)',
                          lambda m: m[1] + re.sub(r'-logos-v\d+$', '', m[2]) + '-logos-v1', text, count=1)
            additions = [f'./{mark}', f'./assets/brand/{slug}-icon-180.png', f'./assets/brand/{slug}-favicon-32.png',
                         './icon-maskable-192.png', './icon-maskable-512.png']
            missing = [x for x in additions if x not in text]
            if missing:
                text = re.sub(r'(const (?:ASSETS|APP_SHELL) = \[)',
                              lambda m: m[0] + '\n' + ''.join('  ' + json.dumps(x) + ',\n' for x in missing), text, count=1)
            worker.write_text(re.sub(r'\n{3,}', '\n\n', text))
        tool_marks[tool] = (slug, label)
        production.append({'slug': slug, 'folder': folder, 'name': config['name'], 'svg': f'{slug}-mark.svg', 'status': 'approved'})
    # The established reference symbols accompany their portal cards unchanged.
    for slug, folder, svg, tool, label in [
        ('ysi', 'ysi-processor', 'ysi-mark.svg', 'ysi-processor.html', 'YSI Processor'),
        ('clonalyzer', 'Clonalyzer-2', 'clonalyzer-mark.svg', 'clonalyzer.html', 'Clonalyzer 2'),
    ]:
        shutil.copyfile(BASE / folder / 'assets/brand' / svg, portal_marks / f'{slug}-mark.svg')
        tool_marks[tool] = (slug, label)
        production.append({'slug': slug, 'folder': None, 'name': label, 'svg': f'{slug}-mark.svg'})
    write_json(portal_marks / 'manifest.json', production)
    for tool, (slug, label) in tool_marks.items():
        for config in configs:
            if config['page'] == f'tools/{tool}':
                config['mark'] = f'../assets/brand/logos/{slug}-mark.svg'
                config.pop('logo_html', None)
        path = ROOT / 'tools' / tool
        text = path.read_text()
        text, count = re.subn(r'(<div class="tool-hero__icon"[^>]*>)\s*<svg\b.*?</svg>',
                             lambda m: m[1] + f'\n        <img src="../assets/brand/logos/{slug}-mark.svg" alt="" width="56" height="56">',
                             text, count=1, flags=re.S)
        # On subsequent runs the existing <img> already uses the approved mark.
        if count != 1 and f'../assets/brand/logos/{slug}-mark.svg' not in text:
            raise RuntimeError(f'Missing hero logo: {tool}')
        text = icons(text, f'../assets/brand/logos/{slug}-mark.svg',
                     f'../assets/brand/logos/{slug}-icon-180.png')
        path.write_text(text)
        pattern = (r'(<div class="md-card[^\"]*" role="group" aria-label="' + re.escape(label)
                   + r'">.*?<div class="md-card__icon-container[^\"]*">)\s*<svg\b.*?</svg>')
        catalog, count = re.subn(pattern, lambda m: m[1] +
                                f'\n              <img src="assets/brand/logos/{slug}-mark.svg" alt="" width="36" height="36">',
                                catalog, count=1, flags=re.S)
        if count != 1 and f'assets/brand/logos/{slug}-mark.svg' not in catalog:
            raise RuntimeError(f'Missing catalog logo: {label}')
    (ROOT / 'index.html').write_text(catalog)
    write_json(ROOT / 'hostcell-pages.json', configs)
    print('9 application logos and 11 portal cards installed; render PNG icons before deploying.')


if __name__ == '__main__':
    apply()
