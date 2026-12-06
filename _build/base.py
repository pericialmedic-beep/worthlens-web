"""Ajusta los enlaces internos a la ruta donde se publica la web.
BASE se lee de data/site.json ("base": "/worthlens-web" mientras se usa
pericialmedic-beep.github.io/worthlens-web; "" cuando worthlensmedia.com apunte a GitHub Pages).
Uso: python3 _build/base.py ."""
import json, pathlib, re, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
base = json.loads((root/'data/site.json').read_text())['base'].rstrip('/')
n = 0
for f in root.rglob('*.html'):
    if '_build' in f.parts: continue
    t = f.read_text()
    t2 = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{base}/', t)
    if t2 != t: f.write_text(t2); n += 1
print('base', repr(base), 'archivos', n)
