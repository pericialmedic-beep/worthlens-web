# Vídeos TikTok «Prompt del día»
Generador 0 €: Pillow + numpy + ffmpeg. 1080x1920, 30 fps, 25-27 s, contenido dentro de la zona segura de TikTok.
- Guiones: `_video/guiones.json` (un objeto por vídeo: gancho, subgancho, prompt, resultado[4], truco, pregunta, texto_tiktok, hashtags).
- Renderizar: `python3 _video/render.py _video/guiones.json /mnt/project-files/worthlens/videos/semana-N/ [id ...]`
- Salida: `<id>.mp4` + `<id>.txt` (descripción + hashtags para pegar).
Estructura: gancho 2,4 s → prompt que se escribe → ejemplo de respuesta → truco → pregunta para comentarios + regalo (chuleta en el perfil).
