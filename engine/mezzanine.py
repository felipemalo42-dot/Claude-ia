"""Tramos de gameplay en calidad de entrega («mezzanine») para VIDEO_LARGO_GTA6 y su Short.

Cada tramo se lee directamente de la copia pública de mayor resolución (Internet Archive, AV1 4K/1080p) y se guarda en
1920×1080, 30 fps constantes, H.264 CRF 14 (prácticamente sin pérdidas), sin audio. Reglas:
- Grabaciones a 59,94 fps de un juego que funciona a 30 fps (cada imagen repetida dos veces): se eliminan las repeticiones
  (mpdecimate) y se conserva el ritmo original de imágenes únicas (fps=30000/1001). No se inventan fotogramas
  (sin interpolación) y no se cambia la velocidad: 29,97 → 30 fps es un 0,1 % más rápido, imperceptible.
- Grabación HDR10 (PQ, BT.2020): conversión a SDR BT.709 con el operador Hable, sin desaturar.
- Grabaciones a 29,97/30 fps: se conservan todos los fotogramas.
Correspondencia de tiempos: segundo T del original = inicio del tramo + t × 1,001 (t = segundo dentro del tramo).

Uso: python mezzanine.py [ID ...]   (sin argumentos: todos los tramos de WINDOWS que falten)
"""
import json, os, subprocess, sys, time

SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
OUT = os.environ.get("MEZ_DIR", f"{SCR}/xmez")
PROXY = ["-http_proxy", os.environ.get("HTTPS_PROXY", ""), "-ca_file", "/root/.ccr/ca-bundle.crt", "-tls_verify", "1"]
TONEMAP = ("zscale=w=1920:h=1080:filter=lanczos:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
SCALE = "scale=1920:1080:flags=lanczos,format=yuv420p"
DECIMATE = "mpdecimate=hi=64*12:lo=64*5:frac=0.33,fps=30000/1001"
# 59,94 → 29,97 quitando en cada pareja de fotogramas la imagen repetida (decimate, ciclo 2): conserva el ritmo real del juego.
# Con GTAsatara, mpdecimate (umbrales amplios) descartaba también imágenes distintas pero muy parecidas en escenas lentas y
# el vídeo repetía fotogramas que el original no repite (comprobado contra el original: 34 de 35 repeticiones).
DECIMATE2 = "decimate=cycle=2"
DEC = {"gJyMGHxCKHU": DECIMATE2, "cEDUO1zjB5c": DECIMATE2, "-UuHA1h-Cf8": DECIMATE2, "gvlY1gVmSKM": DECIMATE2, "NwQKirh2dxE": DECIMATE2}

# fuente → (fps del archivo, ¿HDR?)
SRC = {"Om4W6tYMF-0": (29.97, False), "gJyMGHxCKHU": (59.94, False), "ey0qks0aQ-c": (59.94, True),
       # vídeos 2 y 3 (Planeta Vice City, GTA 6 a juicio): 30 o 60 fps exactos (juego a 30 grabado a 60 → decimate)
       "cEDUO1zjB5c": (60.0, False), "-UuHA1h-Cf8": (60.0, False), "3UiRmXUIE9k": (30.0, False), "xnNu7YybiCM": (30.0, False),
       "jZka1Ay1-gI": (29.97, False), "gvlY1gVmSKM": (59.94, False), "NwQKirh2dxE": (60.0, False), "4HCd052lpnA": (30.0, False), "gN5qaT7u-uM": (29.97, False), "R9r9ew12GcA": (30.0, False),
       "qbhJRtgCx30": (59.94, False), "eD5ndr0OMM0": (30.0, False),
       "JHRVSzM2O2M": (59.94, False), "uMYUjOLOOVQ": (59.94, False)}   # estos dos: vídeos verticales de 1080×1920
VERTICAL = {"JHRVSzM2O2M", "uMYUjOLOOVQ", "R9r9ew12GcA"}
# fuentes que no son copias de YouTube: URL directa y recorte de la imagen de juego (sin los rótulos del montaje original)
# vídeo 4 (GTA 5 vs GTA 6): GTA 5 de Kotaku y The Escapist (2013), GTA 5 Enhanced de LOCAL GAMING (4K60) y la base de GTA 6 de Sirloin
SRC.update({"igPenta": (30.0, False), "igFP": (30.0, False), "igRocket": (30.0, False), "igPlaneV": (30.0, False),
            "NKq2GOBaJV8": (29.97, False), "QBMZ1ZXlflk": (60.0, False), "HAIx2b9ThL8": (59.94, False)})
# Shorts 10-14 (guías IGN 4K y la misión del huracán de Lootward)
SRC.update({"B0b5JhrGUJQ": (30.0, False)})
SRC.update({"rK6MXJpcaIA": (59.94, False)}); DEC["rK6MXJpcaIA"] = DECIMATE2   # vídeo largo de la policía (Cynic, 4K a 59,94)
SRC.update({"GByO53W1-fI": (60.0, False), "IqKb-yJGroE": (30.0, False), "gNMTCbS8Ytg": (60.0, False), "mMBdAMjCEnE": (60.0, False), "JPnJPuH4N6Q": (30.0, False)})   # Shorts rt/gr/fp/am (IGN; tiras limpias de los verticales ya recortadas en xmez)
SRC.update({"vpWestern": (30.0, False), "vpWaffles": (30.0, False), "vpWeazel": (30.0, False), "vpBurger": (30.0, False), "vpBradlaw": (30.0, False),
            "vpDive": (30.0, False), "vpGame": (30.0, False), "P-BbiYUPD-o": (30.0, False)})   # Shorts zp/jg/tb (Video Pump, CC BY 4.0; tiras limpias ya recortadas en xmez) e IGN
SRC.update({"IG2hfrBVjh4": (29.97, False), "Q5XgKNEnbP4": (30.0, False), "V99Ng_VTBUs": (59.94, False), "nqmpDCbz3lA": (30.0, False)})
DEC["V99Ng_VTBUs"] = "fps=30000/1001"   # GTA 5 en PC a 60 imágenes distintas por segundo: se toma una de cada dos (sin mpdecimate)
SRC["vpHospital1"] = (30.0, False)
SRC_URL = {"vpHospital1": "https://archive.org/download/videopump-2026-11-20-hospital-bill/24-hospital-bill-1191.mp4"}
SRC_CROP = {"vpHospital1": "crop=1080:608:0:656"}   # franja 16:9 con la partida dentro del vertical de Video Pump
# vídeo largo de los finales: recopilación con rótulos arriba, marcas de agua y subtítulos abajo → recorte 16:9 central (76 %)
SRC_CROP["B0b5JhrGUJQ"] = "crop=1938:1090:70:60"
# vídeo largo de los viejos protagonistas: Puzzle Knows (1080p30), Nostix Gaming (4K60, con rótulos arriba: se recorta la franja de abajo, 85 %) e IGN (4K)
SRC.update({"a8fK-RLK4qM": (30.0, False), "I1cHE-udf-Y": (60.0, False), "mlnfgO4G0n0": (60.0, False)})
SRC_CROP["I1cHE-udf-Y"] = "crop=3164:1780:338:380"   # sin los rótulos de dos líneas de arriba (82 %)
# Shorts 15-17 y vídeo largo de los animales: IGN (4K, 30 fps) y MELOO (1440p a 60 fps de un juego a 30)
SRC.update({"QV9A1GYQ4Sc": (30.0, False), "BuoEBQYYVYI": (30.0, False), "JKjf8-mt1X8": (30.0, False), "SwiOWTSQBbw": (60.0, False)})
DEC["SwiOWTSQBbw"] = DECIMATE2
# Nueva dirección (dic. 2026): Mandy, el prólogo y los Shorts — partidas sin comentarista (GTA Series, Sirloin, TG) y guías de IGN
SRC.update({"gyGEkYIcpYY": (30.0, False), "Zh6VrJuW_i8": (30.0, False), "nMZowx_HKzM": (30.0, False), "c702ZjW9ESw": (30.0, False),
            "fk_hf5nFlzA": (60.0, False), "Noj01-ScLv8": (59.94, False), "docvEw4uzNM": (59.94, False), "CwveFq2HA50": (59.94, False),
            "OgHePn5Kfls": (59.94, False), "Iy1N9vfQlOM": (59.94, False)})
for _v in ("fk_hf5nFlzA", "Noj01-ScLv8", "docvEw4uzNM", "CwveFq2HA50", "OgHePn5Kfls", "Iy1N9vfQlOM"): DEC[_v] = DECIMATE2
VERTICAL |= {"docvEw4uzNM", "CwveFq2HA50"}
# guías verticales de IGN sobre el prólogo: solo la franja de partida limpia (sin título, rótulos, subtítulos ni logo), en 16:9
SRC_CROP["OgHePn5Kfls"] = "crop=864:486:0:640"
SRC_CROP["Iy1N9vfQlOM"] = "crop=864:486:0:615"
SRC_CROP["gyGEkYIcpYY"] = SRC_CROP["Zh6VrJuW_i8"] = "crop=iw*0.78:ih*0.78:iw*0.06:ih*0.12"   # sin el logo de GTA Series ni los subtítulos
SRC_CROP["Noj01-ScLv8"] = "crop=iw*0.82:ih*0.82:iw*0.09:ih*0.06"                             # sin el logo TG ni los subtítulos
# vídeo especial (tres historias de terror): guías de IGN (La Llorona y el juego a 30 fps; los desaparecidos a 59,94 con
# imágenes repetidas) y Vice City de Testing Games y RajmanGaming HD (60 fps de un juego a 30 → decimate)
SRC.update({"x2jygdevpBQ": (30.0, False), "nVkw6F1jPeg": (30.0, False), "9ghxq2sC1f0": (59.94, False),
            "Ple3DDA24Tw": (60.0, False), "q_3FF5FmfXo": (60.0, False)})
for _v in ("9ghxq2sC1f0", "Ple3DDA24Tw", "q_3FF5FmfXo"): DEC[_v] = DECIMATE2
# vídeo y Short virales («¿qué pasa si…?»): jmwFILMS (cuerpos, 60 fps con imágenes distintas → fps=30), MotiveGTA (gasolina)
# y Frosher (salir del mapa) a 60 con imágenes repetidas → decimate; IGN (seis estrellas) a 29,97
SRC.update({"KBJzcFvhkBo": (60.0, False), "jFHpHTjyQ8o": (60.0, False), "GlngSbUrT9c": (60.0, False), "JZmmq3CS5Jo": (29.97, False)})
DEC["KBJzcFvhkBo"] = "fps=30"
for _v in ("jFHpHTjyQ8o", "GlngSbUrT9c"): DEC[_v] = DECIMATE2
# 50 curiosidades (c50): IGN «11 cosas» y «55.780 calorías» en 4K a 59,94 (se toma una imagen de cada dos); Shorts verticales
# de IGN, Video Pump y Vice City Clips como franjas 16:9 limpias (sin títulos, subtítulos, cara del creador ni créditos quemados)
SRC.update({"I7mNZv36mrQ": (59.94, False), "nm8R4rk1-HM": (59.94, False)})
for _v in ("I7mNZv36mrQ", "nm8R4rk1-HM"): DEC[_v] = "fps=30000/1001"
_A = "https://archive.org/download/"
for _k, (_u, _fps, _crop) in {
        "igHouseS": (_A + "youtube-AtEFWFI5VmQ/AtEFWFI5VmQ.webm", 59.94, "crop=1080:608:0:560"),
        "igRdrS": (_A + "youtube-ZCYBVSVEgo0/ZCYBVSVEgo0.webm", 59.94, "crop=1080:608:0:560"),
        "igFixS": (_A + "youtube-X2bhTfWp5VM/X2bhTfWp5VM.webm", 30.0, "crop=1080:608:0:620"),
        "igFocusS": (_A + "youtube-JHRVSzM2O2M/JHRVSzM2O2M.webm", 30.0, "crop=1080:608:0:620"),
        "vpUnder": (_A + "videopump-2026-11-20-under-the-house/21-crawled-under-the-house.mp4", 30.0, "crop=1080:608:0:656"),
        "vpLoading": (_A + "videopump-2026-11-20-loading-art-vs-real/28-loading-screen-art-vs-real.mp4", 30.0, "crop=1080:608:0:656"),
        "vpRoof": (_A + "videopump-2026-11-20-roofeaze/19-roofeaze-house-repairs.mp4", 30.0, "crop=996:560:42:680"),
        "vcTomoSir": (_A + "vcc-tomo-ig-sirens-20261120/vcc_tomo_ig_sirens.mp4", 30.0, "crop=1080:608:0:800"),
        "vcTomoPho": (_A + "vcc-tomo-yt-photos-20261120/vcc_tomo_yt_photos.mp4", 30.0, "crop=1080:608:0:800"),
        "vcKreekPoop": (_A + "vcc-kreek-tiktok-poop-20261119/vcc_kreek_tiktok_poop.mp4", 30.0, "crop=1080:608:0:790"),
        # Shorts de las 50 curiosidades: el salto de Tomo por el puente levadizo (franja limpia bajo el título y sobre los subtítulos)
        "vcTomoDb": (_A + "vcc-tomo-ig-drawbridge-v3-20261124/vcc_tomo_ig_drawbridge_v3.mp4", 30.0, "crop=1080:608:0:960"),
        # retrato completo: la zona de la partida (sin el rótulo ni el crédito de arriba) centrada sobre su copia desenfocada
        "vcCohhBike": (_A + "vcc-cohh-bike-b-20261126/vcc_cohh_bike_b.mp4", 30.0,
                       "crop=1080:1200:0:490,split[c50a][c50b];[c50b]scale=1920:1080,boxblur=40:2[c50bg];[c50a]scale=-2:1080[c50fg];[c50bg][c50fg]overlay=(W-w)/2:0"),
        }.items():
    SRC[_k] = (_fps, False); SRC_URL[_k] = _u; SRC_CROP[_k] = _crop
    if _fps > 50: DEC[_k] = "fps=30000/1001"
# El caso Russo (dic. 2026): guía de IGN en 4K a 29,97 (AV1); el tanque de GameV ya estaba arriba
SRC["GN3y7scpMYw"] = (29.97, False)
# Short independiente «si» (dic. 2026): guía de IGN sobre los cajeros en 4K a 25 fps (AV1). Sus recortes verticales los hace
# si_mez.py (reconstruye las imágenes que faltan para ir a 30 fps sin cambiar la duración), así que van a velocidad 1.
SRC["gCmnaPvU070"] = (25.0, False)
# Tres Shorts independientes más (dic. 2026): guías de IGN en 4K a 30 o 29,97 fps (AV1). Recortes verticales con
# si_mez.py (no hay imágenes que reconstruir: solo se recorta y se escala; a 29,97 el tramo dura un 0,1 % más, como en el resto).
SRC["3--JEQYRQDI"] = (30.0, False)   # la caja fuerte de la bolera
SRC["E11Ic5s14-0"] = (30.0, False)   # el reto de pesca de Cal
SRC["S94qsR5yYB0"] = (29.97, False)  # el «Only Up!» escondido (viaje alucinado de las cajas de transporte)
def rate(vid):
    """Segundos del original por segundo del tramo: 1,001 si el original va a 29,97/59,94 fps; 1 si va a 30/60 fps exactos."""
    return 1.0 if abs(SRC[vid][0] - round(SRC[vid][0])) < 1e-3 else 1.001
# tramos (segundos del original) que usa el montaje; se amplían 1 s por cada lado para poder ajustar los planos
_VD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
WINDOWS = {}
for _f in ("gx_windows.json", "pv_windows.json", "jz_windows.json", "cv_windows.json", "shx_windows.json", "sh2_windows.json", "fn_windows.json", "pl_windows.json", "vc_windows.json", "kj_windows.json", "sh3_windows.json", "an_windows.json", "md_windows.json", "pr_windows.json", "sh4_windows.json", "ll_windows.json", "qp_windows.json", "c50_windows.json", "s50_windows.json", "ru_windows.json"):   # un archivo por vídeo; se suman las ventanas de cada fuente
    if os.path.exists(os.path.join(_VD, _f)):
        for _k, _v in json.load(open(os.path.join(_VD, _f), encoding="utf-8")).items(): WINDOWS.setdefault(_k, []).extend(_v)
# encuadre propio de un tramo, en la resolución del original (antes de escalar a 1080p): [a, b, z, fx, fy] recorta 1/z del
# ancho y del alto, con el encuadre en (fx, fy) como en los planos (0 = izquierda/arriba, 1 = derecha/abajo). Sirve para dejar
# fuera rótulos, recuadros o subtítulos quemados que cambian de sitio a lo largo de una misma fuente sin perder nitidez (4K).
WCROP = {}
for _k, _v in WINDOWS.items():
    for _w in _v:
        if len(_w) >= 5: WCROP[(_k, round(float(_w[0]), 2), round(float(_w[1]), 2))] = tuple(float(x) for x in _w[2:5])

def wcrop_filter(vid, a, b):
    z, fx, fy = WCROP.get((vid, round(a, 2), round(b, 2)), (1.0, 0.5, 0.5))
    if z <= 1.0001: return None
    return f"crop=trunc(iw/{z:.4f}/2)*2:trunc(ih/{z:.4f}/2)*2:(iw-iw/{z:.4f})*{fx:.4f}:(ih-ih/{z:.4f})*{fy:.4f}"

def source(vid):
    """Copia local completa del original si existe (descargada con reanudación: la red corta las lecturas largas);
    si no, la URL de Internet Archive. → (lista de argumentos de entrada de ffmpeg sin -ss)"""
    loc = f"{OUT}/_src/{vid}.webm"
    if os.path.exists(loc): return [loc]
    return [*PROXY, SRC_URL.get(vid) or f"https://archive.org/download/youtube-{vid}/{vid}.webm"]

def complete(path, expected):
    """¿El tramo tiene toda su duración? Si la conexión se corta a mitad de descarga, ffmpeg termina «bien» con un
    archivo más corto: eso no puede pasar por bueno (los planos leerían más allá del final)."""
    try: d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
    except Exception: return False
    if d < expected - 0.4: print(f"  incompleto: {os.path.basename(path)} dura {d:.2f} s de {expected:.2f}", flush=True); return False
    return True

def name(vid, a, b): return f"{OUT}/{vid}_{a:07.2f}_{b:07.2f}.mp4"

def build(vid, a, b):
    out = name(vid, a, b)
    if os.path.exists(out): return out
    fps, hdr = SRC[vid]
    wc = wcrop_filter(vid, a, b)
    vf = ([SRC_CROP[vid]] if vid in SRC_CROP else []) + ([wc] if wc else []) + [TONEMAP if hdr else (SCALE.replace("1920:1080", "1080:1920") if vid in VERTICAL else SCALE)]
    if fps > 50: vf.append(DEC.get(vid, DECIMATE))
    vf.append("setpts=N/(30*TB)")
    inp = source(vid)
    tmp = out + ".part.mp4"; t0 = time.time()
    cmd = ["nice", "-n", os.environ.get("MEZ_NICE", "8"), "ffmpeg", "-nostdin", "-v", "error", "-y", *inp[:-1], "-ss", f"{a:.3f}", "-i", inp[-1], "-t", f"{b - a:.3f}", "-an",
           "-vf", ",".join(vf), "-r", "30", "-fps_mode", "cfr", "-c:v", "libx264", "-preset", os.environ.get("MEZ_PRESET", "slow"), "-crf", os.environ.get("MEZ_CRF", "14"), "-pix_fmt", "yuv420p",
           "-g", "30", "-bf", "2", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", tmp]
    for k in range(4):
        r = subprocess.run(cmd)
        if r.returncode == 0 and complete(tmp, (b - a) / rate(vid)): break
        print(f"  reintento {k + 1} de {vid} {a}-{b}", flush=True); time.sleep(5 * (k + 1))
    else: raise RuntimeError(f"no se pudo extraer {vid} {a}-{b}")
    os.replace(tmp, out); print(f"  {os.path.basename(out)} · {time.time() - t0:.0f} s", flush=True)
    return out

def windows_for(vid): return [(float(w[0]), float(w[1])) for w in WINDOWS.get(vid, [])]

# ---------------------------------------------------------------- recortes verticales 9:16 para el Short (desde la copia 4K)
VWIN = {}
for _f in ("gs_windows.json", "ps_windows.json", "js_windows.json", "zp_windows.json", "kjv_windows.json", "sh3v_windows.json", "sh4v_windows.json", "lpv_windows.json", "cuv_windows.json", "s50v_windows.json", "rpv_windows.json", "siv_windows.json", "si2v_windows.json", "si3v_windows.json", "si4v_windows.json"):
    if os.path.exists(os.path.join(_VD, _f)):
        for _k, _v in json.load(open(os.path.join(_VD, _f), encoding="utf-8")).items(): VWIN.setdefault(_k, []).extend(_v)
def vname(vid, a, b, cx): return f"{OUT}/{vid}_{a:07.2f}_{b:07.2f}_v{cx:.2f}.mp4"

def build_v(vid, a, b, cx):
    """Recorte vertical (9:16) centrado en cx (0-1) de la copia de mayor resolución → 1080×1920, 30 fps, solo imágenes únicas."""
    out = vname(vid, a, b, cx)
    if os.path.exists(out): return out
    fps, hdr = SRC[vid]
    crop = f"crop=ih*9/16:ih:max(0\\,min(iw-ih*9/16\\,iw*{cx:.4f}-ih*9/32)):0"
    vf = [crop, (TONEMAP.replace("w=1920:h=1080", "w=1080:h=1920") if hdr else "scale=1080:1920:flags=lanczos,format=yuv420p")]
    if fps > 50: vf.append(DEC.get(vid, DECIMATE))
    vf.append("setpts=N/(30*TB)")
    inp = source(vid); tmp = out + ".part.mp4"; t0 = time.time()
    cmd = ["nice", "-n", os.environ.get("MEZ_NICE", "8"), "ffmpeg", "-nostdin", "-v", "error", "-y", *inp[:-1], "-ss", f"{a:.3f}", "-i", inp[-1], "-t", f"{b - a:.3f}", "-an",
           "-vf", ",".join(vf), "-r", "30", "-fps_mode", "cfr", "-c:v", "libx264", "-preset", os.environ.get("MEZ_PRESET", "slow"), "-crf", os.environ.get("MEZ_CRF", "14"), "-pix_fmt", "yuv420p",
           "-g", "30", "-bf", "2", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", tmp]
    for k in range(4):
        if subprocess.run(cmd).returncode == 0 and complete(tmp, (b - a) / rate(vid)): break
        print(f"  reintento {k + 1} de {vid} {a}-{b} (vertical)", flush=True); time.sleep(5 * (k + 1))
    else: raise RuntimeError(f"no se pudo extraer {vid} {a}-{b} (vertical)")
    os.replace(tmp, out); print(f"  {os.path.basename(out)} · {time.time() - t0:.0f} s", flush=True); return out

def locate_v(vid, T, cx=None):
    """Entre los recortes que contienen T con ese encuadre, el que deja más metraje por delante."""
    best = None
    for w in VWIN.get(vid, []):
        a, b, c_ = float(w[0]), float(w[1]), float(w[2])
        if a <= T < b and (cx is None or abs(c_ - cx) < 1e-3):
            p = vname(vid, a, b, c_)
            if os.path.exists(p) and (best is None or b > best[0]): best = (b, p, (T - a) / rate(vid), (b - T) / rate(vid) - 0.12)
    return best[1:] if best else None

def locate(vid, T):
    """Segundo T del original → (archivo del tramo, segundo dentro del tramo) o None si no hay tramo."""
    best = None   # si varios tramos contienen T, el que deja más metraje por delante
    for a, b in windows_for(vid):
        if a <= T < b:
            p = name(vid, a, b)
            if os.path.exists(p) and (best is None or b > best[0]): best = (b, p, (T - a) / rate(vid))
    return best[1:] if best else None

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:2] == ["--short"]:
        for vid, ws in VWIN.items():
            if sys.argv[2:] and vid not in sys.argv[2:]: continue   # python mezzanine.py --short [ID ...]
            for w in ws: build_v(vid, float(w[0]), float(w[1]), float(w[2]))
        print("FIN", flush=True); sys.exit(0)
    if os.environ.get("MEZ_ONLY"):   # p. ej. MEZ_ONLY=cv: solo los tramos de ese vídeo (las fuentes se comparten entre vídeos)
        WINDOWS = {k: v for k, v in json.load(open(os.path.join(_VD, os.environ["MEZ_ONLY"] + "_windows.json"), encoding="utf-8")).items()}
    ids = sys.argv[1:] or list(WINDOWS)
    for vid in ids:
        for a, b in windows_for(vid): build(vid, a, b)
    print("FIN", flush=True)
