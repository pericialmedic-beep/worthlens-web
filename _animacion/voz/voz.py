"""Genera la voz (edge-tts) frase a frase y guarda tiempos en JSON.
Uso: python3 voz/voz.py guion.json salida_dir [voz] [rate]"""
import asyncio, json, sys, subprocess, os
import edge_tts, ssl
import edge_tts.communicate as _c
_ca=os.path.expanduser('~/.ccr/ca-bundle.crt')
if os.path.exists(_ca): _c.SSL_CTX = ssl.create_default_context(cafile=_ca)  # proxy del entorno
guion, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "es-ES-XimenaNeural"
rate = sys.argv[4] if len(sys.argv) > 4 else "+8%"
os.makedirs(out, exist_ok=True)
g = json.load(open(guion))
GAP = float(g.get('gap', 0.28))  # pausa natural entre frases (s)
async def main():
    frases, t = [], float(g.get('arranque', 0.4))
    parts = []
    for i, f in enumerate(g["frases"]):
        p = f"{out}/f{i}.mp3"
        c = edge_tts.Communicate(f["texto"], voice, rate=rate, pitch=f.get("pitch", "+0Hz"), boundary="WordBoundary")
        words = []
        with open(p, "wb") as fh:
            async for ch in c.stream():
                if ch["type"] == "audio": fh.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    words.append({"w": ch["text"], "s": ch["offset"]/1e7, "d": ch["duration"]/1e7})
        dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
        frases.append({**f, "inicio": round(t,3), "dur": round(dur,3),
                       "palabras": [{"w": w["w"], "s": round(t+w["s"],3)} for w in words]})
        parts.append((p, t)); t += dur + GAP
    total = t + 0.6
    # mezcla en una pista
    inputs, filt = [], []
    for k,(p,st) in enumerate(parts):
        inputs += ["-i", p]; filt.append(f"[{k}]adelay={int(st*1000)}|{int(st*1000)}[a{k}]")
    filt.append("".join(f"[a{k}]" for k in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total}[v]")
    subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",";".join(filt),"-map","[v]","-ar","48000",f"{out}/voz.wav"],check=True)
    json.dump({"voz": voice, "total": round(total,3), "frases": frases}, open(f"{out}/tiempos.json","w"), ensure_ascii=False, indent=1)
    print(total)
asyncio.run(main())
