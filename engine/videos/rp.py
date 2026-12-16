"""Campaña de Shorts del caso Russo (rp1, rp2): piezas comunes. 9:16, 1080×1920, 30 fps.

Dos Shorts que llevan al vídeo largo «¿Quién mató al presidente de GTA 6? El caso Russo»
(VIDEO_LARGO_12_GTA6_EL_CASO_RUSSO) con el «Vídeo relacionado» de YouTube. Cada uno es una pieza propia:
- rp1 cuenta una escena (la Oficina Oval bajo la isla y la cinta);
- rp2 compara pruebas (Russo y Kennedy, y el muro de Miami).
Mismo sistema visual que el largo: paleta «noche» de Sal y Asfalto, amarillo de acento.

Montaje con ds_render. Recortes verticales 4K del original (v:, mezzanine.build_v, ventanas en rpv_windows.json) y fotos
fijas en vertical (g:photo), con acercamiento lento y marcas. Sin créditos en pantalla (credit=False): van en la descripción y
en el comentario fijado.

Añadidos a ds_render:
- end_at: el plano termina justo en ese segundo del original, para enlazar sin salto con el plano siguiente;
- dlg: frase del juego traducida, con su tiempo en el original;
- digits, quote y nums: rótulos sobre la imagen;
- gamma: aclara las sombras de un plano muy oscuro del búnker.
"""
import math, os
import numpy as np, skia
import audio
import components as K
from gfx import *
from videos import ds_render as R
from videos import dc_render as D
from videos import gl_render as G
import mezzanine as MZ

SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LONG = "VIDEO_LARGO_12_GTA6_EL_CASO_RUSSO"
FOTOS = os.path.join(ROOT, LONG, "trabajo", "fotos")
LONG_THUMB = os.path.join(ROOT, LONG, "MINIATURA.png")
W, H = R.W, R.H
INK, WHITE = R.INK, R.WHITE
ASF, SAL, AMA, MAR, ROJO = "#16181B", "#F3F0E9", "#FFC72C", "#13A8A0", "#E5484D"

GN = "GN3y7scpMYw"
D.AUTHOR[GN] = "IGN"; D.EDITED.add(GN)
# Cortes del original, revisados a ojo. La detección de escena no ve los del búnker, que es muy oscuro:
# - plaza y muro: 69,9 · 79,07 · 85,7 · 92,73;
# - mapa → puerta: 131,88;
# - entrada del túnel: 148,63;
# - escritorio de frente: 172,0;
# - segunda escucha de la cinta: 214,0;
# - fundido del primer plano de Lucía al memorando: 227,3.
D.MANUAL_CUTS[GN] = sorted(set(D.MANUAL_CUTS.get(GN, []) + [69.9, 79.07, 85.7, 92.73, 131.88, 148.63, 172.0, 214.0, 227.3]))
D.THEMES["cinta"] = dict(acc=AMA, acc2=SAL, bg="#0E1012", glow1=ROJO, glow2="#3B1013", chap="CINTA")
D.THEMES["expediente"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1=MAR, glow2="#0B4F4B", chap="PISTA")

def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
def Vc(T, cx, anchor=None, **k):
    """Recorte vertical del original: segundo T, encuadre cx (debe coincidir con una ventana de rpv_windows.json)."""
    return S(anchor, f"v:{GN}@{T}@{cx}", **k)
def Gx(anchor, kind, **k): return S(anchor, f"g:{kind}", **k)
def foto(name): return os.path.join(FOTOS, name)

# ================================================================ tabla de planos: ds_render + end_at + diálogos
_T = R._T
_orig_table = R.table
def table(ctx):
    if "shots" in R._T: return R._T
    T = _orig_table(ctx); prev = None
    for s in T["shots"]:
        if s["src"].startswith("g:"): prev = s; continue
        k_, vid_, T_, cx_ = R.parse(s["src"])
        if s.get("end_at") is not None:   # el plano acaba en end_at del original: enlaza sin salto con el siguiente
            T_ = s["end_at"] - (s["t1"] - s["t0"]) * MZ.rate(vid_)
        if s.get("cont"):   # sigue el plano anterior sin saltar (mismo tramo del original, con otro sonido o con la voz encima)
            _, pv_, pT_, pcx_ = R.parse(prev["src"]); vid_ = pv_; cx_ = cx_ if cx_ is not None else pcx_
            T_ = pT_ + (s["t0"] - prev["t0"]) * MZ.rate(vid_)
        if s.get("end_at") is not None or s.get("cont"):
            s["src"] = f"{k_}:{vid_}@{T_:.3f}" + (f"@{cx_}" if cx_ is not None else ""); s.pop("_w", None)
        prev = s
        if s.get("dlg"):   # frases del juego en tiempo del vídeo final
            s["dlg_g"] = [(s["t0"] + (a - T_) / MZ.rate(vid_), s["t0"] + (b - T_) / MZ.rate(vid_), who, txt) for a, b, who, txt in s["dlg"]]
    return T
