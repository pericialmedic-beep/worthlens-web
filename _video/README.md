# Vídeos TikTok «Prompt del día»
Generador 0 €: Pillow + numpy + ffmpeg. 1080x1920, 30 fps, 25-27 s, contenido dentro de la zona segura de TikTok.
- Guiones: `_video/guiones.json` (un objeto por vídeo: gancho, subgancho, prompt, resultado[4], truco, pregunta, texto_tiktok, hashtags).
- Renderizar: `python3 _video/render.py _video/guiones.json /mnt/project-files/worthlens/videos/semana-N/ [id ...]`
- Salida: `<id>.mp4` + `<id>.txt` (descripción + hashtags para pegar).
Estructura: gancho 2,4 s → prompt que se escribe → ejemplo de respuesta → truco → pregunta para comentarios + regalo (chuleta en el perfil).

## Voz en off (0 €)
Hugging Face está bloqueado en la red del entorno; las mismas voces Piper oficiales se bajan de la copia en GitHub de sherpa-onnx (traen .onnx y .onnx.json):
```
pip install piper-tts
curl -L -o davefx.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_ES-davefx-medium.tar.bz2 && tar xjf davefx.tar.bz2
WL_VOICE=vits-piper-es_ES-davefx-medium/es_ES-davefx-medium.onnx python3 _video/render.py _video/guiones.json <salida>/
```
Voz elegida: es_ES-davefx-medium (masculina, España). Alternativa: es_ES-sharvard-medium (2 voces: `M`=0, `F`=1).

### Voz elegida (6-12-2026): Microsoft Elvira
Las voces Piper y Kokoro sonaban robóticas para el titular. Ahora: `pip install edge-tts` y
`WL_VOICE=edge:es-ES-ElviraNeural python3 _video/render.py _video/guiones.json <salida>/` (necesita speech.platform.bing.com en la red del entorno; ya permitido).
Ajustes: WL_RATE (por defecto +15%), WL_PITCH. Alternativas: es-ES-AlvaroNeural (hombre), es-ES-XimenaNeural.
