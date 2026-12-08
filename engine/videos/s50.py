"""Piezas comunes de los cinco Shorts de «50 curiosidades de GTA 6» (s50a … s50e, 9:16, 1080×1920, 30 fps).

Cada Short es una pieza propia (concepto, gancho y montaje propios) que lleva al vídeo largo con el «Vídeo relacionado» de
YouTube. Comparten la marca del vídeo largo: el tema «obsesion» (asfalto, sal, amarillo, mar) y el Obsesiómetro, que aquí
marca el nivel de la curiosidad (icono de la cabecera y tarjeta final). Montaje con ds_render: recortes verticales 4K/1080p
(v:) o franja 16:9 sobre su fondo desenfocado (c:). Sin créditos en pantalla (credit=False): van en la descripción y en el
comentario fijado. Bajo la voz suena la partida sin voces (Demucs): sep/c50/<fuente>.flac.
"""
import math, os, subprocess
import numpy as np, skia
import audio
from gfx import draw_text, rect, circle, font, text_w, draw_poly, hexc
from videos import ds_render as R
from videos import dc_render as D
from videos import gl_render as G
import mezzanine as MZ

SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BASE = "50_CURIOSIDADES_GTA6"
LONG_THUMB = os.path.join(ROOT, BASE, "VIDEO_PRINCIPAL", "MINIATURA.png")

ASF, SAL, AMA, MAR, ROJO = "#16181B", "#F3F0E9", "#FFC72C", "#13A8A0", "#E5484D"
D.THEMES["obsesion"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1=MAR, glow2="#0B4F4B", chap="NIVEL")
LV_COL = {1: MAR, 2: MAR, 3: AMA, 4: AMA, 5: ROJO}
NIVELES = {1: "LO VES EN TU PRIMERA HORA", 2: "LO VES SI TE FIJAS", 3: "LO VES SI HACES EL TONTO", 4: "LA LETRA PEQUEÑA",
           5: "SOLO LO VE UN OBSESIVO"}

Q, I, C, L = "QV9A1GYQ4Sc", "I7mNZv36mrQ", "nm8R4rk1-HM", "NwQKirh2dxE"
AUTORES = {Q: "IGN", I: "IGN", C: "IGN", L: "LazarBeam", "igHouseS": "IGN", "igRdrS": "IGN", "vcTomoDb": "Tomo (Vice City Clips)"}
D.AUTHOR.update(AUTORES); D.EDITED |= set(AUTORES)
# cortes de IGN que la detección (umbral 0,32) no ve, comprobados fotograma a fotograma: fundido con destello del muelle al
# carrito de perros calientes (708,32-708,48); día 21: Jason sentado en la cama (685,16-686,16) y primer plano (686,39), que se funde con el presentador
D.MANUAL_CUTS[C] = sorted(set(D.MANUAL_CUTS.get(C, []) + [685.16, 686.16, 686.39, 708.32, 708.5]))
# Short de IGN de la casa (franja 16:9 dentro de un vídeo vertical): la detección a 0,32 solo ve 5 de sus cortes. Fundidos
# coche → foto (1,66-1,80) y foto → jardín (6,72-6,86); el resto, notas del tablero (detección a 0,12, revisada a ojo)
D.MANUAL_CUTS["igHouseS"] = [1.66, 1.8, 6.72, 6.86, 28.733, 32.267, 34.667, 35.933, 38.2, 40.267, 42.967, 45.667, 48.1, 50.333]
NOMBRES = {Q: "IGN · 99 Incredible Little Details", I: "IGN · 11 Things You Didn't Know You Could Do",
           C: "IGN · I Fed Jason 55,780 Calories", L: "LazarBeam · Testing Everything In GTA 6",
           "igHouseS": "IGN · Short de la casa de 2021", "igRdrS": "IGN · Short del libro de RDR2",
           "vcTomoDb": "Tomo (Vice City Clips) · salto del puente levadizo"}

EX = dict(exag=0.6, cfg=0.4)
# ================================================================ cierre: avance de otra curiosidad del vídeo largo
# Cada Short termina con un avance 16:9 de OTRA de las 50 curiosidades, cortado justo antes del desenlace: la imagen se
# congela, aparece la pregunta que solo responde el vídeo largo y el rótulo «MÍRALO EN EL VÍDEO COMPLETO» con una flecha
# hacia el enlace del vídeo relacionado. La cabecera dice desde el primer fotograma qué número de las 50 es el Short.
CTA = dict(cta="MÍRALO EN EL VÍDEO COMPLETO", cta_on="video completo")
CIERRE = "Míralo en el video completo: el enlace está aquí abajo."
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)

