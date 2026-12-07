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
    # HotLinks con src por página para saber en Hotmart qué página vende (ventas por SRC)
    page = 'web-' + (f.parent.name if f.name == 'index.html' and f.parent != root else f.stem)
    t2 = re.sub(r'href="(https://go\.hotmart\.com/[A-Z0-9]+)"', lambda m: f'href="{m.group(1)}?src={page}"', t2)
    if t2 != t: f.write_text(t2); n += 1
print('base', repr(base), 'archivos', n)
