"""Pipeline de producción: guion → voz → tiempos → música/SFX → animación → MP4 + SRT.

Uso:  python build.py v01 [--stage all|audio|video|thumb] [--master] [--preview SEG]
"""
import argparse, importlib, json, math, os, re, shutil, subprocess, sys, time
import numpy as np, soundfile as sf, skia
sys.path.insert(0, os.path.dirname(__file__))
import audio, gfx
from tts import Supertonic, Aligner, split_markup, spoken, pause_after, trim, level, take_seed, SR as TSR

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FPS = 30

# ---------------------------------------------------------------- texto → frases (respetando {sub|habla})
def split_sentences(text):
    prot = re.sub(r"\{[^}]*\}", lambda m: m.group(0).replace(".", "\x00").replace("?", "\x01").replace("!", "\x02").replace(":", "\x03"), text.strip())
    parts = re.split(r"(?<=[\.\?\!…:])\s+(?=[¿¡A-ZÁÉÍÓÚÑ0-9\"«({])", prot)
    return [p.replace("\x00", ".").replace("\x01", "?").replace("\x02", "!").replace("\x03", ":").strip() for p in parts if p.strip()]

# ---------------------------------------------------------------- etapa de audio
QA_THR = 0.90     # coincidencia mínima entre el guion y la voz reconocida para aceptar una toma
MAX_TRIES = 5     # tomas alternativas (otra semilla) si la verificación falla

def word_at(sent, char_i):
    """Tiempo (absoluto) de la palabra que contiene el carácter `char_i` del texto de la frase."""
    ws = sent.get("words")
    if not ws: return sent["start"] + (sent["end"] - sent["start"]) * char_i / max(1, len(sent["text"]))
    k = min(len(ws) - 1, sent["text"][:char_i].count(" "))
    return ws[k][1]

def group_takes(items, max_chars=250, max_sents=3):
    """Agrupa frases consecutivas en tomas (párrafos cortos) para que el ritmo entre frases sea natural."""
    groups = []; cur = []; n = 0
    for it in items:
        L = len(it["spk"])
        if cur and (n + L > max_chars or len(cur) >= max_sents): groups.append(cur); cur = []; n = 0
        cur.append(it); n += L + 1
    if cur:
        # una frase muy corta sola suena peor: se une a la toma anterior si cabe
        if groups and sum(len(it["spk"]) for it in cur) < 45 and sum(len(it["spk"]) for it in groups[-1] + cur) <= max_chars + 90:
            groups[-1] += cur
        else: groups.append(cur)
    return groups

VOICE_ENGINE = os.environ.get("VOICE_ENGINE", "chatterbox")
_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
CB = dict(python=os.environ.get("CHATTERBOX_PY", f"{_SCR}/cbenv/bin/python"), dir=os.environ.get("CHATTERBOX_DIR", f"{_SCR}/cbmodel"),
          cache=os.environ.get("VOICE_CACHE", f"{_SCR}/voice_cache"), shards=int(os.environ.get("CB_SHARDS", "2")))
# Referencias de voz (≈12 s de audio limpio cada una). Ver engine/voces/README.md
CB_VOICES = {"host": dict(ref=os.path.join(os.path.dirname(__file__), "voces", "narradora_ref.wav"), exaggeration=0.6, cfg=0.4),
             "copiloto": dict(ref=os.path.join(os.path.dirname(__file__), "voces", "copiloto_ref.wav"), exaggeration=0.5, cfg=0.45)}