R.table = table          # ds_render (scene, validate) usa esta tabla
window, validate, parse, scene = R.window, R.validate, R.parse, R.scene

# gamma: aclara las sombras de un plano muy oscuro del búnker (curva por canal; 1 = sin cambio, 0,75 = sombras más claras)
_orig_footage = R.footage
_GAMMA = {}
def footage(c, sh, tau, d, ctx, slot="main"):
    g = sh.get("gamma")
    if not g: return _orig_footage(c, sh, tau, d, ctx, slot)
    if g not in _GAMMA:
        tb = [int(round(255 * (i / 255) ** g)) for i in range(256)]
        _GAMMA[g] = skia.TableColorFilter.MakeARGB(None, tb, tb, tb)
    p = skia.Paint(); p.setColorFilter(_GAMMA[g])
    c.saveLayer(None, p); _orig_footage(c, sh, tau, d, ctx, slot); c.restore()
R.footage = footage

# ================================================================ rótulos sobre la imagen
def _cue(sh, i, default=0.0):
    st = sh.get("st") or []
    return st[i] if i is not None and i < len(st) else default

def draw_dlg(c, gt, sh, ctx):
    """Frase del juego traducida: etiqueta de quién habla y la frase, en una caja abajo (donde irían los subtítulos)."""
    TH = R.th(ctx); y0 = ctx.V.get("dlg_y", 1330)
    for g0, g1, who, txt in sh.get("dlg_g", []):
        if not (g0 - 0.2 <= gt <= g1 + 0.35): continue
        p = ease_out(prog(gt, g0 - 0.15, g0 + 0.15)) * (1 - prog(gt, g1 + 0.1, g1 + 0.35))
        if p <= 0: continue
        lines = wrap(txt, "dmserifi", 56, W - 200); hh = 96 + 66 * len(lines)
        rect(c, 70, y0, W - 140, hh, "#05060A", 0.78 * p, r=26)
        rect(c, 70, y0, 10, hh, TH["acc"], p, r=4)
        draw_text(c, who, 112, y0 + 52, "ovmonomd", 30, TH["acc"], p, tracking=2)
        for j, ln in enumerate(lines): draw_text(c, ln, 112, y0 + 116 + j * 66, "dmserifi", 56, WHITE, p)

def draw_digits(c, tau, sh, ctx):
    """Teclado: seis casillas vacías que se encienden una a una (no se revela el código)."""
    TH = R.th(ctx); n = int(sh["digits"]); bw, bh, gap = 118, 150, 22; x0 = (W - (n * bw + (n - 1) * gap)) / 2; y = sh.get("digits_y", 1150)
    a = ease_out(prog(tau, 0.1, 0.4))
    draw_text(c, "CÓDIGO · 6 CIFRAS", W / 2, y - 34, "ovmonomd", 34, TH["acc"], a, align="center", tracking=3)
    for k in range(n):
        q = ease_out_back(prog(tau, 0.25 + 0.12 * k, 0.5 + 0.12 * k))
        if q <= 0: continue
        cx_ = x0 + k * (bw + gap) + bw / 2
        c.save(); c.translate(cx_, y + bh / 2); c.scale(q, q)
        rect(c, -bw / 2, -bh / 2, bw, bh, "#05060A", 0.75, r=16); rect(c, -bw / 2, -bh / 2, bw, bh, TH["acc"], 0.95, r=16, stroke=4)
        if (int(tau * 2.2) + k) % n == 0: rect(c, -28, 34, 56, 8, TH["acc"], 0.9, r=3)   # cursor que recorre las casillas
        else: draw_text(c, "_", 0, 40, "anton", 90, "#6B6F76", 0.9, align="center")
        c.restore()

