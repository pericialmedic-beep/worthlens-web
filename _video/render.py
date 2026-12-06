"""Genera vídeos verticales 9:16 (1080x1920, 30 fps) de la serie «Prompt del día» de WorthLens.

Uso:  python3 _video/render.py _video/guiones.json SALIDA/ [id ...]
Cada guion produce SALIDA/<id>.mp4 y SALIDA/<id>.txt (texto para pegar en TikTok).
Sin servicios de pago: Pillow + numpy + ffmpeg.
"""
import json, math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
NAVY, NAVY2, TEAL, CORAL = (10, 22, 40), (17, 35, 61), (34, 199, 169), (255, 107, 74)
WHITE, MUTED, INK, PAPER = (255, 255, 255), (150, 170, 192), (15, 27, 43), (242, 246, 249)
F = '/usr/share/fonts/opentype/inter/'
def font(w, s): return ImageFont.truetype(F + {'b': 'InterDisplay-ExtraBold.otf', 's': 'Inter-SemiBold.otf', 'r': 'Inter-Regular.otf', 'm': 'Inter-Medium.otf'}[w], s)
# Zona segura de TikTok: evitar los 380 px de abajo y los 160 px de la derecha.
L, R, TOP, BOT = 80, W - 170, 210, H - 400

def wrap(d, text, f, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split(' '):
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=f) <= maxw: line = t
            else:
                if line: out.append(line)
                line = w
        out.append(line)
    return out

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def bg(t):
    im = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(im)
    # halo suave que se mueve despacio (da vida sin distraer)
    cx, cy = int(W * 0.8 + 60 * math.sin(t / 3)), int(260 + 40 * math.cos(t / 4))
    for r in range(620, 0, -40):
        a = (620 - r) / 620
        c = tuple(int(NAVY[i] + (NAVY2[i] + 10 - NAVY[i]) * a) for i in range(3))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    return im, d

def brand(d, n):
    d.rounded_rectangle([L, 120, L + 54, 174], 14, fill=TEAL)
    d.text((L + 27, 147), 'W', font=font('b', 34), fill=NAVY, anchor='mm')
    d.text((L + 72, 147), 'WorthLens', font=font('s', 32), fill=WHITE, anchor='lm')
    tag = f'Prompt del día · n.º {n}'
    tw = d.textlength(tag, font=font('s', 26))
    d.rounded_rectangle([R - tw - 36, 124, R, 170], 23, outline=TEAL, width=2)
    d.text((R - 18, 147), tag, font=font('s', 26), fill=TEAL, anchor='rm')

def progress(d, t, dur):
    d.rectangle([0, 0, W, 8], fill=NAVY2)
    d.rectangle([0, 0, int(W * t / dur), 8], fill=TEAL)

def card(d, x0, y0, x1, y1, fill=PAPER):
    d.rounded_rectangle([x0 + 6, y0 + 10, x1 + 6, y1 + 10], 34, fill=(5, 12, 24))
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=fill)

def draw_text_block(d, lines, f, x, y, fill, lh):
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh

def frame(s, t, T):
    im, d0 = bg(t)
    brand(d0, s['n'])
    progress(d0, t, T['end'])
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    content(d, s, t, T)
    bb = lay.getbbox()
    if bb:  # centra el bloque en la zona segura (el contenido de cada escena tiene altura estable)
        dy = (TOP + 40 + BOT) // 2 - (bb[1] + bb[3]) // 2
        im.paste(lay, (0, dy), lay)
    return im

