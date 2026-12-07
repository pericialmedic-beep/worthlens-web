# Vídeos animados WorthLens (Remotion, 0 €)
Personajes originales: **Lumi** (lupa menta del logo, la que habla) y **Bit** (robot coral, «el empleado IA»). Despacho nocturno navy, tipografía Fredoka.
Base: skill `remotion-dev/skills/remotion-best-practices` (skills.sh). Licencia Remotion gratis para particulares y empresas de hasta 3 personas.

1. Guion: `guiones/<id>.json` (5 frases: gancho, demo, más usos, «es fácil», cierre Comenta PALABRA). Cada frase con `visual.tipo` = caos | checks | tarjetas | dialogo | cta (campos en guiones/pymes-01.json).
2. Voz + tiempos: `SSL_CERT_FILE=~/.ccr/ca-bundle.crt python3 voz/voz.py guiones/<id>.json public/<id> es-ES-XimenaNeural +10%`
3. Música y efectos (sintetizados, sin derechos): `python3 voz/musica.py <segundos> public/<id>/sfx`
4. Vídeo mudo: `npx remotion render src/index.ts WorthLens /tmp/<id>-mudo.mp4 --props='{"id":"<id>"}' --muted --concurrency=4 --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`
5. Mezcla final: `python3 voz/mezcla.py public/<id> /tmp/<id>-mudo.mp4 /mnt/project-files/worthlens/videos/animados/<id>.mp4`
Requisitos: `npm i` aquí y `pip install edge-tts numpy`.