def draw_quote(c, tau, sh, ctx):
    """Cita de la cinta: frase traducida, de quién es y una nota debajo."""
    TH = R.th(ctx); q = sh["quote"]; t0 = _cue(sh, q.get("at"), 0.1)
    p = ease_out_back(prog(tau, t0, t0 + 0.4))
    if p <= 0: return
    y = q.get("y", 300); lines = wrap(f"«{q['text']}»", "dmserifi", 60, W - 200); hh = 120 + 72 * len(lines) + (56 if q.get("sub") else 0)
    c.save(); c.translate(W / 2, y + hh / 2); c.scale(0.9 + 0.1 * p, 0.9 + 0.1 * p); c.translate(-W / 2, -(y + hh / 2))
    a = clamp(p)
    rect(c, 70, y, W - 140, hh, "#05060A", 0.86 * a, r=28); rect(c, 70, y, W - 140, hh, TH["acc"], a, r=28, stroke=4)
    draw_text(c, q["who"], 110, y + 58, "ovmonomd", 30, TH["acc"], a, tracking=2)
    for j, ln in enumerate(lines): draw_text(c, ln, 110, y + 128 + j * 72, "dmserifi", 60, WHITE, a)
    if q.get("sub"): draw_text(c, q["sub"], 110, y + 128 + len(lines) * 72 + 22, "intersb", 34, "#B9B4A8", a)
    c.restore()

def draw_nums(c, tau, sh, ctx):
    """Los números de la cinta, en grande, como el contador de una grabadora."""
    TH = R.th(ctx); n = sh["nums"]; t0 = _cue(sh, n.get("at"), 0.2); y = n.get("y", 360)
    digs = n["text"].split()
    for k, dg in enumerate(digs):
        q = ease_out_back(prog(tau, t0 + 0.14 * k, t0 + 0.14 * k + 0.3))
        if q <= 0: continue
        x = W / 2 + (k - (len(digs) - 1) / 2) * 190
        c.save(); c.translate(x, y + 110); c.scale(q, q)
        rect(c, -80, -110, 160, 220, "#05060A", 0.85, r=18); rect(c, -80, -110, 160, 220, TH["acc"], 1, r=18, stroke=5)
        rect(c, -80, -4, 160, 8, "#000000", 0.5)
        draw_text(c, dg, 0, 66, "anton", 170, WHITE, 1, align="center"); c.restore()
    if n.get("sub"):
        s0 = _cue(sh, n.get("sub_at"), t0 + 0.14 * len(digs) + 0.2); q = ease_out(prog(tau, s0, s0 + 0.3))
        fs = font("anton", 64); tw = text_w(n["sub"], fs, 3) + 80
        rect(c, (W - tw) / 2, y + 260, tw, 96, TH["acc"], q, r=48)
        draw_text(c, n["sub"], W / 2, y + 330, "anton", 64, INK, q, align="center", tracking=3)

# ================================================================ cabecera, subtítulos y rótulos (encima de todo)
def _icon(c, kind, p, acc):
    if kind == "cinta":   # casete: dos bobinas
        rect(c, 72, 144, 82, 54, acc, p, r=8, stroke=5); rect(c, 88, 182, 50, 12, acc, p, r=3)
        for x in (96, 130): circle(c, x, 164, 9, acc, p, stroke=4)
    else:                 # lupa
        circle(c, 106, 162, 22, acc, p, stroke=6); line(c, 122, 178, 142, 198, acc, p, w=8)

def overlay(c, gt, ctx):
    T = table(ctx); import bisect
    i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]; TH = R.th(ctx); V = ctx.V; tau = gt - sh["t0"]
    if sh.get("digits"): draw_digits(c, tau, sh, ctx)
    if sh.get("quote"): draw_quote(c, tau, sh, ctx)
    if sh.get("nums"): draw_nums(c, tau, sh, ctx)
    p = ease_out(prog(gt, 0.0, 0.4))
    rect(c, 40, 120, W - 80, 104, INK, 0.78 * p, r=52)
    _icon(c, V.get("icon", "cinta"), p, TH["acc"])
    draw_text(c, V.get("header", ""), W - 90, 188, "anton", 50, TH["acc"], p, align="right", tracking=2)
    draw_dlg(c, gt, sh, ctx)
    if not sh.get("nocap"):
        K.short_captions(c, gt, ctx, y=sh.get("cap_y", V.get("cap_y", 1420)), size=V.get("cap_size", 86), maxw=960, hl=V.get("cap_hl", AMA))

# ================================================================ foto fija en vertical
def _crop_rect(img, cx, cy, wf):
    """Rectángulo 9:16 de la imagen: centro (cx, cy) y ancho wf (fracciones), sin salirse."""
    iw, ih = img.width(), img.height(); w = wf * iw; h = w * H / W
    if h > ih: h = ih; w = h * W / H
    x = min(max(cx * iw - w / 2, 0), iw - w); y = min(max(cy * ih - h / 2, 0), ih - h)
    return skia.Rect.MakeXYWH(x, y, w, h)

