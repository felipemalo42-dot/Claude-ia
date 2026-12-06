"""Sonido del propio juego bajo la narración (motores, disparos, ambiente, voces de la partida).

Solo de las fuentes sin comentarista (V["game_audio"] = {id de la fuente: ganancia en dB}). Para cada plano de esas
fuentes se lee el audio original del mismo tramo que se ve en pantalla y se coloca en su sitio, con fundidos de 40 ms en
los cortes. Después se baja mientras habla la narradora (–14 dB) y se deja respirar en los silencios: entre frases, antes
de una revelación (beat «pre») o al final de un beat («hold»). Un beat puede subirlo o quitarlo con «amb» (multiplicador).

Fuentes con narrador encima (guías de IGN): V["game_audio_stems"] = {id: (wav separado sin voz, dB extra)}. El wav es
la pista «no_vocals» de Demucs en el tiempo del original; se usa en todos los planos de esa fuente salvo en los marcados
con ga="orig" (ventanas sin narrador: ahí suena el original, con los diálogos del juego). Por plano: ga="off" quita el
sonido, ga_db suma dB y, si el plano se congela (freeze), el sonido se apaga en ese instante.

La pista se guarda aparte (pistas/juego.wav) y se suma a la mezcla final en mezcla_final_juego.wav, que es la que lleva el
MP4. La comprobación de la voz (WER) sigue leyendo solo la narración, así que las voces en inglés de la partida no la tocan.
"""
import os, subprocess, json, hashlib, sys
import numpy as np, soundfile as sf

SR = 48000
SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
CACHE = os.environ.get("GA_DIR", f"{SCR}/xaud")
PROXY = ["-http_proxy", os.environ.get("HTTPS_PROXY", ""), "-ca_file", "/root/.ccr/ca-bundle.crt", "-tls_verify", "1"]
FADE = 0.04
DUCK_DB = -14.0
ATT, REL = 0.18, 0.45      # la bajada empieza 180 ms antes de la voz; la subida dura 450 ms tras la voz

def _url(vid):
    meta = f"{CACHE}/m_{vid}.json"
    if not os.path.exists(meta):
        subprocess.run(["curl", "-s", "--max-time", "60", "-o", meta, f"https://archive.org/metadata/youtube-{vid}"], check=False)
    try:
        d = json.load(open(meta)); name = next(f["name"] for f in d.get("files", []) if f["name"].endswith((".webm", ".mp4")))
    except Exception: name = f"{vid}.webm"
    return f"https://archive.org/download/youtube-{vid}/{name}"

def segment(vid, T, dur, stem=None):
    """Audio original (estéreo, 48 kHz) del segundo T al T+dur, con caché. stem: wav local (p. ej. el juego sin la voz del
    narrador, separado con Demucs) en el mismo tiempo que el original."""
    os.makedirs(CACHE, exist_ok=True)
    key = f"{vid}_{'stem_' if stem else ''}{T:09.3f}_{dur:07.3f}"
    path = f"{CACHE}/{key}.wav"
    if not os.path.exists(path):
        loc = f"{SCR}/xmez/_src/{vid}.webm"
        inp = [stem] if stem else ([loc] if os.path.exists(loc) else [*PROXY, _url(vid)])
        for k in range(4):
            tmp = path + ".part.wav"
            r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inp[:-1], "-ss", f"{max(0, T):.3f}", "-i", inp[-1], "-t", f"{dur:.3f}",
                                "-vn", "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", tmp])
            if r.returncode == 0 and os.path.exists(tmp) and sf.info(tmp).duration > dur - 0.3: os.replace(tmp, path); break
        else: return None
    x, _ = sf.read(path, dtype="float32")
    return x if x.ndim == 2 else np.stack([x, x], 1)

def _shots(V, tl):
    """Planos de la tabla de montaje: (t0, t1, id de fuente, segundo T del original, velocidad)."""
    import importlib
    R = sys.modules[V["overlay"].__module__]
    if not hasattr(R, "table"): R = R.R   # módulo del vídeo que delega el montaje en dc_render (p. ej. c50)
    import mezzanine as MZ
    class C: pass
    c = C(); c.V = V; c.tl = tl; c.W, c.H = (V.get("size") or (1920, 1080)); c.total = tl["total"]
    T = R.table(c)
    out = []
    for s in T["shots"]:
        src = s["src"]
        if not src.startswith(("x:", "v:", "c:")): continue
        parts = src[2:].split("@"); vid, t = parts[0], float(parts[1])
        out.append((s["t0"], s["t1"], vid, t, MZ.rate(vid) if vid in MZ.SRC else 1.0, s.get("beat"), s))
    return out

def limit(x, ceil=0.891, la=0.005):
    """Limitador de picos: ganancia mínima necesaria en una ventana de ±la s, suavizada con una media de la s (nunca supera el techo)."""
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    a = np.abs(x).max(axis=1); g = np.minimum(1.0, ceil / np.maximum(a, 1e-9)).astype(np.float32)
    if g.min() >= 1.0: return x
    w = max(1, int(la * SR)); g = minimum_filter1d(g, size=2 * w + 1); g = uniform_filter1d(g, size=w)
    return (x * g[:, None]).astype(np.float32)

