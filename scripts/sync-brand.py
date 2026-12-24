#!/usr/bin/env python3
"""Synchronize local HostCell copies from Clonalyzer-2; --check never writes."""
import argparse
import importlib.util
import json
from pathlib import Path

PORTAL = Path(__file__).resolve().parents[1]
BASE = PORTAL.parent
SOURCE = BASE / 'Clonalyzer-2'
spec = importlib.util.spec_from_file_location('hostcell_sync', SOURCE / 'scripts/hostcell_sync.py')
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)


def run(check):
    pending = []
    projects = ['CellSplit', 'PulseGrowth', 'MolarPrep', 'DiluteIt', 'flowjo-sweetspot-web',
                'Kinetic-Drive', 'Microbial-Kinetics-Lab', 'Empower-Cleaner',
                'Clonalyzer-2', 'BioReact-Lite', 'HostCell/ysi-processor']
    configs = [(PORTAL, c) for c in json.loads((PORTAL / 'hostcell-pages.json').read_text())]
    configs += [(BASE / p, json.loads((BASE / p / 'hostcell.json').read_text())) for p in projects]
    for project, config in configs:
        path = project / config.get('page', 'index.html')
        page = path.read_text()
        target = kit.place(page, kit.render(config))
        if project == PORTAL and path.parent.name == 'tools':
            target = target.replace('href="CITATION.cff"', 'href="../CITATION.cff"')
        if target != page:
            if check:
                pending.append(str(path))
            else:
                path.write_text(target)
        for name in (*kit.KIT, 'compat.css', 'compat.js'):
            source = SOURCE / 'assets/brand' / name
            dest = project / 'assets/brand' / name
            if dest.exists() and dest.read_bytes() == source.read_bytes():
                continue
            if check:
                pending.append(str(dest))
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(source.read_bytes())
    # Streamlit renders local HTML, so only its kit copies are synchronized here.
    for name in (*kit.KIT, 'compat.css', 'compat.js'):
        source = SOURCE / 'assets/brand' / name
        dest = BASE / 'BioReact-Lite/assets/brand' / name
        if dest.read_bytes() != source.read_bytes():
            if check:
                pending.append(str(dest))
            else:
                dest.write_bytes(source.read_bytes())
    for path in pending:
        print('Out of sync:', path)
    print(f'{len(configs)} HTML pages checked; {len(pending)} pending')
    return bool(pending)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    raise SystemExit(run(parser.parse_args().check))
