# Publicación automática (Metricool)
Cada día, en la revisión de las 8:34 Madrid:
1. Renderizar el vídeo animado del día (_animacion/README.md) y añadirlo a `cola.json`.
2. `python3 _publicar/preparar.py` → copia el mp4 a `v/` (enlace directo en GitHub Pages) y borra los de más de 14 días.
3. `git push` y comprobar que la URL del vídeo responde 200 con `video/mp4`.
4. Conector Metricool → `createScheduledPost` a las 20:00 Europe/Madrid en TikTok, Instagram (Reel) y YouTube (Short) con `texto` y el vídeo por `url_video`.
5. Al día siguiente: `getAnalyticsDataByMetrics` para medir (vistas, comentarios) y cruzar con las ventas por `src` en Hotmart.
Plan Free de Metricool: 20 publicaciones/mes, y cada red cuenta una (1 vídeo en 3 redes = 3). Diario en 3 redes = plan Starter.
Cada texto lleva, antes de los hashtags, el enlace a la página del nicho y el aviso de afiliación (en YouTube es la descripción del Short). createScheduledPost exige tiktokData.title.