def build(V, tl, outdir, rdir):
    gains = V.get("game_audio") or {}
    if not gains: return None
    total = tl["total"]; n = int((total + 1) * SR)
    stem = np.zeros((n, 2), np.float32)
    stems = V.get("game_audio_stems") or {}
    for t0, t1, vid, T, rt, bi, sh in _shots(V, tl):
        if vid not in gains or t1 - t0 < 0.05 or sh.get("ga") == "off": continue
        dur = t1 - t0
        if sh.get("freeze") is not None: dur = min(dur, float(sh["freeze"]) + 0.12)   # imagen congelada: el sonido se corta ahí
        st = stems.get(vid) if sh.get("ga") != "orig" else None
        x = segment(vid, T, dur * rt + 0.05, stem=st[0] if st else None)
        if x is None: print(f"  sonido del juego: no se pudo leer {vid}@{T}", flush=True); continue
        m = min(len(x), int(dur * SR)); x = x[:m].copy()
        f = min(int(FADE * SR), m // 4)
        if f > 0: x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
        if sh.get("freeze") is not None:
            fo = min(int(0.12 * SR), m // 3)
            if fo > 0: x[-fo:] *= np.linspace(1, 0, fo)[:, None]
        g = 10 ** ((gains[vid] + (st[1] if st else 0.0) + sh.get("ga_db", 0.0)) / 20)
        b = V["beats"][bi] if bi is not None and bi < len(V["beats"]) else {}
        g *= b.get("amb", 1.0)
        a = int(t0 * SR); stem[a:a + m] += x * g
    # nivel de diálogo: en los beats sin narración (escenas que suenan solas) el juego se lleva a V["game_level"] LUFS,
    # beat a beat (se conserva la dinámica dentro de cada escena); así una llamada grabada bajita no queda 12 dB por debajo
    # de la narradora. Ganancia limitada a [−8, +15] dB.
    lvl = V.get("game_level")
    if lvl is not None:
        import pyloudnorm as pyln
        meter = pyln.Meter(SR)
        for b0, bd in zip(V["beats"], tl["beats"]):
            if b0.get("vo") or bd.get("sents"): continue
            a0, a1 = int(bd["start"] * SR), min(n, int(bd["end"] * SR))
            if a1 - a0 < int(0.5 * SR) or np.abs(stem[a0:a1]).max() < 1e-4: continue
            lo = meter.integrated_loudness(stem[a0:a1].astype(np.float64))
            if not np.isfinite(lo): continue
            gdb = float(np.clip(lvl - lo, -8.0, 15.0)); g = 10 ** (gdb / 20)
            f = min(int(0.05 * SR), (a1 - a0) // 4)   # rampas cortas en los bordes del beat
            ramp = np.ones(a1 - a0, np.float32) * g
            if f > 0:
                ramp[:f] = np.linspace(1.0, g, f); ramp[-f:] = np.linspace(g, 1.0, f)
            stem[a0:a1] *= ramp[:, None]
            print(f"  nivel de diálogo: {bd.get('id', '?')} {lo:6.1f} → {lvl} LUFS ({gdb:+.1f} dB)", flush=True)
    # bajar el juego mientras habla la narradora (tiempos reales de cada frase)
    env = np.ones(n, np.float32)
    duck = 10 ** (V.get("game_duck_db", DUCK_DB) / 20)
    # el suavizado es una media centrada de REL s: un escalón en x empieza a moverse en x − REL/2 y termina en x + REL/2.
    # Por eso los bordes se desplazan medio núcleo: la bajada está completa ATT s antes de la voz y la subida empieza
    # 50 ms después de la última palabra (antes empezaba ~0,18 s antes y el juego tapaba la última sílaba al apagarse).
    for bd in tl["beats"]:
        for s_ in bd["sents"]:
            a = max(0, int((s_["start"] - ATT - REL / 2) * SR)); b_ = min(n, int((s_["end"] + 0.05 + REL / 2) * SR)); env[a:b_] = duck
    k = int(REL * SR); kern = np.ones(k, np.float32) / k
    env = np.convolve(env, kern, mode="same").astype(np.float32)
    stem *= env[:, None]
    sd = os.path.join(outdir, V.get("stems", f"{rdir}/pistas"))
    os.makedirs(sd, exist_ok=True); sf.write(os.path.join(sd, "juego.wav"), stem[: int(total * SR)], SR, subtype="PCM_16")
    mix, sr = sf.read(os.path.join(outdir, rdir, "mezcla_final.wav"), dtype="float32")
    if mix.ndim == 1: mix = np.stack([mix, mix], 1)
    L = min(len(mix), len(stem)); out = mix.copy(); out[:L] += stem[:L]
    # misma sonoridad que antes (−14 LUFS) y techo de −1 dBFS
    import pyloudnorm as pyln
    meter = pyln.Meter(SR)
    for _ in range(3):   # −14 LUFS con techo de −1 dBFS: limitador con anticipación de 5 ms en vez de bajar todo el volumen
        lo = meter.integrated_loudness(out.astype(np.float64)); out *= 10 ** ((-14.0 - lo) / 20)
        out = limit(out, 0.891)
    lo = meter.integrated_loudness(out.astype(np.float64))
    path = os.path.join(outdir, rdir, "mezcla_final_juego.wav")
    sf.write(path, out, SR, subtype="PCM_16")
    on = np.mean(np.abs(stem).max(axis=1) > 1e-4) * 100
    print(f"  sonido del juego: {on:.0f} % del vídeo con sonido de la partida · mezcla {lo:.1f} LUFS", flush=True)
    return path