def g_photo(c, t, d, sh, ctx):
    """Foto a sangre en 9:16 con acercamiento lento (kb: dos encuadres (cx, cy, ancho)), marcas circulares sobre la foto
    (rings: (u, v, radio, cue)), etiqueta de origen (cert), líneas de traducción (trans) y sello (stamp)."""
    TH = R.th(ctx); img = G.load_img(foto(sh["img"]), maxw=4000)
    if sh.get("kbk"):   # varios encuadres: [(momento, (cx, cy, ancho))]; momento en segundos o "cN" = cue N; se llega a cada uno en ese momento
        ks = [(_cue(sh, int(m[1:])) if isinstance(m, str) else m, v) for m, v in sh["kbk"]]
        cx, cy, wf = ks[0][1]
        for (m0, v0), (m1, v1) in zip(ks, ks[1:]):
            if t >= m0: e = ease_io(prog(t, m0, max(m1, m0 + 0.3))); cx, cy, wf = (lerp(v0[j], v1[j], e) for j in range(3))
        if t > ks[-1][0]: wf *= 1 - 0.04 * prog(t, ks[-1][0], d + 1.0)   # tras el último, un acercamiento muy lento
    else:
        (a0, a1) = sh["kb"]; k0, k1 = sh.get("kb_t", (0.0, d))
        e = ease_io(prog(t, k0, k1)); cx, cy, wf = (lerp(a0[j], a1[j], e) for j in range(3))
    src = _crop_rect(img, cx, cy, wf)
    rect(c, 0, 0, W, H, "#000000", 1)
    c.drawImageRect(img, src, skia.Rect.MakeWH(W, H), R.SO_HQ, skia.Paint())
    if sh.get("dim"): rect(c, 0, 0, W, H, "#05060A", sh["dim"])
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, H), (0, H - 760)], [skia.Color(5, 6, 10, 210), skia.Color(5, 6, 10, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, H - 760, W, 760), g)
    s = W / src.width(); iw, ih = img.width(), img.height()
    for rg in sh.get("rings", []):
        u, v, r, cue = rg[:4]; lab = rg[4] if len(rg) > 4 else sh.get("ring_label")
        t0 = _cue(sh, cue, 0.3); q = ease_out_back(prog(t, t0, t0 + 0.45))
        if q <= 0: continue
        x = (u * iw - src.left()) * s; y = (v * ih - src.top()) * s; rr = r * iw * s * (1.0 + 0.06 * math.sin((t - t0) * 6))
        circle(c, x, y, rr * q, "#000000", 0.35, stroke=14); circle(c, x, y, rr * q, TH["acc"], 1, stroke=8)
        if lab and 0 <= x <= W:   # rótulo debajo de la marca (solo mientras la marca está en el encuadre), o encima si la marca está abajo (no pisa los subtítulos)
            hw = text_w(lab, font("anton", 56), 2) / 2 + 30; xl = min(max(x, hw), W - hw)   # el rótulo no se sale por los bordes
            draw_text(c, lab, xl, (y - rr - 34) if y > 1000 else (y + rr + 70), "anton", 56, TH["acc"], clamp(q), align="center", tracking=2, stroke=5, stroke_color="#000000")
    if sh.get("cert"): G.chip(c, 40, 250, sh["cert"], ease_out(prog(t, 0.1, 0.4)), 30, TH["acc"])
    tr = sh.get("trans")
    if tr:
        y0 = tr.get("y", 1000); hl = tr.get("hl", [])
        rect(c, 60, y0 - 70, W - 120, 74 + 74 * len(tr["lines"]), "#05060A", 0.8 * ease_out(prog(t, _cue(sh, tr.get("at", 0), 0.2), _cue(sh, tr.get("at", 0), 0.2) + 0.3)), r=24)
        draw_text(c, tr.get("kicker", "TRADUCCIÓN"), 100, y0 - 20, "ovmonomd", 28, TH["acc"], ease_out(prog(t, _cue(sh, tr.get("at", 0), 0.2), _cue(sh, tr.get("at", 0), 0.2) + 0.3)), tracking=3)
        for j, ln in enumerate(tr["lines"]):
            cj = tr["cues"][j] if tr.get("cues") else tr.get("at", 0)
            q = ease_out(prog(t, _cue(sh, cj, 0.3 + 0.25 * j), _cue(sh, cj, 0.3 + 0.25 * j) + 0.3))
            draw_text(c, ln, 100, y0 + 52 + 74 * j, "anton", 58, TH["acc"] if j in hl else WHITE, q, tracking=1)
    st = sh.get("stamp")
    if st:
        t0 = _cue(sh, st.get("at"), 0.4); q = ease_out_back(prog(t, t0, t0 + 0.35), 2.4)
        if q > 0:
            fs = font("anton", st.get("size", 110)); tw = text_w(st["text"], fs, 4) + 90; col = st.get("col", ROJO)
            c.save(); c.translate(W / 2, st.get("y", 820)); c.rotate(st.get("rot", -8)); c.scale(1.6 - 0.6 * q, 1.6 - 0.6 * q)
            a = clamp(q * 1.5)
            rect(c, -tw / 2, -st.get("size", 110) * 0.8, tw, st.get("size", 110) * 1.25, col, 0.18 * a, r=10)
            rect(c, -tw / 2, -st.get("size", 110) * 0.8, tw, st.get("size", 110) * 1.25, col, a, r=10, stroke=9)
            draw_text(c, st["text"], 0, st.get("size", 110) * 0.32, "anton", st.get("size", 110), col, a, align="center", tracking=4)
            c.restore()
    vignette(c, W, H, 0.3)