def content(d, s, t, T):
    if t < T['hook']:  # 1. GANCHO
        k = ease(t / 0.45)
        f = font('b', 104)
        lines = wrap(d, s['gancho'], f, R - L)
        y = 560 - int(40 * (1 - k))
        for i, ln in enumerate(lines):
            col = TEAL if i == len(lines) - 1 else WHITE
            d.text((L, y + i * 120), ln, font=f, fill=col)
        sub = font('m', 40)
        d.text((L, y + len(lines) * 120 + 40), s['subgancho'], font=sub, fill=MUTED)
    elif t < T['prompt']:  # 2. PROMPT QUE SE ESCRIBE
        d.text((L, 270), 'Copia este prompt', font=font('b', 64), fill=WHITE)
        d.text((L, 350), 'en ChatGPT, Claude o Gemini', font=font('m', 36), fill=MUTED)
        x0, y0, x1 = L - 10, 450, R + 10
        f = font('m', 50)
        full = wrap(d, s['prompt'], f, x1 - x0 - 80)
        total = sum(len(l) for l in full)
        p = ease((t - T['hook']) / (T['prompt'] - T['hook'] - 1.2))
        n = int(total * p)
        shown, c = [], 0
        for ln in full:
            if c + len(ln) <= n: shown.append(ln); c += len(ln)
            else: shown.append(ln[:max(0, n - c)]); break
        h = 110 + len(full) * 68
        card(d, x0, y0, x1, y0 + h)
        d.text((x0 + 40, y0 + 34), 'Tú', font=font('s', 28), fill=(90, 104, 120))
        yy = draw_text_block(d, shown, f, x0 + 40, y0 + 78, INK, 68)
        if int(t * 2) % 2 == 0 and p < 1:
            lx = x0 + 40 + d.textlength(shown[-1], font=f) + 4
            d.rectangle([lx, yy - 68 + 8, lx + 4, yy - 10], fill=TEAL)
        # los corchetes se resaltan al terminar de escribir
        d.text((L, y0 + h + 50), 'Cambia lo que va entre [corchetes] por tu caso', font=font('s', 36), fill=TEAL if p >= 1 else (40, 70, 90))
    elif t < T['result']:  # 3. RESULTADO
        d.text((L, 270), s['titulo_resultado'], font=font('b', 64), fill=WHITE)
        x0, y0, x1 = L - 10, 400, R + 10
        f = font('r', 46)
        items = s['resultado']
        k = (t - T['prompt']) / (T['result'] - T['prompt'] - 1.0)
        nshow = max(1, min(len(items), int(k * len(items)) + 1))
        lines_all = [wrap(d, it, f, x1 - x0 - 120) for it in items]
        h = 120 + sum(len(l) * 62 + 30 for l in lines_all)
        card(d, x0, y0, x1, y0 + h, fill=(232, 248, 244))
        d.text((x0 + 40, y0 + 34), 'IA', font=font('s', 28), fill=(17, 155, 131))
        y = y0 + 84
        for i, ls in enumerate(lines_all[:nshow]):
            d.ellipse([x0 + 40, y + 18, x0 + 64, y + 42], fill=TEAL)
            y = draw_text_block(d, ls, f, x0 + 90, y, INK, 62) + 30
        d.text((L, y0 + h + 40), 'Ejemplo de respuesta. La tuya variará.', font=font('m', 30), fill=MUTED)
    elif t < T['tip']:  # 4. TRUCO
        d.text((L, 520), 'Truco', font=font('b', 72), fill=CORAL)
        f = font('s', 58)
        draw_text_block(d, wrap(d, s['truco'], f, R - L), f, L, 630, WHITE, 74)
    else:  # 5. CIERRE: pregunta para comentarios + regalo
        f = font('b', 76)
        y = draw_text_block(d, wrap(d, s['pregunta'], f, R - L), f, L, 470, WHITE, 92)
        d.text((L, y + 30), 'Te leo en comentarios', font=font('m', 40), fill=MUTED)
        x0, y0 = L - 10, y + 150
        d.rounded_rectangle([x0, y0, R + 10, y0 + 200], 30, fill=TEAL)
        d.text((x0 + 40, y0 + 40), '15 prompts gratis', font=font('b', 52), fill=NAVY)
        d.text((x0 + 40, y0 + 112), 'Enlace en el perfil  →', font=font('s', 38), fill=NAVY)

def clicks(path, T, s):
    sr = 44100
    a = np.zeros(int(sr * T['end']), dtype=np.float32)
    rng = np.random.default_rng(7)
    n = len(s['prompt'])
    t0, t1 = T['hook'], T['prompt'] - 1.2
    for i in range(n):
        if s['prompt'][i] == ' ': continue
        # posición aproximada de cada pulsación siguiendo la misma curva que la animación
        x = i / n
        tt = t0 + (t1 - t0) * (1 - (1 - x) ** (1 / 3)) if x < 1 else t1
        st = int(tt * sr)
        L_ = int(0.018 * sr)
        if st + L_ >= len(a): break
        env = np.exp(-np.linspace(0, 9, L_))
        a[st:st + L_] += (rng.standard_normal(L_) * env * 0.12).astype(np.float32)
    # pequeño "pop" en cada cambio de escena
    for tt in (T['hook'], T['prompt'], T['result'], T['tip']):
        st = int(tt * sr); L_ = int(0.08 * sr)
        tone = np.sin(2 * np.pi * 880 * np.arange(L_) / sr) * np.exp(-np.linspace(0, 6, L_)) * 0.15
        a[st:st + L_] += tone.astype(np.float32)
    a = np.clip(a, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((a * 32767).astype(np.int16).tobytes())

def timings(s):
    p = max(5.5, len(s['prompt']) / 22 + 1.6)  # lectura cómoda del prompt
    r = max(6.0, sum(len(x) for x in s['resultado']) / 26 + 1.5)
    tip = max(3.2, len(s['truco']) / 20)
    T = {'hook': 2.4}
    T['prompt'] = T['hook'] + p
    T['result'] = T['prompt'] + r
    T['tip'] = T['result'] + tip
    T['end'] = T['tip'] + 4.2
    return T

def render(s, out):
    T = timings(s)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); clicks(wav, T, s)
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
               '-shortest', '-movflags', '+faststart', os.path.join(out, s['id'] + '.mp4')]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(int(T['end'] * FPS)):
            p.stdin.write(frame(s, i / FPS, T).tobytes())
        p.stdin.close(); p.wait()
    with open(os.path.join(out, s['id'] + '.txt'), 'w') as f:
        f.write(s['texto_tiktok'].strip() + '\n\n' + ' '.join(s['hashtags']) + '\n')
    return T['end']

if __name__ == '__main__':
    data = json.load(open(sys.argv[1]))
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    only = set(sys.argv[3:])
    for s in data:
        if only and s['id'] not in only: continue
        print(s['id'], f"{render(s, out):.1f}s")