def cb_batch(jobs):
    """Genera en paralelo (varios procesos) las tomas que no están en caché."""
    import hashlib
    todo = [j for j in jobs if not os.path.exists(j["out"])]
    if not todo: return
    os.makedirs(CB["cache"], exist_ok=True); n = max(1, min(CB["shards"], len(todo))); procs = []
    thr = max(1, (os.cpu_count() or 4) // n)
    for k in range(n):
        part = todo[k::n]; jf = os.path.join(CB["cache"], f"lote_{os.getpid()}_{k}.json")
        json.dump(part, open(jf, "w", encoding="utf-8"), ensure_ascii=False)
        env = dict(os.environ, CHATTERBOX_DIR=CB["dir"])
        procs.append(subprocess.Popen([CB["python"], os.path.join(os.path.dirname(__file__), "tts_chatterbox.py"), jf, "--threads", str(thr)], env=env,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True))
    # leer la salida de todos los procesos a la vez: si no, el que no se lee se bloquea al llenarse su tubería
    import threading
    def drain(p, k):
        for line in p.stdout:
            if line.startswith("[") or "Error" in line or "Traceback" in line: print(f"    [proceso {k}]", line.rstrip(), flush=True)
    ths = [threading.Thread(target=drain, args=(p, k), daemon=True) for k, p in enumerate(procs)]
    for th in ths: th.start()
    for p in procs: p.wait()
    for th in ths: th.join(timeout=5)
    if any(p.returncode for p in procs):
        # un proceso puede morir (p. ej. por falta de memoria): se repite una vez lo que falte, con un solo proceso
        falta = [j for j in todo if not os.path.exists(j["out"])]
        if falta and n > 1:
            print(f"    un proceso de síntesis falló: se repiten {len(falta)} tomas con un solo proceso", flush=True)
            jf = os.path.join(CB["cache"], f"lote_{os.getpid()}_r.json"); json.dump(falta, open(jf, "w", encoding="utf-8"), ensure_ascii=False)
            r = subprocess.run([CB["python"], os.path.join(os.path.dirname(__file__), "tts_chatterbox.py"), jf, "--threads", str(os.cpu_count() or 4)],
                               env=dict(os.environ, CHATTERBOX_DIR=CB["dir"]), capture_output=True, text=True)
            if r.returncode == 0: return
        raise RuntimeError("Falló la síntesis con Chatterbox")

def cb_job(text, voice, seed, exag=None, cfg=None):
    import hashlib
    v = dict(CB_VOICES.get(voice, CB_VOICES["host"]))
    if exag is not None: v["exaggeration"] = exag
    if cfg is not None: v["cfg"] = cfg
    key = hashlib.sha1(f"{text}|{voice}|{seed}|{v['exaggeration']}|{v['cfg']}|{os.path.getsize(v['ref'])}".encode()).hexdigest()[:20]
    return dict(text=text, seed=int(seed), ref=v["ref"], exaggeration=v["exaggeration"], cfg=v["cfg"], temperature=0.8,
                out=os.path.join(CB["cache"], f"{key}.wav"))

def stretch(x, tempo):
    """Más ritmo sin cambiar el timbre: estiramiento temporal con Rubber Band (formantes preservados)."""
    if not tempo or abs(tempo - 1.0) < 1e-3: return x
    p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", str(TSR), "-ac", "1", "-i", "-",
                        "-af", f"rubberband=tempo={tempo}:formant=preserved:pitchq=quality", "-f", "f32le", "-ar", str(TSR), "-ac", "1", "-"],
                       input=np.ascontiguousarray(x, dtype=np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()

def load_take(path, tempo=None):
    from scipy import signal as _sg
    x, sr = sf.read(path, dtype="float32")
    if x.ndim > 1: x = x.mean(axis=1)
    if sr != TSR:
        from math import gcd
        g = gcd(TSR, sr); x = _sg.resample_poly(x, TSR // g, sr // g).astype(np.float32)
    return level(trim(stretch(x, tempo)))

def fix_last_end(x, times, sr=None):
    """El alineador a veces da a la última palabra de la toma una duración imposible (30 ms a «Aguantó.» como toma suelta):
    entonces el recorte de cola (tail_trim/tail_clean) se comería la palabra y el subtítulo duraría un instante.
    Si la última palabra dura menos de 0,15 s, su final es el primer silencio de 120 ms (38 dB bajo la voz) tras su
    comienzo, como mucho 1,2 s después."""
    if not times or times[-1][1] - times[-1][0] >= 0.15: return times
    sr = sr or TSR; hop = int(0.01 * sr); n = len(x) // hop
    if n < 10: return times
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    thr = np.percentile(rms, 95) * 10 ** (-38 / 20); s0, e0 = times[-1][0], times[-1][1]; run = 0; end = n * 0.01
    for i in range(int((s0 + 0.15) / 0.01), n):
        run = run + 1 if rms[i] < thr else 0
        if run >= 12: end = (i - run + 1) * 0.01; break
    end = min(end, s0 + 1.2)
    if end <= e0: return times
    return list(times[:-1]) + [type(times[-1])((s0, round(end, 3)))]

def tail_trim(x, t_end, sr=None):
    """Quita el balbuceo que la síntesis añade a veces tras la última palabra, sin tocar la palabra:
    busca, desde el fin reconocido de la última palabra, el primer silencio de 120 ms (energía 38 dB por debajo del
    nivel de la voz) y corta 60 ms después, con un fundido de 40 ms. Si en 0,8 s no hay silencio, no corta nada."""
    sr = sr or TSR; hop = int(0.01 * sr); n = len(x) // hop
    if n < 10: return x
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    thr = np.percentile(rms, 95) * 10 ** (-38 / 20); i0 = int(t_end / 0.01); run = 0
    for i in range(max(0, i0), min(n, i0 + 80)):
        run = run + 1 if rms[i] < thr else 0
        if run >= 12:
            cut = (i - run + 1) * hop + int(0.06 * sr)
            if cut >= len(x) - int(0.02 * sr): return x
            y = x[:cut].copy(); fo = int(0.04 * sr); y[-fo:] *= np.linspace(1, 0, fo); return y
    return x

def tail_clean(x, t_end, sr=None):
    """Sin cambiar la duración de la toma: silencia lo que suene después de la última palabra (balbuceo de la síntesis)
    cortando en el valle de energía que sigue a la palabra, y termina siempre con una caída suave (coseno de 50 ms)."""
    sr = sr or TSR; n = len(x); y = x.copy(); hop = int(0.01 * sr); i_end = int(t_end * sr)
    if n - i_end > int(0.25 * sr):
        a = i_end + int(0.03 * sr); b = min(n, i_end + int(0.35 * sr)); seg = y[a:b]; m = len(seg) // hop
        if m > 2:
            rms = np.sqrt(np.mean(seg[: m * hop].reshape(m, hop) ** 2, axis=1))
            cut = a + int(np.argmin(rms)) * hop + hop // 2; e = min(n, cut + int(0.06 * sr))
            y[cut:e] *= np.linspace(1, 0, e - cut); y[e:] = 0
    fo = int(0.05 * sr)
    if n > fo:
        ref = np.percentile(np.abs(y), 99) + 1e-9
        if np.sqrt(np.mean(y[-fo:] ** 2)) / ref > 10 ** (-30 / 20): y[-fo:] *= 0.5 * (1 + np.cos(np.linspace(0, np.pi, fo)))
    return y

NAMES = dict(narr_wav="narracion.wav", narr_mp3="narracion.mp3", srt="subtitulos.srt", script="guion.txt", thumb="miniatura.png")
def out_name(V, key): return V.get("names", {}).get(key, NAMES[key])
def rdir(V): return V.get("res_dir", "recursos")   # carpeta de trabajo dentro de la entrega (por defecto «recursos»)

def build_audio(V, outdir, narr=None, aligner=None):
    aligner = aligner or Aligner()
    # 1) planificar tomas
    plan = []
    for bi, b in enumerate(V["beats"]):
        vo = b.get("vo", ""); voice = b.get("voice", V.get("voice", "host"))
        speed = b.get("speed", V.get("speed", 1.0))
        items = []
        for sx in (split_sentences(vo) if vo else []):
            sub, spk = split_markup(sx); items.append(dict(sub=sub, plain=spk, spk=spoken(spk)))
        human = f"{outdir}/voz_humana/beat_{bi:02d}.wav"
        if items and os.path.exists(human):
            plan.append([dict(bi=bi, take=items, voice="humana", speed=None, human=human)])
        else:
            plan.append([dict(bi=bi, take=tk, voice=voice, speed=speed, exag=b.get("exag"), cfg=b.get("cfg"), tono=b.get("tono")) for tk in group_takes(items)])
    takes = [tk for bt in plan for tk in bt]
    for tk in takes:
        tk["text"] = " ".join(it["spk"] for it in tk["take"]); tk["flat"] = [w for it in tk["take"] for w in it["sub"].split()]
        tk["exp"] = " ".join(it["plain"] for it in tk["take"]); tk["best"] = None; tk["tries"] = 0
    # 2) sintetizar + verificar (rondas con otra semilla para las tomas que no pasan el control)
    thr = V.get("qa_thr", QA_THR); metric = V.get("qa_metric", "tokens"); W2 = {}
    import voice_qa as _vq; _vq.set_markup([b.get("vo", "") for b in V["beats"]])   # {escrito|hablado} = misma palabra en el control
    def evaluate(tk, x):
        """→ (tiempos por palabra, coincidencia, texto reconocido, detalle). Métrica «fonetica»: ver voice_qa.py."""
        times, score, hyp = aligner.align(x, TSR, tk["flat"], tk["exp"])
        if metric == "wer":
            # WER por palabras (voice_qa.wer): Parakeet y, si hay alguna diferencia, también Whisper; cuenta la de menos errores
            # una palabra es error solo si fallan los dos reconocedores (voice_qa.wer_combined)
            import voice_qa
            r = voice_qa.wer(tk["exp"], hyp); src = "parakeet"; alt = None
            if r["err"] > 0:
                if "w" not in W2: W2["w"] = voice_qa.Whisper()
                alt = W2["w"].transcribe(x, TSR); r = voice_qa.wer_combined(tk["exp"], hyp, alt); src = "parakeet+whisper"
            # y además frase a frase, igual que la verificación final sobre el audio montado
            if r["err"] == 0 and len(tk["take"]) > 1 and V.get("qa_sentences", True):
                bad = []; i0 = 0; dur = len(x) / TSR
                for it in tk["take"]:
                    ws = it["sub"].split(); wt = times[i0:i0 + len(ws)]; i0 += len(ws)
                    if not wt: continue
                    a_ = max(0.0, wt[0][0] - 0.15); b_ = min(dur, wt[-1][1] + 0.25)
                    if i0 < len(times): b_ = min(b_, times[i0][0] - 0.12)
                    seg = x[int(a_ * TSR): int(b_ * TSR)]
                    hs, _ = aligner.transcribe(seg, TSR); rs = voice_qa.wer(it["plain"], hs)
                    if rs["err"]:
                        if "w" not in W2: W2["w"] = voice_qa.Whisper()
                        rs = voice_qa.wer_combined(it["plain"], hs, W2["w"].transcribe(seg, TSR))
                    bad += rs["diff"]
                if bad: r = dict(r, err=len(bad), diff=bad); src += " (frase a frase)"
            return times, 1 - r["err"] / max(1, r["n"]), hyp if alt is None else f"{hyp} ‖ {alt}", dict(d=r["err"], n=r["n"], src=src, diff=r["diff"], parakeet=hyp, whisper=alt)
        if metric != "fonetica": return times, score, hyp, dict(d=None, n=None, src="parakeet")
        import voice_qa
        sc, d, e, h = voice_qa.score(tk["exp"], hyp); src = "parakeet"; n = len(e)
        if sc < thr:  # segunda opinión: un error del reconocedor no debe contar como error de la voz
            if "w" not in W2: W2["w"] = voice_qa.Whisper()
            hw = W2["w"].transcribe(x, TSR); sc2, d2, _, _ = voice_qa.score(tk["exp"], hw)
            if sc2 > sc: sc, d, hyp, src = sc2, d2, hw, "whisper"
        return times, sc, hyp, dict(d=d, n=n, src=src)
    for tk in takes:
        if tk["voice"] == "humana":
            from scipy import signal as _sg
            ha, hsr = sf.read(tk["human"], dtype="float32")
            if ha.ndim > 1: ha = ha.mean(axis=1)
            if hsr != TSR: ha = _sg.resample_poly(ha, TSR, hsr).astype(np.float32)
            x = level(trim(ha)); times, score, hyp, det = evaluate(tk, x); tk["best"] = (score, x, times, hyp, det); tk["tries"] = 1
    synth = [tk for tk in takes if tk["voice"] != "humana"]
    if VOICE_ENGINE == "supertonic":
        narr = narr or Supertonic()
    EP = V.get("expr_pick")
    if EP and VOICE_ENGINE == "chatterbox" and synth:
        # voz de siempre, varias tomas por frase (semillas × ajustes suaves) y se queda la más animada que pase el control
        import hashlib, voice_expr
        allj = []
        for tk in synth:
            # interpretación según el momento (beat «tono»): la misma voz, con más o menos energía; sin «tono», la más animada
            confs = (EP.get("tonos") or {}).get(tk.get("tono"), EP["confs"])
            tk["cands"] = [cb_job(tk["text"], tk["voice"], take_seed(tk["text"], tk["voice"]) + 1000 * (ci + 1) + s, ex, cf)
                           for ci, (ex, cf) in enumerate(confs) for s in range(EP["seeds"])]
            allj += tk["cands"]
        print(f"  voz: {len(allj)} tomas candidatas ({len(synth)} frases × {len(allj) // len(synth)}) para elegir la más animada")
        cb_batch(allj)
        for tk in synth:
            ev = []
            for j in tk["cands"]:
                x = load_take(j["out"])
                st_ = os.stat(j["out"])
                key = hashlib.sha1(json.dumps([j["out"], st_.st_size, int(st_.st_mtime), tk["exp"], tk["flat"], metric, thr,
                                               V.get("qa_sentences", True), "qa-v3", "expr-v1"]).encode()).hexdigest()[:16]
                qc = f"{j['out']}.qa_{key}.json"
                if os.path.exists(qc): times, score, hyp, det, f = json.load(open(qc, encoding="utf-8"))
                else:
                    times, score, hyp, det = evaluate(tk, x); f = voice_expr.feats(x, TSR, times, tk["exp"])
                    json.dump([times, score, hyp, det, f], open(qc, "w", encoding="utf-8"), ensure_ascii=False)
                ev.append((score, x, times, hyp, det, f, j))
            def end_ok(x, times):
                """El final de la toma, ya recortado como en el montaje, no debe cortar voz ni llevar un ruidito tras un silencio."""
                if not times: return True
                y = tail_clean(tail_trim(x, times[-1][1]), times[-1][1]) if V.get("trim_tail") == "energia" else x
                ref = np.percentile(np.abs(y), 99) + 1e-9
                if 20 * np.log10(np.sqrt(np.mean(y[-int(0.03 * TSR):] ** 2)) / ref + 1e-9) > -26: return False
                hop = int(0.01 * TSR); n = len(y) // hop; rms = np.sqrt(np.mean(y[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
                loud = rms > np.percentile(rms, 95) * 10 ** (-38 / 20); tail = loud[-70:]
                if tail.any():
                    last = len(tail) - 1 - int(np.argmax(tail[::-1]))           # último tramo con sonido
                    first = last
                    while first > 0 and tail[first - 1]: first -= 1
                    gap = 0; i = first - 1
                    while i >= 0 and not tail[i]: gap += 1; i -= 1
                    if gap >= 12 and (last - first + 1) < 35 and i >= 0: return False   # silencio ≥ 120 ms y luego un sonido corto al final
                return True
            ok = [e for e in ev if e[0] >= thr and voice_expr.clean(e[5]) and end_ok(e[1], e[2])]
            tk["tries"] = len(ev)
            if ok:
                sc = voice_expr.scores([e[5] for e in ok])
                # «calma» o «intriga»: la toma más contenida de las buenas; el resto de momentos: la más animada
                i = int(np.argmin(sc)) if tk.get("tono") in ("calma", "intriga") else int(np.argmax(sc)); e = ok[i]
                tk["best"] = e[:5]; tk["job"] = e[6]; tk["expr"] = dict(ok=len(ok), de=len(ev), exag=e[6]["exaggeration"], cfg=e[6]["cfg"], seed=e[6]["seed"])
            else:
                e = max(ev, key=lambda e: e[0]); tk["best"] = e[:5]; tk["job"] = e[6]
        print("  voz: tomas elegidas", sum(1 for tk in synth if tk.get("expr")), "de", len(synth), "(las demás siguen con rondas normales)")
    for k in range(V.get("max_tries", MAX_TRIES)):
        pend = [tk for tk in synth if tk["best"] is None or tk["best"][0] < thr]
        if not pend: break
        if k: print(f"  ronda {k + 1}: repitiendo {len(pend)} tomas con otra semilla")
        if VOICE_ENGINE == "chatterbox":
            for tk in pend: tk["job"] = cb_job(tk["text"], tk["voice"], take_seed(tk["text"], tk["voice"]) + k + 100 * V["beats"][tk["bi"]].get("seed_off", 0), tk.get("exag"), tk.get("cfg"))
            cb_batch([tk["job"] for tk in pend])
        for tk in pend:
            x = load_take(tk["job"]["out"], V.get("tempo")) if VOICE_ENGINE == "chatterbox" else level(trim(narr.synth(tk["text"], tk["voice"], tk["speed"], take_seed(tk["text"], tk["voice"]) + k)))
            qc = None
            if VOICE_ENGINE == "chatterbox":
                import hashlib
                st_ = os.stat(tk["job"]["out"])
                key = hashlib.sha1(json.dumps([tk["job"]["out"], st_.st_size, int(st_.st_mtime), tk["exp"], tk["flat"], metric, thr,
                                               V.get("qa_sentences", True), "qa-v3"] + ([V["tempo"]] if V.get("tempo") else [])).encode()).hexdigest()[:16]
                qc = f"{tk['job']['out']}.qa_{key}.json"
            if qc and os.path.exists(qc):
                times, score, hyp, det = json.load(open(qc, encoding="utf-8"))
            else:
                times, score, hyp, det = evaluate(tk, x)
                if qc: json.dump([times, score, hyp, det], open(qc, "w", encoding="utf-8"), ensure_ascii=False)
            tk["tries"] = k + 1
            if tk["best"] is None or score > tk["best"][0]: tk["best"] = (score, x, times, hyp, det)
    # 3) montar la línea de tiempo
    t = V.get("lead_in", 0.25); beats = []; chunks = []; qa = []
    for bi, b in enumerate(V["beats"]):
        bstart = t + b.get("pre", 0.0); cur = bstart; sents = []; pmul = b.get("pause_mul", V.get("pause_mul", 1.0))
        for tk in plan[bi]:
            score, x, times, hyp, det = tk["best"]
            times = fix_last_end(x, times)
            tt_ = V.get("trim_tail"); tthr = tt_ if isinstance(tt_, float) else 0.6
            if tt_ == "energia" and times: x = tail_clean(tail_trim(x, times[-1][1]), times[-1][1])
            if V.get("drone_clean"):
                # zumbido grave que la síntesis añade a veces tras una frase (ver voice_fix.py): se silencia sin cambiar la duración
                import voice_fix; x = voice_fix.drone_clean(x, TSR)
                if V.get("tail_cut") is not None:
                    # el silencio que deja drone_clean al final de la toma se recorta (queda tail_cut s tras la última muestra con voz)
                    nz = np.where(np.abs(x) > 1e-4)[0]
                    if len(nz):
                        x = x[:min(len(x), nz[-1] + int(V["tail_cut"] * TSR))].copy(); lim = len(x) / TSR
                        times = [[a, min(b, lim)] for a, b in times]
            elif tt_ and times and len(x) / TSR - times[-1][1] > tthr:
                # la síntesis a veces añade balbuceo tras la última palabra: se corta poco después, con un fundido corto
                cut = int((times[-1][1] + min(0.25, tthr)) * TSR); x = x[:cut].copy(); fo = int(0.04 * TSR); x[-fo:] *= np.linspace(1, 0, fo)
            qa.append(dict(t=round(cur, 2), score=round(score, 4), tries=tk["tries"], guion=tk["exp"], reconocido=hyp, voz=tk["voice"], **det))
            chunks.append((cur, x)); i0 = 0
            for it in tk["take"]:
                ws = it["sub"].split(); wt = times[i0:i0 + len(ws)]; i0 += len(ws)
                sents.append(dict(text=it["sub"], start=round(cur + wt[0][0], 3), end=round(cur + wt[-1][1], 3), voice=tk["voice"],
                                  words=[[w, round(cur + ws_, 3), round(cur + we_, 3)] for w, (ws_, we_) in zip(ws, wt)]))
            cur += len(x) / TSR + pause_after(tk["take"][-1]["sub"]) * pmul
        if not sents: cur = bstart + b.get("dur", 2.0)
        bend = max(cur + b.get("hold", 0.0), bstart + b.get("min", 0.0))
        beats.append(dict(i=bi, start=round(bstart, 3), end=round(bend, 3), sents=sents, id=b.get("id", f"b{bi}")))
        t = bend
    total = t + V.get("tail", 0.4)
    # control de calidad de la voz: guion frente a lo que entiende el reconocedor
    import csv as _csv
    with open(f"{outdir}/{rdir(V)}/control_de_voz.csv", "w", encoding="utf-8", newline="") as f:
        wr = _csv.writer(f, delimiter=";")
        wr.writerow(["inicio_s", "coincidencia", "tomas", "voz", "diferencias", "palabras" if metric == "wer" else "sonidos", "reconocedor", "guion", "reconocido", "detalle"])
        for q in qa: wr.writerow([q["t"], q["score"], q["tries"], q["voz"], q.get("d"), q.get("n"), q.get("src"), q["guion"], q["reconocido"],
                                  " | ".join(f"{a}: «{b}» → «{c}»" for a, b, c in q.get("diff") or [])])
    low = [q for q in qa if q["score"] < thr]
    print(f"  voz: {len(qa)} tomas · coincidencia media {np.mean([q['score'] for q in qa]):.4f} · mínima {min(q['score'] for q in qa):.4f} · repetidas {sum(q['tries'] > 1 for q in qa)} · bajo umbral {len(low)}")
    if metric == "wer":
        D = sum(q["d"] for q in qa); N = sum(q["n"] for q in qa)
        print(f"  WER por tomas guion↔voz: {D / N:.4%} ({D} errores en {N} palabras) · coincidencia {1 - D / N:.4%}")
    if metric == "fonetica":
        D = sum(q["d"] for q in qa); N = sum(q["n"] for q in qa)
        print(f"  coincidencia fonética global guion↔voz: {1 - D / N:.4%} ({D} diferencias en {N} sonidos)")
    for q in low: print(f"   [revisar {q['score']:.2f}] {q['guion']}\n        → {q['reconocido']}")
    # pista de narración (44,1 kHz mono, sin procesar)
    nar = np.zeros(int(total * TSR) + TSR, np.float32)
    for st, a in chunks:
        s = int(st * TSR); nar[s:s + len(a)] += a
    nar = nar[: int(total * TSR)]
    sf.write(f"{outdir}/{out_name(V, 'narr_wav')}", nar, TSR, subtype="PCM_16")
    # voz procesada 48 kHz
    vox = audio.voice_chain(nar, TSR); n = int(total * audio.SR); vox = np.pad(vox, ((0, max(0, n - len(vox))), (0, 0)))[:n]
    # música
    energy = []
    for b, bd in zip(V["beats"], beats):
        if "energy" in b: energy.append((bd["start"], b["energy"]))
    energy = energy or [(0, 2)]
    if V.get("music_fn"): mus = V["music_fn"](total, beats)
    else: mus = audio.compose(V["music"], total, energy=energy, seed=V.get("music_seed", 1), key_shift=V.get("key_shift", 0))
    mus = mus[:n] if len(mus) >= n else np.pad(mus, ((0, n - len(mus)), (0, 0)))
    duck = audio.duck_envelope(vox, depth=V.get("duck", 0.30), release=V.get("duck_release", 0.45))
    # silencios dramáticos de música
    gate = np.ones(n)
    for b, bd in zip(V["beats"], beats):
        if b.get("music_stop"):
            s = int(bd["start"] * audio.SR); e = int(min(bd["end"], bd["start"] + b["music_stop"]) * audio.SR)
            gate[s:e] = 0.08
    gate = np.convolve(gate, np.ones(4800) / 4800, "same")
    mus = mus * (duck * gate)[:, None] * V.get("music_gain", 0.55)
    # efectos
    fx = np.zeros((n, 2))
    for b, bd in zip(V["beats"], beats):
        for cue in b.get("sfx", []):
            off, name = cue[0], cue[1]; g = cue[2] if len(cue) > 2 else 0.6
            ref = bd["start"]
            if isinstance(off, str) and off.startswith("s"):  # 's2' = inicio de la frase 2 del beat
                idx = int(off[1:]); ref = bd["sents"][min(idx, len(bd["sents"]) - 1)]["start"] if bd["sents"] else bd["start"]; off = 0
            elif isinstance(off, str) and off == "end": ref = bd["end"]; off = -0.25
            elif isinstance(off, str) and off.startswith("w:"):
                frag = off[2:]; ref = None
                for st in bd["sents"]:
                    i = st["text"].find(frag)
                    if i >= 0: ref = word_at(st, i); break
                if ref is None: print(f"   [aviso] sfx: marca '{frag}' no encontrada"); continue
                off = 0
            y = audio.to_stereo(audio.sfx(name)) * g
            audio.place(fx, y, max(0, ref + off))
    if V.get("sfx_fn"):   # efectos sincronizados con la imagen (instantes del original → línea de tiempo del vídeo)
        for t_, name, g in V["sfx_fn"](total, beats):
            audio.place(fx, audio.to_stereo(audio.sfx(name)) * g, max(0.0, t_))
    mix = vox * V.get("voice_gain", 1.0) + mus + fx * V.get("sfx_gain", 0.8)
    mix = mix * np.minimum(1, np.minimum(np.arange(n) / (0.02 * audio.SR), 1))[:, None]
    pre = mix.copy()
    mix, lufs = audio.master(mix, -14.0)
    if V.get("stems"):
        # pistas separadas para el proyecto editable, con la misma ganancia de masterización (sin el limitador final)
        sd = f"{outdir}/{V['stems']}"; os.makedirs(sd, exist_ok=True)
        g = float(np.sqrt(np.mean(mix ** 2)) / (np.sqrt(np.mean(pre ** 2)) + 1e-12))
        for nm, x_ in (("voz", vox * V.get("voice_gain", 1.0)), ("musica", mus), ("efectos", fx * V.get("sfx_gain", 0.8))):
            sf.write(f"{sd}/{nm}.wav", np.clip(x_ * g, -1, 1).astype(np.float32), audio.SR, subtype="PCM_24")
        json.dump(dict(ganancia_master=g, lufs_entrada=float(lufs), nota="mezcla = (voz + musica + efectos) con limitador final a -14 LUFS"),
                  open(f"{sd}/stems.json", "w"), ensure_ascii=False, indent=1)
    gr = audio.master.last_gr; print(f"  mezcla: limitador máx. {gr['max_db']:.1f} dB · {gr['pct_over_1db']:.2f} % del tiempo por encima de 1 dB")
    sf.write(f"{outdir}/{rdir(V)}/mezcla_final.wav", mix.astype(np.float32), audio.SR, subtype="PCM_16")
    sf.write(f"{outdir}/{rdir(V)}/musica_original.wav", (mus / (np.abs(mus).max() + 1e-9) * 0.8).astype(np.float32), audio.SR, subtype="PCM_16")
    # mp3 de la narración procesada
    sf.write(f"{outdir}/{rdir(V)}/_vox.wav", (vox / (np.abs(vox).max() + 1e-9) * 0.9).astype(np.float32), audio.SR, subtype="PCM_16")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{outdir}/{rdir(V)}/_vox.wav", "-c:a", "libmp3lame", "-b:a", "160k", f"{outdir}/{out_name(V, 'narr_mp3')}"], check=True)
    os.remove(f"{outdir}/{rdir(V)}/_vox.wav")
    tl = dict(total=round(total, 3), beats=beats, lufs_in=round(lufs, 2),
              takes=[[round(st, 3), round(st + len(a) / TSR, 3)] for st, a in chunks])   # inicio y fin de cada toma de voz
    json.dump(tl, open(f"{outdir}/{rdir(V)}/timeline.json", "w"), ensure_ascii=False, indent=1)
    write_srt(tl, f"{outdir}/{out_name(V, 'srt')}", V)
    write_script(V, tl, f"{outdir}/{out_name(V, 'script')}")
    return tl

# ---------------------------------------------------------------- SRT y guion
def fmt_ts(t, comma=True):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d}{',' if comma else '.'}{int(round((s - int(s)) * 1000)) % 1000:03d}"

def srt_chunks(text, maxc=42, maxl=2):
    words = text.split(); lines = []; cur = ""
    for w in words:
        if len(cur) + len(w) + 1 > maxc and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return [lines[i:i + maxl] for i in range(0, len(lines), maxl)]

def srt_chunks_phrases(text, maxc=42, maxl=2):
    """Como srt_chunks, pero corta por frases: los bloques terminan en una pausa del texto (, : ; … . ? !), sin palabras
    sueltas al final, y con bloques de longitud parecida. Cada bloque: hasta maxl líneas de hasta maxc caracteres."""
    words = text.split(); P = ",:;….?!»"
    FUNC = {"a", "al", "de", "del", "el", "la", "los", "las", "lo", "le", "un", "una", "y", "e", "o", "en", "con", "por", "para", "que", "su", "sus", "se", "no"}
    L = lambda ws: len(" ".join(ws))
    def lines(ws):   # mejor reparto en ≤ maxl líneas (aquí 1 o 2): la más larga lo más corta posible; mejor tras una pausa
        if L(ws) <= maxc: return [" ".join(ws)]
        best = None
        for k in range(1, len(ws)):
            a, b = L(ws[:k]), L(ws[k:])
            if a > maxc or b > maxc: continue
            sc = max(a, b) - (10 if ws[k - 1][-1] in P else 0) + (10 if ws[k - 1].lower() in FUNC else 0)
            if best is None or sc < best[0]: best = (sc, k)
        return None if best is None or maxl < 2 else [" ".join(ws[:best[1]]), " ".join(ws[best[1]:])]
    phr, cur = [], []
    for w in words:
        cur.append(w)
        if w[-1] in P: phr.append(cur); cur = []
    if cur: phr.append(cur)
    units = []   # una frase que no cabe en un bloque se parte en trozos iguales por palabras
    for p_ in phr:
        if lines(p_) is not None: units.append(p_); continue
        n = 2
        while True:
            per = -(-len(p_) // n); parts = [p_[i:i + per] for i in range(0, len(p_), per)]
            if all(lines(x) is not None for x in parts): units += parts; break
            n += 1
    # reparto óptimo de las frases en bloques: pocos bloques, sin bloques de una o dos palabras, longitudes parecidas
    n = len(units); INF = float("inf"); best = [(0.0, -1)] + [(INF, -1)] * n
    for j in range(1, n + 1):
        for i in range(j):
            ws = sum(units[i:j], [])
            if lines(ws) is None: continue
            c = L(ws); cost = best[i][0] + 100 + (60 if c < 14 else 0) + (c / 10) ** 2
            if cost < best[j][0]: best[j] = (cost, i)
    out, j = [], n
    while j > 0:
        i = best[j][1]; out.append(lines(sum(units[i:j], []))); j = i
    return out[::-1]

def write_srt(tl, path, V):
    caps = []
    for b in tl["beats"]:
        for s in b["sents"]:
            groups = (srt_chunks_phrases if V.get("srt_phrases") else srt_chunks)(s["text"]); ws = s.get("words"); i0 = 0
            total_chars = sum(len(" ".join(g)) for g in groups); t0 = s["start"]
            for g in groups:
                nw = sum(len(line.split()) for line in g)
                if ws and i0 + nw <= len(ws):
                    st, en = ws[i0][1], ws[i0 + nw - 1][2]; i0 += nw
                else:
                    dur = (s["end"] - s["start"]) * len(" ".join(g)) / max(1, total_chars); st, en = t0, t0 + dur; t0 += dur
                caps.append([st, en, "\n".join(g)])
    # legibilidad: cada subtítulo dura al menos ~1 s y se mantiene hasta el siguiente si la pausa es corta
    for i, c in enumerate(caps):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else c[1] + 1.0
        c[1] = min(max(c[1] + 0.25, c[0] + 1.0), nxt - 0.04) if nxt - c[0] > 0.3 else c[1]
        if nxt - c[1] < 0.5: c[1] = nxt - 0.04
    out = [f"{i + 1}\n{fmt_ts(c[0])} --> {fmt_ts(c[1])}\n{c[2]}\n" for i, c in enumerate(caps)]
    open(path, "w", encoding="utf-8").write("\n".join(out))

def write_script(V, tl, path):
    L = [f"GUION — {V['title']}", f"Formato: {V['format']} · Duración: {fmt_ts(tl['total'], False)[:-4]} · Voz: narradora (Chatterbox Multilingual), español", "=" * 78, ""]
    names = {"host": "NARRADORA", "copiloto": "COPILOTO", "humana": "VOZ HUMANA"}
    for b, bd in zip(V["beats"], tl["beats"]):
        if b.get("section"): L += ["", f"## {b['section']}", ""]
        if b.get("note"): L.append(f"   [VISUAL] {b['note']}")
        for s in bd["sents"]:
            L.append(f"[{fmt_ts(s['start'], False)[3:-1]}] {names.get(s['voice'], s['voice'])}: {s['text']}")
        if not bd["sents"]: L.append(f"[{fmt_ts(bd['start'], False)[3:-1]}] (sin narración · {round(bd['end'] - bd['start'], 1)} s)")
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")

# ---------------------------------------------------------------- etapa de vídeo
class Ctx:
    def __init__(self, V, tl, W, H):
        self.V, self.tl, self.W, self.H = V, tl, W, H
        self.total = tl["total"]

def group_scenes(V, tl):
    groups = []
    for b, bd in zip(V["beats"], tl["beats"]):
        if b.get("scene") is None and groups:
            groups[-1]["end"] = bd["end"]; groups[-1]["beats"].append(bd)
        else:
            groups.append(dict(fn=b.get("scene"), start=bd["start"], end=bd["end"], beats=[bd], trans=b.get("trans", V.get("trans", ("fade", 0.4)))))
    groups[-1]["end"] = tl["total"]
    return groups

class SceneInfo:
    """Información de tiempos que recibe cada escena (tiempos relativos al inicio de la escena)."""
    def __init__(self, g):
        self.start = g["start"]; self.d = g["end"] - g["start"]
        self.sents = [dict(s, start=s["start"] - g["start"], end=s["end"] - g["start"]) for b in g["beats"] for s in b["sents"]]
        self.beats = [(b["start"] - g["start"], b["end"] - g["start"]) for b in g["beats"]]
    def s(self, i):  # inicio de la frase i (relativo)
        return self.sents[min(i, len(self.sents) - 1)]["start"] if self.sents else 0
    def b(self, i): return self.beats[min(i, len(self.beats) - 1)][0]
    def w(self, frag, n=0, default=None):
        """Momento estimado (relativo) en que el narrador dice `frag` (n-ésima aparición)."""
        k = 0
        for s in self.sents:
            i = s["text"].find(frag)
            while i >= 0:
                if k == n:
                    if s.get("words"): return word_at(s, i) - self.start
                    return s["start"] + (s["end"] - s["start"]) * i / max(1, len(s["text"]))
                k += 1; i = s["text"].find(frag, i + 1)
        if default is None: print(f"   [aviso] marca '{frag}' no encontrada en la escena")
        return 999.0 if default is None else default

def blend_transition(c, imgA, imgB, kind, p, W, H):
    e = gfx.ease_io(p); full = skia.Rect.MakeWH(W, H); so = skia.SamplingOptions(skia.FilterMode.kLinear)
    if kind == "fade" or kind == "cut":
        c.drawImage(imgA, 0, 0); pp = skia.Paint(); pp.setAlphaf(e if kind == "fade" else (1 if p > 0.5 else 0)); c.drawImage(imgB, 0, 0, so, pp)
    elif kind in ("whip", "whip_left"):
        sgn = 1 if kind == "whip" else -1
        c.save(); c.translate(-sgn * W * e, 0); c.drawImage(imgA, 0, 0); c.restore()
        c.save(); c.translate(sgn * W * (1 - e), 0); c.drawImage(imgB, 0, 0); c.restore()
        if 0.15 < p < 0.85:  # desenfoque de movimiento simulado
            pp = skia.Paint(); pp.setImageFilter(skia.ImageFilters.Blur(28 * math.sin(p * math.pi), 0)); pp.setAlphaf(0.6)
            c.saveLayer(full, pp); c.restore()
    elif kind == "wipe":
        c.drawImage(imgA, 0, 0); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, W * e, H)); c.drawImage(imgB, 0, 0); c.restore()
        gfx.rect(c, W * e - 6, 0, 12, H, "#ffffff", 0.9 * math.sin(p * math.pi))
    elif kind == "vwipe":
        c.drawImage(imgA, 0, 0); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, H * (1 - e), W, H * e)); c.drawImage(imgB, 0, 0); c.restore()
    elif kind == "iris":
        c.drawImage(imgA, 0, 0); c.save(); pth = skia.Path(); pth.addCircle(W / 2, H / 2, math.hypot(W, H) / 2 * e); c.clipPath(pth, doAntiAlias=True); c.drawImage(imgB, 0, 0); c.restore()
    elif kind == "zoom":
        c.save(); s = 1 + 0.25 * e; c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-W / 2, -H / 2)
        pa = skia.Paint(); pa.setAlphaf(1 - e); c.drawImage(imgA, 0, 0, so, pa); c.restore()
        c.save(); s = 0.85 + 0.15 * e; c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-W / 2, -H / 2)
        pb = skia.Paint(); pb.setAlphaf(e); c.drawImage(imgB, 0, 0, so, pb); c.restore()
    elif kind == "glitch":
        src = imgA if p < 0.5 else imgB; c.drawImage(src, 0, 0)
        rng = np.random.default_rng(int(p * 997))
        for _ in range(9):
            y = rng.integers(0, H); h = rng.integers(8, 90); dx = rng.integers(-120, 120) * math.sin(p * math.pi)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(0, y, W, h)); c.drawImage(imgB if rng.random() < p else imgA, dx, 0); c.restore()
        gfx.rect(c, 0, 0, W, H, "#ff2bd6", 0.10 * math.sin(p * math.pi))
    elif kind == "flash":
        c.drawImage(imgA if p < 0.5 else imgB, 0, 0); gfx.rect(c, 0, 0, W, H, "#ffffff", math.sin(p * math.pi) ** 2 * 0.9)
    elif kind == "paint":  # rodillo de pintura: borde ondulado que avanza
        c.drawImage(imgA, 0, 0); xe = W * 1.2 * e - W * 0.1
        pth = skia.Path(); pth.moveTo(-10, -10)
        for k in range(41):
            yy = H * k / 40; xx = xe + 26 * math.sin(k * 1.3 + p * 7) + 12 * math.sin(k * 3.1 + 1)
            pth.lineTo(xx, yy) if k else pth.lineTo(xx, -10)
        pth.lineTo(-10, H + 10); pth.close()
        c.save(); c.clipPath(pth, doAntiAlias=True); c.drawImage(imgB, 0, 0); c.restore()
        edge = skia.Path()
        for k in range(41):
            yy = H * k / 40; xx = xe + 26 * math.sin(k * 1.3 + p * 7) + 12 * math.sin(k * 3.1 + 1)
            edge.lineTo(xx, yy) if k else edge.moveTo(xx, yy)
        c.drawPath(edge, gfx.paint("#ffffff", 0.35 * math.sin(p * math.pi), stroke=8))
    elif kind == "slide_up":
        c.save(); c.translate(0, -H * e); c.drawImage(imgA, 0, 0); c.restore(); c.save(); c.translate(0, H * (1 - e)); c.drawImage(imgB, 0, 0); c.restore()
    else:
        c.drawImage(imgB, 0, 0)