def stem(v): return f"{SCR}/sep/c50/{v}.flac"

# ================================================================ tarjeta final: el vídeo relacionado
def gauge(c, x, y, lvl, a=1.0, k=2.2, pulse=0.0):
    """Obsesiómetro grande: cinco segmentos encendidos hasta el nivel (el último late)."""
    sw, sh, gap = 44 * k, 16 * k, 7 * k
    for j in range(5):
        on = j < lvl; col = LV_COL[j + 1] if on else "#3A3F47"
        s = 1 + (0.3 * pulse if j == lvl - 1 else 0)
        cx, cy = x + j * (sw + gap) + sw / 2, y
        c.save(); c.translate(cx, cy); c.scale(s, s); rect(c, -sw / 2, -sh / 2, sw, sh, col, a, r=4 * k); c.restore()
    return 5 * sw + 4 * gap

def g_rel(c, t, d, sh, ctx):
    """Cierre: la miniatura del vídeo largo, el número de la curiosidad y su nivel en el Obsesiómetro, y una flecha hacia el
    «Vídeo relacionado» de YouTube (debajo del título del Short)."""
    R.panel(c, t, ctx); W = R.W
    lvl = int(sh.get("nivel", ctx.V.get("nivel", 5)))
    p = R.ease_out_back(R.prog(t, 0.0, 0.45))
    draw_text(c, sh.get("kicker", "VIDEO RELACIONADO"), W / 2, 380, "anton", 92, AMA, R.ease_out(R.prog(t, 0, 0.3)), align="center", tracking=3)
    cw = 940; ch = cw * 9 / 16; x = (W - cw) / 2; y = 450
    if os.path.exists(LONG_THUMB):
        img = G.load_img(LONG_THUMB)
        c.save(); c.translate(W / 2, y + ch / 2); c.scale(p, p); c.translate(-W / 2, -(y + ch / 2))
        rect(c, x + 12, y + 16, cw, ch, "#000000", 0.5, r=24, blur=16)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, cw, ch), 22, 22), True)
        c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, cw, ch), R.SO_HQ); c.restore()
        rect(c, x, y, cw, ch, SAL, 1, r=22, stroke=5)
        if sh.get("num"):
            tag = f"Nº {sh['num']} DE 50"; f = font("anton", 54); tw = text_w(tag, f, 2) + 48
            rect(c, x + 24, y + 24, tw, 84, LV_COL[lvl] if lvl != 5 else ROJO, 1, r=14)
            draw_text(c, tag, x + 48, y + 88, "anton", 54, ASF if lvl < 5 else SAL, 1, tracking=2)
        c.restore()
    q = R.ease_out(R.prog(t, 0.35, 0.75))
    draw_text(c, f"NIVEL {lvl} · {NIVELES[lvl]}", W / 2, 1080, "anton", 50, SAL, q, align="center", tracking=2)
    gw = 5 * 44 * 2.2 + 4 * 7 * 2.2
    gauge(c, W / 2 - gw / 2, 1140, lvl, q, pulse=max(0.0, math.sin(t * 5)) * 0.6 * q)
    for j, ln in enumerate(sh.get("lines", [])):
        draw_text(c, ln, W / 2, 1240 + j * 58, "intersb", 44, "#CFC9BC", R.ease_out(R.prog(t, 0.6 + 0.1 * j, 0.95 + 0.1 * j)), align="center")
    # flecha que late hacia el enlace del vídeo relacionado (lo pone YouTube bajo el título del Short)
    st = (sh.get("st") or [1.2])[0]; a = R.ease_out(R.prog(t, st - 0.3, st))
    if a > 0:
        yy = 1330 + 16 * math.sin(t * 6)
        draw_poly(c, [(W / 2 - 46, yy), (W / 2 + 46, yy), (W / 2, yy + 52)], AMA, a)

R.GFX["rel"] = g_rel