# ================================================================ pantalla partida: dos fotos con su marca (el juego arriba, la realidad abajo)
def g_split(c, t, d, sh, ctx):
    TH = R.th(ctx); rect(c, 0, 0, W, H, TH["bg"], 1)
    half = (H - 12) / 2
    for j, part in enumerate(sh["parts"]):
        img = G.load_img(foto(part["img"]), maxw=4000); iw, ih = img.width(), img.height()
        cx, cy, wf = part["view"]; w = wf * iw; h = w * half / W
        x = min(max(cx * iw - w / 2, 0), iw - w); y = min(max(cy * ih - h / 2, 0), ih - h); src = skia.Rect.MakeXYWH(x, y, w, h)
        z = 1 + 0.05 * prog(t, 0, d); sw, shh = src.width() / z, src.height() / z
        src = skia.Rect.MakeXYWH(src.centerX() - sw / 2, src.centerY() - shh / 2, sw, shh)
        y0 = j * (half + 12); q = ease_out(prog(t, 0.15 * j, 0.15 * j + 0.4))
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0, y0, W, half))
        c.drawImageRect(img, src, skia.Rect.MakeXYWH(0, y0 + (1 - q) * 80, W, half), R.SO_HQ, skia.Paint()); c.restore()
        s = W / src.width(); u, v, r = part["ring"]
        rx = (u * iw - src.left()) * s; ry = y0 + (v * ih - src.top()) * s; rr = r * iw * s
        pr = ease_out_back(prog(t, 0.5 + 0.2 * j, 0.95 + 0.2 * j))
        if pr > 0:
            circle(c, rx, ry, rr * pr, "#000000", 0.35, stroke=14); circle(c, rx, ry, rr * pr, TH["acc"], 1, stroke=8)
        G.chip(c, 40, y0 + (150 if j else 250), part["label"], q, 30, TH["acc"])
    rect(c, 0, half, W, 12, TH["acc"], 1)
    st = sh.get("stamp")
    if st:
        t0 = _cue(sh, st.get("at"), 1.0); q = ease_out_back(prog(t, t0, t0 + 0.35), 2.4)
        if q > 0:
            fs = font("anton", 120); tw = text_w(st["text"], fs, 4) + 100
            c.save(); c.translate(W / 2, half + 6); c.rotate(-6); c.scale(1.6 - 0.6 * q, 1.6 - 0.6 * q); a = clamp(q * 1.5)
            rect(c, -tw / 2, -96, tw, 150, INK, 0.9 * a, r=12); rect(c, -tw / 2, -96, tw, 150, TH["acc"], a, r=12, stroke=9)
            draw_text(c, st["text"], 0, 38, "anton", 120, TH["acc"], a, align="center", tracking=4); c.restore()
    vignette(c, W, H, 0.25)

