"""Recortes verticales (9:16, 1080×1920, 30 fps) de la guía 4K de IGN sobre los cajeros (gCmnaPvU070) para el Short
independiente «si».

El original está a 25 fps, pero no es un juego a 25: es una grabación a 30 fps a la que, al exportarla, le quitaron una
de cada seis imágenes. Se nota en la diferencia entre imágenes consecutivas: cada cinco hay un salto más grande (ahí falta
una imagen), y el movimiento da un tironcito cada 0,2 s. Llevarlo a 30 fps repitiendo imágenes dejaría duplicados; pasarlo
tal cual a 30 lo aceleraría un 20 %.

Qué se hace en cada tramo (sin cortes del original dentro):
1. se mide la diferencia entre imágenes consecutivas (a 320×180, en gris) y se localizan los saltos dobles con
   programación dinámica: un salto cada 5 imágenes (se admite 4 o 6 si el patrón se desplaza), en las posiciones con
   mayor diferencia relativa;
2. a cada imagen original se le da su tiempo real a 30 fps (su número + los huecos que tiene detrás), de modo que las
   originales quedan exactamente en su sitio y solo faltan las quitadas;
3. minterpolate (compensación de movimiento) rellena únicamente esos huecos: una imagen nueva cada seis, a medio camino
   entre sus vecinas. Las otras cinco son las del juego, sin tocar (se comprueba).
El resultado tiene la misma duración que el original (sin acelerar ni ralentizar) y 30 imágenes distintas por segundo.

Uso: python3 si_mez.py a b cx   (segundos del original y centro horizontal del recorte, 0-1)
Otra fuente: SI_VID=<id> (y SI_SRC=<ruta> si no está en /dev/shm/si*/src). Si el original ya va a 30 fps reales (o a 60),
no hay huecos que rellenar: solo se recorta y, a 60, se toma una de cada dos imágenes. A 29,97 cada imagen se coloca en su
1/30 s (setpts), igual que en mezzanine.py: ni duplicados ni imágenes perdidas.
"""
import os, sys, subprocess, json
import numpy as np
import mezzanine as MZ

VID = os.environ.get("SI_VID", "gCmnaPvU070")
SRC = os.environ.get("SI_SRC") or next((p for p in (f"/dev/shm/si/src/{VID}.webm", f"/dev/shm/si2/src/{VID}.webm") if os.path.exists(p)),
                                       f"/dev/shm/si/src/{VID}.webm")
FPS_IN = MZ.SRC[VID][0]
# Encuadres con paneo (cx >= 2 es un código, no una posición): el recorte va de c0 a c1 entre t0 y t1 (segundos desde el inicio
# del tramo), con aceleración y frenado suaves.
PANS_ALL = {"gCmnaPvU070": {2.0: dict(c0=0.45, c1=0.158, t0=1.5, t1=2.25)},    # cajeros: en el taller, del cabrestante a su descripción
            "3--JEQYRQDI": {2.0: dict(c0=0.56, c1=0.80, t0=1.2, t1=2.0),      # bolera: de la caja fuerte abierta a los bolos y al «Stealth Bonus»
                            3.0: dict(c0=0.66, c1=0.50, t0=0.8, t1=1.4)}}     # bolera: del matón que se acerca a la pelea
PANS = PANS_ALL.get(VID, {})

def _gray(a, b, w=320, h=180):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{a:.3f}", "-i", SRC, "-t", f"{b - a:.3f}", "-an",
                          "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)

def gaps(a, b):
    """Índices i (en el tramo) tras los que falta una imagen (entre la i y la i+1)."""
    f = _gray(a, b); d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2)); n = len(d)
    r = np.zeros(n)
    for i in range(n):
        nb = np.r_[d[max(0, i - 3):i], d[i + 1:i + 4]]; r[i] = d[i] / (np.median(nb) + 0.3)
    sc = np.log(np.maximum(r, 0.05))
    PEN = {4: 1.0, 5: 0.0, 6: 1.0}
    best = np.full(n, -1e9); prev = np.full(n, -1, int)
    for i in range(n):
        if i < 6: best[i] = sc[i]
        for s, p in PEN.items():
            j = i - s
            if j >= 0 and best[j] + sc[i] - p > best[i]: best[i] = best[j] + sc[i] - p; prev[i] = j
    i = int(np.argmax(best[max(0, n - 6):]) + max(0, n - 6)); out = []
    while i >= 0: out.append(i); i = prev[i]
    return sorted(out), len(f), r

