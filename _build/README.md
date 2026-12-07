# Cómo se construye la web
1. Edita `data/hotlinks.json` (HotLinks verificados) o los datos de `_build/home4.py`.
2. Ejecuta desde la raíz del repositorio:
   python3 _build/build.py . && python3 _build/home4.py . && python3 _build/negocio.py . && python3 _build/resenas.py . && python3 _build/base.py . && python3 _build/sitemap.py .
3. Haz commit y push a `main`: GitHub Pages publica solo.