# ================================================================ cara a cara: Russo (juego) frente a Kennedy (realidad)
def _portrait(c, img, view, x, y, w, h, q, col, label):
    iw, ih = img.width(), img.height(); cx, cy, wf = view; sw = wf * iw; shh = sw * h / w
    src = skia.Rect.MakeXYWH(min(max(cx * iw - sw / 2, 0), iw - sw), min(max(cy * ih - shh / 2, 0), ih - shh), sw, shh)
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(0.85 + 0.15 * q, 0.85 + 0.15 * q); c.translate(-(x + w / 2), -(y + h / 2))
    a = clamp(q); rect(c, x + 10, y + 14, w, h, "#000000", 0.5 * a, r=22, blur=14)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 20, 20), True)
    p = skia.Paint(); p.setAlphaf(a); c.drawImageRect(img, src, skia.Rect.MakeXYWH(x, y, w, h), R.SO_HQ, p); c.restore()
    rect(c, x, y, w, h, col, a, r=20, stroke=6)
    fs = font("anton", 40); tw = text_w(label, fs, 2) + 40
    rect(c, x + (w - tw) / 2, y + h - 34, tw, 68, col, a, r=12); draw_text(c, label, x + w / 2, y + h + 14, "anton", 40, INK, a, align="center", tracking=2)
    c.restore()

def g_vs(c, t, d, sh, ctx):
    """Las dos fichas lado a lado: el presidente del juego y el real. Filas que se encienden con la voz (cues) y el veredicto."""
    R.panel(c, t, ctx); TH = R.th(ctx); st = sh.get("st") or []
    _portrait(c, G.load_img(foto("juego_tablero.jpg"), maxw=4000), (0.473, 0.6, 0.085), 70, 290, 450, 560, ease_out_back(prog(t, 0.0, 0.4)), TH["acc"], "RUSSO · GTA 6")
    _portrait(c, G.load_img(foto("John_Fitzgerald_Kennedy_official_White_House_portrait_July_1963_.jpg"), maxw=2000), (0.42, 0.36, 0.62),
              560, 290, 450, 560, ease_out_back(prog(t, 0.12, 0.52)), SAL, "KENNEDY · REAL")
    rows = sh["rows"]
    for j, (lab, a_, b_) in enumerate(rows):
        t0 = sh.get("row_t", [0.35, 0.6, 0.85])[j]; q = ease_out(prog(t, t0, t0 + 0.3)); y = 960 + j * 112
        if q <= 0: continue
        rect(c, 70, y - 70, W - 140, 96, "#05060A", 0.7 * q, r=16)
        draw_text(c, lab, W / 2, y - 34, "ovmonomd", 24, "#B9B4A8", q, align="center", tracking=3)
        draw_text(c, a_, 295, y + 8, "anton", 46, TH["acc"], q, align="center", tracking=1)
        draw_text(c, b_, 785, y + 8, "anton", 46, SAL, q, align="center", tracking=1)
    bt = sh.get("badge")
    if bt:
        t0 = _cue(sh, 0, 1.6); q = ease_out_back(prog(t, t0, t0 + 0.35), 2.2)
        if q > 0:
            fs = font("anton", 62); tw = text_w(bt, fs, 3) + 80
            c.save(); c.translate(W / 2, 1300); c.rotate(-3); c.scale(q, q)
            rect(c, -tw / 2, -56, tw, 104, ROJO, 1, r=14); draw_text(c, bt, 0, 22, "anton", 62, WHITE, 1, align="center", tracking=3); c.restore()

# ================================================================ cierre: el vídeo relacionado
def _thumb_card(c, x, y, cw, p, label=None):
    if not os.path.exists(LONG_THUMB): return
    ch = cw * 9 / 16; img = G.load_img(LONG_THUMB)
    c.save(); c.translate(x + cw / 2, y + ch / 2); c.scale(p, p); c.translate(-(x + cw / 2), -(y + ch / 2))
    rect(c, x + 12, y + 16, cw, ch, "#000000", 0.5, r=24, blur=16)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, cw, ch), 22, 22), True)
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, cw, ch), R.SO_HQ); c.restore()
    rect(c, x, y, cw, ch, SAL, 1, r=22, stroke=5)
    circle(c, x + cw / 2, y + ch / 2, 62, "#E62117", 0.95)
    draw_poly(c, [(x + cw / 2 - 20, y + ch / 2 - 30), (x + cw / 2 - 20, y + ch / 2 + 30), (x + cw / 2 + 32, y + ch / 2)], WHITE, 1)
    if label:
        fs = font("anton", 44); tw = text_w(label, fs, 2) + 44
        rect(c, x + 22, y + 22, tw, 70, AMA, 1, r=12); draw_text(c, label, x + 44, y + 74, "anton", 44, INK, 1, tracking=2)
    c.restore()

def _arrow(c, t, y, a, col):
    if a <= 0: return
    yy = y + 16 * math.sin(t * 6)
    draw_poly(c, [(W / 2 - 46, yy), (W / 2 + 46, yy), (W / 2, yy + 52)], col, a)