def dups(a, b):
    """30 fps: imágenes que repiten la anterior mientras la imagen se mueve antes y después. Devuelve los huecos (índice,
    en la secuencia sin repetidas, tras el que falta una imagen), el nº de imágenes y los índices originales quitados."""
    f = _gray(a, b); d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    drop = [i + 1 for i in range(1, len(d) - 1) if d[i] < 0.25 and d[i - 1] > 1.0 and d[i + 1] > 1.0]
    return [j - 1 - m for m, j in enumerate(drop)], len(f), drop

def build(a, b, cx):
    out = MZ.vname(VID, a, b, cx)
    if os.path.exists(out): return out
    drop = []
    if abs(FPS_IN - 25.0) < 0.01: g, nfr, r = gaps(a, b)
    elif abs(FPS_IN - 30.0) < 0.01 and os.environ.get("SI_DUPFILL") == "1":
        # 30 fps con imágenes repetidas sueltas (p. ej. el mapa del juego, que se dibuja más lento que la partida): la
        # repetida se quita y minterpolate pone en su sitio una imagen a medio camino entre sus vecinas; el resto, sin tocar
        g, nfr, drop = dups(a, b)
    else: g, nfr = [], 0          # 30 o 60 fps reales: no falta ninguna imagen
    terms = "+".join(f"gte(N\\,{k + 1})" for k in g) or "0"
    if cx in PANS:
        P = PANS[cx]; st = f"clip((t-{P['t0']})/{P['t1'] - P['t0']}\\,0\\,1)"
        cxe = f"({P['c0']}+({P['c1'] - P['c0']})*({st})*({st})*(3-2*({st})))"
    else: cxe = f"{cx:.4f}"
    crop = f"crop=ih*9/16:ih:max(0\\,min(iw-ih*9/16\\,iw*{cxe}-ih*9/32)):0"
    if abs(FPS_IN - 25.0) < 0.01:
        vf = ",".join([crop, "scale=1080:1920:flags=lanczos,format=yuv420p", f"setpts=(N+{terms})/(30*TB)",
                       "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"])
    elif FPS_IN > 50:
        vf = ",".join([crop, "scale=1080:1920:flags=lanczos,format=yuv420p", "fps=30"])
    elif drop:
        sel = "select='not(" + "+".join(f"eq(n\\,{k})" for k in drop) + ")'"
        vf = ",".join([sel, crop, "scale=1080:1920:flags=lanczos,format=yuv420p", f"setpts=(N+{terms})/(30*TB)",
                       "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"])
    elif abs(FPS_IN - 30.0) > 0.01:   # 29,97: cada imagen a su 1/30 s (el tramo dura un 0,1 % menos, como dice MZ.rate), sin duplicados
        vf = ",".join([crop, "scale=1080:1920:flags=lanczos,format=yuv420p", "setpts=N/(30*TB)"])
    else:
        vf = ",".join([crop, "scale=1080:1920:flags=lanczos,format=yuv420p"])
    tmp = out + ".part.mp4"
    cmd = ["nice", "-n", "5", "ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", SRC, "-t", f"{b - a:.3f}", "-an",
           "-vf", vf, "-fps_mode", "cfr", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
           "-g", "30", "-bf", "2", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", tmp]
    subprocess.run(cmd, check=True)
    os.replace(tmp, out)
    json.dump(dict(a=a, b=b, cx=cx, frames_in=int(nfr), gaps=[int(x) for x in g], dropped=[int(x) for x in drop]), open(out + ".json", "w"))
    print(f"{os.path.basename(out)} · {nfr} imágenes originales, {len(g)} huecos rellenados", flush=True)
    return out

if __name__ == "__main__":
    build(float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]))
