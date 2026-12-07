"""Prepara la publicación del día: deja el vídeo en v/ (enlace directo en Pages)
y borra de v/ los vídeos de más de 14 días. Imprime el post listo para Metricool.
Uso: python3 _publicar/preparar.py [AAAA-MM-DD]"""
import json, sys, shutil, datetime, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
cola = json.loads((root/'_publicar/cola.json').read_text())
site = json.loads((root/'data/site.json').read_text())
hoy = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
post = next((p for p in cola if p['fecha'] == hoy), None)
if not post: sys.exit(f'No hay vídeo en la cola para {hoy}: renderiza uno y añádelo a _publicar/cola.json')
src = pathlib.Path('/mnt/project-files/worthlens/videos/animados')/post['video']
dst = root/'v'/post['video']
if not dst.exists():
    if not src.exists(): sys.exit(f'Falta el vídeo {src}')
    shutil.copy(src, dst)
limite = datetime.date.fromisoformat(hoy) - datetime.timedelta(days=14)
vivos = {p['video'] for p in cola if datetime.date.fromisoformat(p['fecha']) >= limite}
for f in (root/'v').glob('*.mp4'):
    if f.name not in vivos: f.unlink()
dominio = site.get('dominio', 'https://pericialmedic-beep.github.io')
post['url_video'] = f"{dominio}{site['base']}/v/{post['video']}"
post['redes'] = ['tiktok', 'instagram (reel)', 'youtube (short)']
print(json.dumps(post, ensure_ascii=False, indent=1))