def _reel(c, x, y, r, ang, col, a):
    circle(c, x, y, r, col, a, stroke=6); circle(c, x, y, r * 0.3, col, a)
    for k in range(3):
        th_ = ang + k * 2 * math.pi / 3
        line(c, x + math.cos(th_) * r * 0.35, y + math.sin(th_) * r * 0.35, x + math.cos(th_) * r * 0.85, y + math.sin(th_) * r * 0.85, col, a, w=6)

def g_end_cinta(c, t, d, sh, ctx):
    """Cierre del Short 1: la cinta sigue girando, la pregunta abierta y el vídeo completo con la flecha hacia el enlace."""
    R.panel(c, t, ctx); TH = R.th(ctx)
    p = ease_out_back(prog(t, 0.0, 0.45)); a = clamp(p)
    c.save(); c.translate(W / 2, 460); c.scale(0.8 + 0.2 * p, 0.8 + 0.2 * p); c.translate(-W / 2, -460)
    rect(c, 190, 300, 700, 330, "#1E2226", a, r=26); rect(c, 190, 300, 700, 330, TH["acc"], a, r=26, stroke=6)
    rect(c, 250, 340, 580, 64, SAL, 0.92 * a, r=8)
    draw_text(c, sh.get("label", "CINTA · BÚNKER DEL PRESIDENTE"), W / 2, 384, "ovmonomd", 30, INK, a, align="center", tracking=2)
    rect(c, 330, 430, 420, 150, "#0B0C0E", a, r=60)
    _reel(c, 420, 505, 56, t * 3.0, TH["acc"], a); _reel(c, 660, 505, 56, t * 3.0, TH["acc"], a)
    c.restore()
    for j, ln in enumerate(sh.get("lines", [])):
        q = ease_out(prog(t, 0.3 + 0.12 * j, 0.6 + 0.12 * j))
        draw_text(c, ln, W / 2, 760 + j * 104, "anton", 96, TH["acc"] if j == len(sh["lines"]) - 1 else WHITE, q, align="center", tracking=2)
    _thumb_card(c, 220, 930, 640, ease_out_back(prog(t, 0.6, 1.0)), "VIDEO COMPLETO")
    st = _cue(sh, 0, 1.4); _arrow(c, t, 1475, ease_out(prog(t, st - 0.3, st)), TH["acc"])

def g_end_expediente(c, t, d, sh, ctx):
    """Cierre del Short 2: el expediente con las pistas reales; dos tachadas y dos pendientes, que están en el vídeo completo."""
    R.panel(c, t, ctx); TH = R.th(ctx)
    a = ease_out(prog(t, 0.0, 0.3))
    rect(c, 70, 280, 360, 76, TH["acc"], a, r=14); draw_text(c, "EXPEDIENTE RUSSO", 250, 334, "anton", 46, INK, a, align="center", tracking=2)
    _thumb_card(c, 70, 380, 940, ease_out_back(prog(t, 0.1, 0.55)))
    rows = sh["rows"]; y0 = 990
    for j, (txt, done) in enumerate(rows):
        cj = (sh.get("st") or [])[j] if sh.get("st") and j < len(sh["st"]) else 0.5 + 0.25 * j
        q = ease_out(prog(t, cj, cj + 0.3))
        if q <= 0: continue
        y = y0 + j * 100
        rect(c, 70, y - 64, W - 140, 86, "#05060A", 0.7 * q, r=18)
        if done:
            circle(c, 122, y - 21, 24, MAR, q); line(c, 110, y - 21, 119, y - 10, WHITE, q, w=6); line(c, 119, y - 10, 136, y - 34, WHITE, q, w=6)
            draw_text(c, txt, 170, y, "anton", 54, "#B9B4A8", q, tracking=1)
        else:
            pl = 0.6 + 0.4 * math.sin(t * 6)
            circle(c, 122, y - 21, 24, TH["acc"], q * pl, stroke=5)
            draw_text(c, txt, 170, y, "anton", 54, TH["acc"], q, tracking=1)
    st = _cue(sh, len(rows), 2.0); _arrow(c, t, 1475, ease_out(prog(t, st - 0.3, st)), TH["acc"])

for _k, _f in (("photo", g_photo), ("split", g_split), ("vs", g_vs), ("end_cinta", g_end_cinta), ("end_expediente", g_end_expediente)):
    R.GFX[_k] = _f

