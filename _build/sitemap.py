"""sitemap.xml y robots.txt para Google. Uso: python3 _build/sitemap.py . (después de base.py)"""
import sys, json, pathlib, datetime
root = pathlib.Path(sys.argv[1]).resolve()
site = json.loads((root/'data/site.json').read_text())
dom = site.get('dominio', 'https://pericialmedic-beep.github.io') + site['base']
hoy = datetime.date.today().isoformat()
urls = []
for f in sorted(root.rglob('*.html')):
    rel = f.relative_to(root).as_posix()
    if rel.startswith(('_', 'v/', 'node_modules')) or '/_' in rel or rel == '404.html' or rel.startswith('enlaces/'): continue
    urls.append(dom + '/' + (rel[:-10] if rel.endswith('index.html') else rel))
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in urls) + '</urlset>\n')
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {dom}/sitemap.xml\n')
print(len(urls), 'urls')
