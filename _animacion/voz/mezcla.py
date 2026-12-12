"""Mezcla vídeo mudo + voz + música (con ducking) + efectos. Uso: python3 voz/mezcla.py public/<id> mudo.mp4 salida.mp4"""
import json, sys, subprocess, unicodedata
d, mudo, out = sys.argv[1:4]
T = json.load(open(f"{d}/tiempos.json"))
def norm(s): return unicodedata.normalize('NFC', s.lower())
def momento(f, k):
    for p in f["palabras"]:
        if norm(p["w"]).strip('.,:¿?¡!«»').startswith(norm(k)): return p["s"]
    return f["inicio"]
ev = []  # (tiempo, efecto, volumen)
for i, f in enumerate(T["frases"]):
    v = f.get("visual", {}); tp = v.get("tipo")
    if i: ev.append((f["inicio"] - 0.3, "whoosh", 0.5))
    if tp == "caos":
        ev += [(f["inicio"] + 0.25 + k * 0.28, "pop", 0.35) for k in range(len(v["items"]))]
        ev.append((momento(f, v.get("ayudante_en", "IA")) - 0.1, "ding", 0.6))
    elif tp == "checks": ev += [(momento(f, k), "pop", 0.5) for k, _ in v["items"]]
    elif tp == "tarjetas": ev += [(momento(f, k) - 0.1, "whoosh", 0.35) for k, *_ in v["items"]]
    elif tp == "dialogo": ev += [(momento(f, v["sello_en"]) - 0.1, "pop", 0.6), (momento(f, v["burbuja_en"]) - 0.1, "pop", 0.4), (momento(f, v["burbuja_en"]) + 1.1, "ding", 0.5)]
    elif tp == "choque": ev += [(0.0, "pop", 0.8), (0.55, "whoosh", 0.4)]
    elif tp == "prompt": ev += [(f["inicio"] + 0.15 + k * 0.15, "pop", 0.12) for k in range(int(f["dur"] * 0.85 / 0.15))]
    elif tp == "cta": ev += [(f["inicio"] + 0.2, "pop", 0.5), (momento(f, v["palabra_en"]) - 0.1, "ding", 0.7)]
ins = ["-i", mudo, "-i", f"{d}/voz.wav", "-stream_loop", "-1", "-i", f"{d}/sfx/musica.wav"]
fl = ["[1]volume=1.0,asplit=2[voz][sc]", "[2]volume=0.22[mus]", "[mus][sc]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=400[duck]"]
labels = ["[voz]", "[duck]"]
for k, (t, fx, vol) in enumerate(ev):
    ins += ["-i", f"{d}/sfx/{fx}.wav"]; ms = max(0, int(t * 1000))
    fl.append(f"[{k+3}]volume={vol},adelay={ms}|{ms}[e{k}]"); labels.append(f"[e{k}]")
fl.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,atrim=0:{T['total']},alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]",
                "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], check=True)
print(out, len(ev), "efectos")