# ================================================================ música
def music(style, seed, marks=(), quiet=(), gain=0.8, fade=1.2):
    """Pista original del estilo dado. marks: [(id de beat, nivel 0..3)]; quiet: beats en los que manda el juego (12 %)."""
    def fn(total, beats_tl):
        SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
        en = [(0.0, marks[0][1] if marks and marks[0][0] is None else 1)] + [(st[k][0], v) for k, v in marks if k is not None]
        y = audio.compose(style, total + 1.0, energy=en, seed=seed)[:n]
        t = np.arange(n) / SR; env = np.ones(n)
        for k in quiet:
            s0, s1 = st[k]; env[(t >= s0) & (t < s1)] = 0.12
        k_ = int(0.25 * SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
        y = y * env[:, None]
        fo = int(fade * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
        return y / (np.abs(y).max() + 1e-9) * gain
    return fn

# ================================================================ ajustes comunes
STEM = f"{SCR}/sep/ru/dm/htdemucs/gn/no_vocals_dd.wav"
def video(vid, folder, title, header, icon, theme, beats, music_fn, retencion, **k):
    os.makedirs(os.path.join(ROOT, folder, "trabajo"), exist_ok=True)
    V = dict(id=vid, folder=folder, file="SHORT_FINAL", res_dir="trabajo", theme=theme, header=header, icon=icon, credit=False,
             title=title, format="Short (9:16, 1080×1920, 30 fps) · GTA 6 con su sonido", music="mystery", music_fn=music_fn,
             voice="host", beats=beats, overlay=overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6,
             size=(1080, 1920), pause_mul=1.0,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)],
                                   "sorpresa": [(0.7, 0.4), (0.8, 0.38)], "animada": [(0.6, 0.4), (0.7, 0.4)]}),
             game_audio={GN: 0.0}, game_duck_db=-16.0, game_level=-16.0, game_audio_stems={GN: (STEM, 6.0)},
             src_names={GN: "IGN · guía del búnker y el tanque de GTA 6"}, retencion=retencion,
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas",
             trans=("cut", 0.0), final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920), srt_phrases=True,
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="PORTADA.png"))
    V.update(k); return V

# ================================================================ portada (9:16)
def frame_png(T, cx, out):
    """Fotograma del recorte vertical v:GN@T@cx → PNG (para la portada)."""
    import subprocess
    if os.path.exists(out): return out
    path, loc = MZ.locate_v(GN, T, cx)[:2]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{loc:.3f}", "-i", path, "-frames:v", "1", out], check=True)
    return out

def portada(c, bg, lines, hl=(1,), sizes=None, view=None, z=1.0, fy=0.5, kicker="GTA 6", tag=None, tag_col=ROJO, lead=1.08):
    """Portada 9:16: imagen a sangre (fotograma vertical con ampliación z, o foto fija con view=(cx, cy, ancho)), degradado
    abajo, píldora «GTA 6» arriba, titular en 2-3 líneas y, si hace falta, una etiqueta inclinada (tag)."""
    img = G.load_img(bg, maxw=4000)
    if view: c.drawImageRect(img, _crop_rect(img, *view), skia.Rect.MakeWH(W, H), R.SO_HQ, skia.Paint())
    else:
        dw, dh = W * z, H * z; c.drawImageRect(img, skia.Rect.MakeXYWH((W - dw) / 2, (H - dh) * fy, dw, dh), R.SO_HQ)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, H), (0, H - 950)], [skia.Color(14, 16, 18, 250), skia.Color(14, 16, 18, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, H - 950, W, 950), g)
    rect(c, 60, 140, 300, 92, AMA, 1, r=14); draw_text(c, kicker, 210, 212, "anton", 72, ASF, 1, align="center", tracking=5)
    sizes = sizes or [150] * len(lines); y = H - 150 - sum(s * lead for s in sizes[1:])
    for j, (ln, sz) in enumerate(zip(lines, sizes)):
        draw_text(c, ln, 70, y, "anton", sz, AMA if j in hl else SAL, 1, tracking=2, stroke=sz * 0.05, stroke_color="#000000")
        if j + 1 < len(sizes): y += sizes[j + 1] * lead
    if tag:
        fs = font("anton", 64); tw = text_w(tag, fs, 3) + 70
        c.save(); c.translate(W - 70 - tw / 2, 330); c.rotate(-6)
        rect(c, -tw / 2, -58, tw, 108, tag_col, 1, r=12); rect(c, -tw / 2 + 8, -50, tw - 16, 92, WHITE, 0.9, r=8, stroke=4)
        draw_text(c, tag, 0, 24, "anton", 64, WHITE, 1, align="center", tracking=3); c.restore()