# ================================================================ música
def music(style, seed, marks=(), quiet=(), gain=0.8):
    """Pista original del estilo dado. marks: [(id de beat, nivel 0..3)] para subir o bajar capas; quiet: beats sin voz donde
    manda la partida (la música baja a un 12 %)."""
    def fn(total, beats_tl):
        SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
        en = [(0.0, marks[0][1] if marks and marks[0][0] is None else 1)] + [(st[k][0], v) for k, v in marks if k is not None]
        y = audio.compose(style, total + 1.0, energy=en, seed=seed)[:n]
        t = np.arange(n) / SR; env = np.ones(n)
        for k in quiet:
            s0, s1 = st[k]; env[(t >= s0) & (t < s1)] = 0.12
        k_ = int(0.25 * SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
        y = y * env[:, None]
        fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
        return y / (np.abs(y).max() + 1e-9) * gain
    return fn

# ================================================================ portada (9:16)
def frame_png(src, out, t_off=0.0):
    """Fotograma de un plano (v: recorte vertical, c: franja 16:9) → PNG, para la portada."""
    if os.path.exists(out): return out
    k, vid, T, cx = R.parse(src)
    if k == "v":
        r = MZ.locate_v(vid, T, cx); path, loc = r[0], r[1]
    else:
        path, loc, _, _ = D.x_window(dict(src=f"x:{vid}@{T}"))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{loc + t_off:.3f}", "-i", path, "-frames:v", "1", out], check=True)
    return out

def portada(c, bg_png, lines, lvl, crop=None, kicker="GTA 6", hl=(1,), sizes=None, card=None):
    """Portada 9:16: fotograma real a sangre (o, con card=(u0, v0, u1, v1), una franja 16:9 en tarjeta sobre su propio fondo
    desenfocado, para material de menos resolución), degradado abajo, titular en tres líneas y el Obsesiómetro."""
    Wt, Ht = 1080, 1920
    if card:
        img = G.load_img(bg_png); iw, ih = img.width(), img.height()
        bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(40, 40)); bw = Ht * iw / ih
        c.drawImageRect(img, skia.Rect.MakeXYWH((Wt - bw) / 2, 0, bw, Ht), R.SO, bp); rect(c, 0, 0, Wt, Ht, "#05060A", 0.45)
        u0, v0, u1, v1 = card; cw = Wt - 60; ch = cw * (v1 - v0) * ih / ((u1 - u0) * iw); y = 300
        rect(c, 40, y + 14, cw, ch, "#000000", 0.5, r=26, blur=16)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(30, y, cw, ch), 24, 24), True)
        c.drawImageRect(img, skia.Rect.MakeLTRB(u0 * iw, v0 * ih, u1 * iw, v1 * ih), skia.Rect.MakeXYWH(30, y, cw, ch), R.SO_HQ, skia.Paint()); c.restore()
        rect(c, 30, y, cw, ch, AMA, 0.95, r=24, stroke=6)
    else:
        D._bg(c, bg_png, 0, 0, Wt, Ht, crop=crop)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 900)], [skia.Color(22, 24, 27, 250), skia.Color(22, 24, 27, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 900, Wt, 900), g)
    rect(c, 60, 140, 300, 92, AMA, 1, r=14); draw_text(c, kicker, 210, 212, "anton", 72, ASF, 1, align="center", tracking=5)
    sizes = sizes or [150] * len(lines); y = Ht - 140 - sum(s * 1.1 for s in sizes[1:])
    for j, (ln, sz) in enumerate(zip(lines, sizes)):
        draw_text(c, ln, 70, y, "anton", sz, AMA if j in hl else SAL, 1, tracking=2, stroke=sz * 0.05, stroke_color="#000000")
        if j + 1 < len(sizes): y += sizes[j + 1] * 1.1
    gw = gauge(c, Wt - 70 - (5 * 44 * 1.3 + 4 * 7 * 1.3), 186, lvl, 1.0, k=1.3)

# ================================================================ ajustes de vídeo
def video(vid, folder, title, header, beats, music_fn, fuentes, nivel, retencion, **k):
    os.makedirs(os.path.join(ROOT, folder, "trabajo"), exist_ok=True)
    V = dict(id=vid, folder=folder, file="SHORT_FINAL", res_dir="trabajo", theme="obsesion", header=header, credit=False, nivel=nivel,
             title=title, format="Short (9:16, 1080×1920, 30 fps) · partidas reales de GTA 6 con su sonido", music="tension", music_fn=music_fn,
             voice="host", beats=beats, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6,
             size=(1080, 1920), pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)],
                                   "sorpresa": [(0.7, 0.4), (0.8, 0.38)], "animada": [(0.6, 0.4), (0.7, 0.4)]}),
             game_audio={v: 0.0 for v in fuentes}, game_duck_db=-16.0, game_level=-16.0,
             game_audio_stems={v: (stem(v), 6.0) for v in fuentes},
             src_names={v: NOMBRES[v] for v in fuentes}, retencion=retencion,
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas",
             trans=("cut", 0.0), final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="PORTADA.png"))
    V.update(k); return V