def render_video(V, tl, outdir, master=False, preview=None, frames_dir=None, segment=None):
    """segment=(k, n): renderiza solo la parte k de n (sin audio) para montarla después en paralelo."""
    W, H = V.get("size", (1920, 1080)); ctx = Ctx(V, tl, W, H)
    groups = group_scenes(V, tl); infos = [SceneInfo(g) for g in groups]
    total = tl["total"]; nfr = int(math.ceil(total * FPS))
    f0, f1 = 0, nfr
    if preview: a, b = preview; f0, f1 = int(a * FPS), min(nfr, int(b * FPS))
    if segment: k, n = segment; f0, f1 = nfr * k // n, nfr * (k + 1) // n
    mp4 = f"{outdir}/{V['file']}.mp4" if not preview else f"{outdir}/{rdir(V)}/preview_{int(f0 / FPS)}.mp4"
    if segment: mp4 = f"{_segdir(outdir, V)}/_seg_{segment[0]:02d}.h264"   # H.264 en bruto: se une con cat sin perder fotogramas
    dur = (f1 - f0) / FPS
    if master: vargs = ["-crf", "17", "-maxrate", "12M", "-bufsize", "24M"]
    elif segment: vargs = ["-crf", "17" if V.get("final_codec") else "15"]   # intermedio de alta calidad; la compresión final va aparte
    else:
        cap = int(min(8000, 92 * 8 * 1000 / max(1, total) - 192)); vargs = ["-crf", "19", "-maxrate", f"{cap}k", "-bufsize", f"{cap * 2}k"]
    aud_in = [] if segment else ["-ss", f"{f0 / FPS:.3f}", "-t", f"{dur:.3f}", "-i", f"{outdir}/{rdir(V)}/mezcla_final.wav"]
    aud_out = [] if segment else ["-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *aud_in,
           "-map", "0:v", *aud_out, "-c:v", "libx264", "-preset", "medium", "-tune", V.get("x264_tune", "animation"), "-pix_fmt", "yuv420p",
           "-profile:v", "high", "-g", "60", *vargs, *(["-f", "h264"] if segment else ["-movflags", "+faststart"]),
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", mp4]
    if segment: cmd[cmd.index("-preset") + 1] = "veryfast"
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = gfx.new_surface(W, H); sA = gfx.new_surface(W, H); sB = gfx.new_surface(W, H)
    buf = np.zeros((H, W, 4), np.uint8)
    overlay = V.get("overlay"); grade = V.get("grade")
    t_start = time.time(); gi = 0
    for fi in range(f0, f1):
        gt = fi / FPS
        while gi < len(groups) - 1 and gt >= groups[gi + 1]["start"]: gi += 1
        g = groups[gi]; info = infos[gi]; c = surf.getCanvas()
        # ¿estamos dentro de una transición hacia la escena gi o hacia la siguiente?
        kind, td = g["trans"]; nxt = groups[gi + 1] if gi + 1 < len(groups) else None
        in_tr = None
        if gi > 0 and kind != "cut" and gt < g["start"] + td / 2: in_tr = (gi - 1, gi, (gt - (g["start"] - td / 2)) / td)
        elif nxt and nxt["trans"][0] != "cut" and gt >= nxt["start"] - nxt["trans"][1] / 2: in_tr = (gi, gi + 1, (gt - (nxt["start"] - nxt["trans"][1] / 2)) / nxt["trans"][1])
        if in_tr:
            ia, ib, p = in_tr; ga, gb = groups[ia], groups[ib]
            ca = sA.getCanvas(); ca.clear(skia.ColorBLACK); ga["fn"](ca, min(gt - ga["start"], ga["end"] - ga["start"] + 0.5), infos[ia], ctx)
            cb = sB.getCanvas(); cb.clear(skia.ColorBLACK); gb["fn"](cb, max(0.0, gt - gb["start"]), infos[ib], ctx)
            c.clear(skia.ColorBLACK); blend_transition(c, sA.makeImageSnapshot(), sB.makeImageSnapshot(), (gb["trans"][0]), gfx.clamp(p), W, H)
        else:
            c.clear(skia.ColorBLACK); g["fn"](c, gt - g["start"], info, ctx)
        if overlay: overlay(c, gt, ctx)
        if grade: grade(c, gt, ctx)
        surf.readPixels(skia.ImageInfo.Make(W, H, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType), buf, W * 4, 0, 0)
        proc.stdin.write(buf.tobytes())
        if frames_dir and fi % int(FPS * 5) == 0:
            surf.makeImageSnapshot().save(f"{frames_dir}/f_{fi // FPS:05d}.png", skia.kPNG)
        if fi % 300 == 0:
            el = time.time() - t_start; rate = (fi - f0 + 1) / max(el, 1e-6)
            print(f"  {V['id']} frame {fi}/{f1} ({rate:.1f} fps, ETA {(f1 - fi) / max(rate, 1e-6) / 60:.1f} min)", flush=True)
    proc.stdin.close(); proc.wait()
    return mp4

def _segdir(outdir, V):
    """Carpeta de los intermedios H.264 (varios GB). SEG_DIR (p. ej. /dev/shm/x) los saca del disco cuando falta espacio."""
    d = os.environ.get("SEG_DIR") or f"{outdir}/{rdir(V)}"; os.makedirs(d, exist_ok=True); return d

def render_parallel(V, tl, outdir, vid, jobs, master=False):
    """Renderiza en `jobs` procesos (cada uno una parte del vídeo) y une las partes con el audio final."""
    allv = f"{_segdir(outdir, V)}/_video.h264"
    if os.environ.get("MUX_ONLY") and os.path.exists(allv):
        # los fotogramas ya están renderizados y unidos (falló un paso posterior): solo sonido de la partida + contenedor final
        print(f"  {vid}: se reutiliza {allv}", flush=True)
    else:
        procs = []
        for k in range(jobs):
            cmd = [sys.executable, os.path.abspath(__file__), vid, "--stage", "video", "--segment", str(k), str(jobs)] + (["--master"] if master else [])
            procs.append(subprocess.Popen(cmd))
        codes = [p.wait() for p in procs]
        if any(codes): raise RuntimeError(f"falló algún segmento: {codes}")
        # unir los segmentos H.264 en bruto (cat) conserva todos los fotogramas; el contenedor se genera al final
        with open(allv, "wb") as fo:
            for k in range(jobs):
                with open(f"{_segdir(outdir, V)}/_seg_{k:02d}.h264", "rb") as fi: shutil.copyfileobj(fi, fo, 1 << 24)
                os.remove(f"{_segdir(outdir, V)}/_seg_{k:02d}.h264")
    mp4 = f"{outdir}/{V['file']}.mp4"; wav = f"{outdir}/{rdir(V)}/mezcla_final.wav"
    if V.get("game_audio"):   # sonido de la partida (fuentes sin comentarista) bajo la narración: ver gameaudio.py
        import gameaudio; wav = gameaudio.build(V, tl, outdir, rdir(V)) or wav
    if V.get("final_codec") == "av1":
        # tamaño objetivo (GitHub admite archivos de hasta 100 MB): AV1 de 10 bits conserva mucho más detalle que H.264 a la misma tasa
        abr = 128; kbps = int(V.get("target_mb", 94) * 8 * 1024 / tl["total"] - abr)
        venc = ["-c:v", "libsvtav1", "-preset", str(V.get("av1_preset", 6)), "-b:v", f"{kbps}k", "-g", "240", "-pix_fmt", "yuv420p10le",
                "-svtav1-params", "tune=0:enable-overlays=1:scd=1"]
    elif V.get("final_codec") == "h264_hq":
        # entrega en H.264 de alta calidad (sin límite de 100 MB): CRF 18, preset lento, tasa máxima 14 Mbit/s
        abr = 192
        venc = ["-c:v", "libx264", "-preset", "slow", "-crf", str(V.get("crf", 18)), "-maxrate", "14M", "-bufsize", "28M",
                "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-g", "60", "-bf", "3", "-video_track_timescale", "15360"]
    else:
        # Antes se copiaba el H.264 en bruto al MP4 («-c:v copy»): el contenedor quedaba sin el orden de presentación de los
        # fotogramas B (marcas de tiempo de decodificación = de presentación) y los móviles y navegadores mostraban las
        # imágenes desordenadas (avanzan y retroceden). Ahora se vuelve a codificar desde un intermedio de alta calidad.
        abr = 192; cap = int(min(8000, 92 * 8 * 1000 / max(1, tl["total"]) - abr))
        venc = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", f"{cap}k", "-bufsize", f"{cap * 2}k",
                "-profile:v", "high", "-pix_fmt", "yuv420p", "-g", "60", "-video_track_timescale", "15360"]
    # marcas de tiempo nuevas y correlativas, en el orden en que el decodificador entrega las imágenes (orden de presentación)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", allv, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-vf", f"setpts=N/({FPS}*TB)", "-fps_mode", "passthrough", *venc,
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "aac", "-b:a", f"{abr}k", "-ar", "48000", "-shortest", "-movflags", "+faststart", mp4], check=True)
    if V.get("keep_master"): os.replace(allv, f"{outdir}/{rdir(V)}/master_h264_crf17.h264")
    else: os.remove(allv)
    return mp4

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("vid"); ap.add_argument("--stage", default="all")
    ap.add_argument("--master", action="store_true"); ap.add_argument("--preview", type=float, nargs=2)
    ap.add_argument("--jobs", type=int, default=1); ap.add_argument("--segment", type=int, nargs=2)
    a = ap.parse_args()
    mod = importlib.import_module(f"videos.{a.vid}"); V = mod.VIDEO
    outdir = os.environ.get("BUILD_OUT") or os.path.join(ROOT, V["folder"]); os.makedirs(f"{outdir}/{rdir(V)}", exist_ok=True)   # BUILD_OUT: pruebas sin tocar la entrega
    t0 = time.time()
    if a.stage in ("all", "audio"):
        tl = build_audio(V, outdir); print(f"{V['id']}: audio listo, {tl['total']:.1f} s ({time.time() - t0:.0f} s)")
    tl = json.load(open(f"{outdir}/{rdir(V)}/timeline.json"))
    if a.stage in ("all", "thumb") and hasattr(mod, "thumbnail"):
        tw, th = V.get("thumb_size", (1280, 720)); s = gfx.new_surface(tw, th); mod.thumbnail(s.getCanvas())
        mk = getattr(mod, "THUMB_MARK", (1215, 655, 34))
        if mk:
            import components; components.thumb_mark(s.getCanvas(), *mk)
        s.makeImageSnapshot().save(f"{outdir}/{out_name(V, 'thumb')}", skia.kPNG); print("miniatura lista")
    if a.stage in ("all", "video"):
        fd = f"{outdir}/{rdir(V)}/fotogramas"; os.makedirs(fd, exist_ok=True)
        if a.segment:
            render_video(V, tl, outdir, a.master, None, fd, segment=tuple(a.segment)); return
        if a.jobs > 1 and not a.preview: out = render_parallel(V, tl, outdir, a.vid, a.jobs, a.master)
        else: out = render_video(V, tl, outdir, a.master, a.preview, None if a.preview else fd)
        print(f"{V['id']}: vídeo listo {out} ({(time.time() - t0) / 60:.1f} min)")

if __name__ == "__main__":
    main()
