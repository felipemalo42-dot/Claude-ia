"""Gráficos propios de «El caso Russo» (VIDEO_LARGO_12). Paleta del canal: asfalto, sal, amarillo, mar y rojo.

- photo: fotografía (real o fotograma 4K del juego) a pantalla completa con un movimiento lento entre dos encuadres,
  aros sobre detalles, rótulo de lugar y, si hace falta, una tarjeta con la traducción.
- doc: un documento del juego a la izquierda (recorte 4K) y su traducción, línea a línea, en papel a la derecha.
- code / proto / obsess: los tres códigos como pequeños juegos (fecha, orden y letras que son números).
- versus: Kennedy frente a Russo, fila a fila.
- rumba: las cuatro pruebas que encajan en una sola palabra.
- loop y sofa: esquemas de plano (estilo «blueprint») para lo que no tiene imagen. Llevan SIEMPRE el rótulo
  «ESQUEMA · RECREACIÓN GRÁFICA» dentro del propio gráfico.
- timeline, spoiler, quote2, question: cronología real, aviso de spoiler, frase destacada y pregunta final.
"""
import math, os
import numpy as np, skia
from gfx import draw_text, rect, circle, line, wrap, font, text_w, hexc
from videos import dc_render as R
from videos import gl_render as G

W, H = 1920, 1080
ASF, SAL, AMA, MAR, ROJO = "#16181B", "#F3F0E9", "#FFC72C", "#13A8A0", "#E5484D"
INK = "#0B0C10"; PAPER = "#EFE8D8"; BLUE = "#0E2433"; BLUE2 = "#1B4A63"; GRAY = "#A3A8B3"
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOTOS = os.path.join(_ROOT, "VIDEO_LARGO_12_GTA6_EL_CASO_RUSSO", "trabajo", "fotos")
SO_HQ = skia.SamplingOptions(skia.CubicResampler.Mitchell())

prog, clamp, lerp = R.prog, R.clamp, R.lerp
ease_out, ease_io, ease_out_back = R.ease_out, R.ease_io, R.ease_out_back

def img(name):
    p = name if os.path.isabs(name) else os.path.join(FOTOS, name)
    return G.load_img(p, maxw=3840)

def _st(sh, n, d, first=0.4, gap=0.9):
    st = list(sh.get("st") or [])
    while len(st) < n: st.append((st[-1] + gap) if st else first)
    return st

def _fit169(u0, v0, u1, v1, iw, ih, aspect=16 / 9):
    """Rectángulo (px de la imagen) con proporción 16:9 que contiene el encuadre pedido, centrado en él y dentro de la imagen."""
    x0, y0, x1, y1 = u0 * iw, v0 * ih, u1 * iw, v1 * ih
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0
    if w / h > aspect: h = w / aspect
    else: w = h * aspect
    w = min(w, iw); h = min(h, ih)
    if w / h > aspect: w = h * aspect
    else: h = w / aspect
    cx = min(max(cx, w / 2), iw - w / 2); cy = min(max(cy, h / 2), ih - h / 2)
    return cx - w / 2, cy - h / 2, w, h

def chip(c, txt, x, y, col=AMA, a=1.0, size=24, align="left", bg=INK):
    f = font("ovmonomd", size); w = text_w(txt, f, 2) + size * 1.6; h = size * 1.8
    x0 = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    rect(c, x0, y, w, h, bg, 0.86 * a, r=h / 2); rect(c, x0, y, w, h, col, a, r=h / 2, stroke=3)
    draw_text(c, txt, x0 + size * 0.8, y + h / 2 + size * 0.36, "ovmonomd", size, col, a, tracking=2)
    return w

def recreation_label(c, a=1.0, sub="No es una imagen del juego"):
    """Rótulo fijo de los esquemas: se ve durante todo el plano."""
    rect(c, 0, 0, W, 86, "#061019", 0.92 * a)
    rect(c, 0, 84, W, 4, AMA, a)
    draw_text(c, "ESQUEMA · RECREACIÓN GRÁFICA", 60, 58, "anton", 44, AMA, a, tracking=3)
    draw_text(c, sub, W - 60, 56, "ovmonomd", 26, SAL, 0.85 * a, align="right", tracking=1)

def paper_card(c, x, y, w, lines, a=1.0, head=None, size=40, fnt="dmserif", lh=1.32, hl=None, st=None, t=0.0, col=INK):
    """Tarjeta de papel con la traducción. lines: textos; hl: índices resaltados en amarillo. st: instante de cada línea."""
    wrapped = []
    for j, ln in enumerate(lines):
        for k, l2 in enumerate(wrap(ln, fnt, size, w - 90) or [""]): wrapped.append((j, l2, k == 0))
    hh = (110 if head else 50) + len(wrapped) * size * lh + 30
    rect(c, x + 12, y + 16, w, hh, "#000000", 0.45 * a, r=14, blur=14)
    rect(c, x, y, w, hh, PAPER, 0.97 * a, r=14)
    if head:
        rect(c, x, y, w, 70, ASF, 0.95 * a, r=14); rect(c, x, y + 50, w, 20, ASF, 0.95 * a)
        draw_text(c, head, x + 34, y + 47, "ovmonomd", 24, AMA, a, tracking=2)
    yy = y + (110 if head else 60) + size * 0.2
    for j, l2, first in wrapped:
        q = a * (ease_out(prog(t, st[j], st[j] + 0.35)) if st else 1.0)
        if hl and j in hl and q > 0:
            tw = text_w(l2, font(fnt, size)); rect(c, x + 40, yy - size * 0.95, tw + 16, size * 1.22, AMA, 0.55 * q, r=6)
        draw_text(c, l2, x + 46, yy, fnt, size, col, q)
        yy += size * lh
    return hh

# ---------------------------------------------------------------- foto a pantalla completa
def g_photo(c, t, d, sh, ctx):
    im = img(sh["img"]); iw, ih = im.width(), im.height()
    a0, a1 = sh.get("kb", ((0, 0, 1, 1), (0.04, 0.04, 0.96, 0.96)))
    k0, k1 = sh.get("kb_t", (0.0, d))
    e = ease_io(prog(t, k0, k1))
    r0 = _fit169(*a0, iw, ih); r1 = _fit169(*a1, iw, ih)
    if sh.get("lim"):   # franja vertical permitida (p. ej. sin las bandas negras ni los subtítulos del juego)
        l0, l1 = sh["lim"][0] * ih, sh["lim"][1] * ih
        def _cl(r):
            x_, y_, w_, h_ = r
            if h_ > l1 - l0: k_ = (l1 - l0) / h_; cx_ = x_ + w_ / 2; w_, h_ = w_ * k_, h_ * k_; x_ = cx_ - w_ / 2
            y_ = min(max(y_, l0), l1 - h_); x_ = min(max(x_, 0), iw - w_)
            return x_, y_, w_, h_
        r0, r1 = _cl(r0), _cl(r1)
    x, y, w, h = [lerp(p, q, e) for p, q in zip(r0, r1)]
    rect(c, 0, 0, W, H, "#000000", 1)
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.Rect.MakeWH(W, H), SO_HQ, skia.Paint())
    if sh.get("dim"): rect(c, 0, 0, W, H, "#05060A", sh["dim"])
    R.vignette(c, W, H, 0.3)
    if sh.get("spot"):   # oscurece todo menos un recuadro (la línea que importa)
        u0, v0, u1, v1 = sh["spot"]; q = ease_out(prog(t, sh.get("spot_t", 0.8), sh.get("spot_t", 0.8) + 0.5)); sc = W / w
        X0, Y0, X1, Y1 = (u0 * iw - x) * sc, (v0 * ih - y) * sc, (u1 * iw - x) * sc, (v1 * ih - y) * sc
        pth = skia.Path(); pth.addRect(skia.Rect.MakeWH(W, H)); pth.addRect(skia.Rect.MakeLTRB(X0, Y0, X1, Y1)); pth.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(pth, R.paint("#05060A", 0.97 * q))
    s = W / w; stc = list(sh.get("st") or [])
    for u0, v0, u1, v1, ton in sh.get("rings", []):
        if isinstance(ton, str): ton = stc[int(ton[1:])] if int(ton[1:]) < len(stc) else 0.5
        p = ease_out_back(prog(t, ton, ton + 0.4)) * (1 - prog(t, d - 0.15, d))
        if p <= 0: continue
        X0, Y0 = (u0 * iw - x) * s, (v0 * ih - y) * s; X1, Y1 = (u1 * iw - x) * s, (v1 * ih - y) * s
        cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2; sc = 1.25 - 0.25 * clamp(p); ww, hh = (X1 - X0) * sc, (Y1 - Y0) * sc
        rect(c, cx - ww / 2 - 4, cy - hh / 2 - 4, ww + 8, hh + 8, "#000000", 0.5 * clamp(p), r=14, stroke=10)
        rect(c, cx - ww / 2, cy - hh / 2, ww, hh, AMA, clamp(p), r=12, stroke=6)
    if sh.get("cap"):
        p = ease_out(prog(t, 0.2, 0.6)) * (1 - prog(t, d - 0.2, d)); chip(c, sh["cap"], W - 50, 120, SAL, p, size=24, align="right")
    if sh.get("trans"):
        tr = sh["trans"]; at = tr.get("at", 0.5); p = ease_out(prog(t, at, at + 0.4)) * (1 - prog(t, d - 0.15, d))
        if p > 0:
            ww = tr.get("w", 760); xx = W - ww - 70 if tr.get("side", "right") == "right" else 70
            c.save(); c.translate(0, (1 - p) * 30)
            paper_card(c, xx, tr.get("y", 170), ww, tr["lines"], p, head=tr.get("head", "TRADUCCIÓN"), size=tr.get("size", 40),
                       hl=tr.get("hl"), st=[at + 0.15 * j for j in range(len(tr["lines"]))] if not tr.get("st") else tr["st"], t=t)
            c.restore()
    if sh.get("facts"):
        st = _st(sh, len(sh["facts"]), d)
        for j, (k_, v_) in enumerate(sh["facts"]):
            p = ease_out_back(prog(t, st[j], st[j] + 0.35)) * (1 - prog(t, d - 0.15, d))
            if p <= 0: continue
            y0 = 230 + j * 170; c.save(); c.translate(90, y0); c.scale(p, p)
            rect(c, 0, 0, 900, 140, INK, 0.88, r=18); rect(c, 0, 0, 12, 140, AMA, 1, r=6)
            draw_text(c, k_, 40, 58, "ovmonomd", 26, AMA, 1, tracking=2)
            draw_text(c, v_, 40, 112, "anton", 46, SAL, 1, tracking=1); c.restore()

# ---------------------------------------------------------------- documento + traducción
def g_doc(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.25)
    im = img(sh["img"]); iw, ih = im.width(), im.height()
    u0, v0, u1, v1 = sh.get("crop", (0, 0, 1, 1)); sw, shh = (u1 - u0) * iw, (v1 - v0) * ih
    bx, by, bw, bh = 90, 130, 820, 760
    s = min(bw / sw, bh / shh) * (1.0 + 0.04 * clamp(t / max(d, 0.1))); dw, dh = sw * s, shh * s
    x, y = bx + (bw - dw) / 2, by + (bh - dh) / 2
    p = ease_out(prog(t, 0.0, 0.35))
    rect(c, x + 14, y + 18, dw, dh, "#000000", 0.5 * p, r=14, blur=16)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, dw, dh), 12, 12), True)
    pa = skia.Paint(); pa.setAlphaf(p)
    c.drawImageRect(im, skia.Rect.MakeXYWH(u0 * iw, v0 * ih, sw, shh), skia.Rect.MakeXYWH(x, y, dw, dh), SO_HQ, pa); c.restore()
    rect(c, x, y, dw, dh, SAL, 0.5 * p, r=12, stroke=3)
    if sh.get("tag"): chip(c, sh["tag"], W - 60, 84, AMA, p, size=22, align="right")
    lines = sh["lines"]; st = _st(sh, len(lines), d, first=0.5, gap=0.7)
    paper_card(c, 980, sh.get("ty", 150), 860, lines, 1.0, head=sh.get("head", "TRADUCCIÓN"), size=sh.get("size", 38),
               fnt=sh.get("font", "dmserif"), hl=sh.get("hl"), st=st, t=t)

# ---------------------------------------------------------------- código 1: casillas
def g_code(c, t, d, sh, ctx):
    """st (cues) = [pausa, empieza la cuenta, termina la cuenta, revelado de cada grupo...]."""
    R.panel(c, t, ctx, dark=0.1)
    p = ease_out(prog(t, 0.0, 0.35))
    draw_text(c, sh.get("title", "CÓDIGO"), W / 2, 200, "anton", 92, AMA, p, align="center", tracking=4)
    if sh.get("clue"): draw_text(c, sh["clue"], W / 2, 262, "intersb", 36, SAL, 0.85 * p, align="center")
    digits = sh.get("digits", ""); groups = sh.get("groups", [len(digits)]); labels = sh.get("labels", [])
    stc = list(sh.get("st") or []); pa = stc[0] if stc else None; cnt = (stc[1], stc[2]) if len(stc) > 2 else None
    st = stc[3:] if len(stc) > 3 else [d + 1] * len(groups)
    bw, gap, ggap = 150, 22, 70; n = sum(groups)
    total = n * bw + (n - len(groups)) * gap + (len(groups) - 1) * ggap; x = W / 2 - total / 2; y = 380; k = 0
    for gi, g in enumerate(groups):
        gx0 = x; rv = st[gi] if gi < len(st) else d + 1
        for j in range(g):
            q = ease_out_back(prog(t, 0.15 + 0.06 * k, 0.5 + 0.06 * k))
            c.save(); c.translate(x + bw / 2, y + 100); c.scale(q, q); c.translate(-(x + bw / 2), -(y + 100))
            on = t >= rv
            rect(c, x, y, bw, 200, INK, 0.92, r=18); rect(c, x, y, bw, 200, AMA if on else MAR, 0.9, r=18, stroke=5)
            if on and k < len(digits):
                r_ = ease_out_back(prog(t, rv + 0.07 * j, rv + 0.07 * j + 0.3))
                draw_text(c, digits[k], x + bw / 2, y + 100 + 52 * r_, "techmono", 150 * r_, AMA, clamp(r_), align="center")
            c.restore(); x += bw + (gap if j < g - 1 else 0); k += 1
        if gi < len(labels):
            q = ease_out(prog(t, 0.6 + 0.1 * gi, 1.0 + 0.1 * gi))
            draw_text(c, labels[gi], (gx0 + x) / 2, y + 262, "ovmonomd", 30, SAL, q, align="center", tracking=4)
        x += ggap
    if pa is not None:
        q = ease_out(prog(t, pa, pa + 0.4)) * (1 - prog(t, st[0] - 0.3, st[0]) if st else 1)
        if q > 0:
            rect(c, W / 2 - 420, 760, 840, 100, ROJO, 0.92 * q, r=50)
            draw_text(c, "PAUSA SI QUIERES PENSARLO", W / 2, 826, "anton", 54, SAL, q, align="center", tracking=3)
    if cnt and cnt[0] <= t < cnt[1] + 0.3:
        c0, c1 = cnt; c1 = max(c1, c0 + 0.6); fr = clamp((t - c0) / (c1 - c0))
        n_ = max(1, 3 - int(fr * 3)); cx, cy = W - 200, 860
        circle(c, cx, cy, 60, INK, 0.9); circle(c, cx, cy, 60, AMA, 0.35, stroke=6)
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(cx - 60, cy - 60, 120, 120), -90, 360 * (1 - fr))
        c.drawPath(pth, R.paint(AMA, 1, stroke=6)); draw_text(c, str(n_), cx, cy + 26, "anton", 72, AMA, 1, align="center")

# ---------------------------------------------------------------- código 2: el orden del protocolo
def g_proto(c, t, d, sh, ctx):
    """st (cues) = [aparece el protocolo, pausa, se reordenan las cifras, resultado]."""
    R.panel(c, t, ctx, dark=0.1)
    p = ease_out(prog(t, 0.0, 0.35))
    draw_text(c, "CÓDIGO 2 · LA CAJA FUERTE", W / 2, 190, "anton", 88, AMA, p, align="center", tracking=4)
    digs = sh.get("digits", "5297"); order = sh.get("order", [2, 3, 4, 1])
    st = _st(sh, 4, d, first=0.8, gap=1.6)
    bw, gap = 190, 40; total = 4 * bw + 3 * gap; x0 = W / 2 - total / 2; y = 300
    mv = ease_io(prog(t, st[2], st[2] + 1.0)); done = t >= st[3] - 0.05
    for i, ch in enumerate(digs):
        tgt = order.index(i + 1)
        x = lerp(x0 + i * (bw + gap), x0 + tgt * (bw + gap), mv); yy = y - 110 * math.sin(math.pi * mv) * (1 if i % 2 else -0.6)
        q = ease_out_back(prog(t, 0.2 + 0.08 * i, 0.55 + 0.08 * i))
        rect(c, x, yy, bw, 230, INK, 0.92 * q, r=20); rect(c, x, yy, bw, 230, AMA if done else MAR, q, r=20, stroke=6)
        draw_text(c, ch, x + bw / 2, yy + 165, "techmono", 170, AMA if done else SAL, q, align="center")
        draw_text(c, f"{i + 1}.ª", x0 + i * (bw + gap) + bw / 2, y + 285, "ovmonomd", 30, GRAY, (1 - mv) * q, align="center", tracking=2)
    q = ease_out(prog(t, st[0], st[0] + 0.4))
    if q > 0:
        rect(c, W / 2 - 520, 620, 1040, 110, INK, 0.9 * q, r=55); rect(c, W / 2 - 520, 620, 1040, 110, AMA, q, r=55, stroke=4)
        draw_text(c, "PROTOCOLO #2  →  2.ª · 3.ª · 4.ª · 1.ª", W / 2, 695, "anton", 56, SAL, q, align="center", tracking=3)
    q = ease_out(prog(t, st[1], st[1] + 0.4)) * (1 - prog(t, st[2] - 0.3, st[2]))
    if q > 0:
        rect(c, W / 2 - 420, 770, 840, 96, ROJO, 0.92 * q, r=48)
        draw_text(c, "PAUSA SI QUIERES PENSARLO", W / 2, 834, "anton", 52, SAL, q, align="center", tracking=3)
    q = ease_out_back(prog(t, st[3], st[3] + 0.4))
    if q > 0: draw_text(c, "= " + "".join(digs[k - 1] for k in order), W / 2, 860, "anton", 96 * (0.7 + 0.3 * clamp(q)), AMA, clamp(q), align="center", tracking=8)

# ---------------------------------------------------------------- código 3: OBSESS → 085355
SEG = {"0": "abcdef", "8": "abcdefg", "5": "afgcd", "3": "abgcd"}
def seven(c, ch, x, y, s, col, a):
    """Cifra de siete segmentos (como en una calculadora o un despertador)."""
    L, T = 0.62 * s, 0.13 * s; segs = SEG.get(ch, "")
    pos = {"a": (0, 0, L, T), "g": (0, L, L, T), "d": (0, 2 * L, L, T), "f": (-T, 0, T, L), "b": (L, 0, T, L), "e": (-T, L, T, L), "c": (L, L, T, L)}
    for k, (dx, dy, w, h) in pos.items():
        on = k in segs
        rect(c, x + dx, y + dy, w + (T if k in "agd" else 0), h + (T if k in "fbec" else 0), col if on else "#2A2F37", a * (1 if on else 0.5), r=T / 2)

def g_obsess(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.1)
    p = ease_out(prog(t, 0.0, 0.35))
    draw_text(c, "CÓDIGO 3 · LA ESCOTILLA", W / 2, 190, "anton", 88, AMA, p, align="center", tracking=4)
    word, digs = "OBSESS", "085355"
    st = list(sh.get("st") or [])
    # st: instantes en que se transforman la O, la B, las S y la E (cada letra repetida cambia a la vez que su primera aparición)
    when = {"O": st[0] if len(st) > 0 else 1.0, "B": st[1] if len(st) > 1 else 1.8, "S": st[2] if len(st) > 2 else 2.6, "E": st[3] if len(st) > 3 else 3.4}
    if sh.get("all") is not None: when = {k: min(v, sh["all"]) for k, v in when.items()}
    bw = 220; gap = 30; total = 6 * bw + 5 * gap; x0 = W / 2 - total / 2; y = 360
    for i, (ch, dg) in enumerate(zip(word, digs)):
        x = x0 + i * (bw + gap); q = ease_out_back(prog(t, 0.15 + 0.06 * i, 0.5 + 0.06 * i))
        m = ease_io(prog(t, when[ch], when[ch] + 0.45))
        rect(c, x, y, bw, 320, INK, 0.92 * q, r=20); rect(c, x, y, bw, 320, AMA if m > 0.5 else MAR, q, r=20, stroke=5)
        if m < 1: draw_text(c, ch, x + bw / 2, y + 240, "anton", 230, SAL, q * (1 - m), align="center")
        if m > 0: seven(c, dg, x + bw / 2 - 0.31 * 210, y + 50, 210, AMA, q * m)
    for j, (a_, b_) in enumerate([("O", "0"), ("B", "8"), ("S", "5"), ("E", "3")]):
        q = ease_out(prog(t, when[a_] + 0.2, when[a_] + 0.6))
        draw_text(c, f"{a_} → {b_}", W / 2 - 540 + j * 360, 790, "anton", 70, SAL, q, align="center", tracking=3)
    if sh.get("note"):
        draw_text(c, sh["note"], W / 2, 880, "intersb", 34, GRAY, ease_out(prog(t, 0.5, 0.9)), align="center")

# ---------------------------------------------------------------- Kennedy frente a Russo
def _portrait(c, path, crop, x, y, w, h, a):
    im = img(path); iw, ih = im.width(), im.height(); u0, v0, u1, v1 = crop
    rx, ry, rw, rh = _fit169(u0, v0, u1, v1, iw, ih, aspect=w / h)
    rect(c, x + 10, y + 14, w, h, "#000000", 0.5 * a, r=16, blur=12)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 16, 16), True)
    pa = skia.Paint(); pa.setAlphaf(a); c.drawImageRect(im, skia.Rect.MakeXYWH(rx, ry, rw, rh), skia.Rect.MakeXYWH(x, y, w, h), SO_HQ, pa); c.restore()

def g_versus(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.15)
    rows = sh["rows"]; ev = sh["ev"]; st = _st(sh, len(ev), d, first=0.6, gap=1.2)
    tL = {}; tR = {}; tb = d + 1; tRfirst = d + 1
    for (row, side), tt in zip(ev, st):
        if side == "L": tL[row] = tt
        elif side == "R": tR[row] = tt; tRfirst = min(tRfirst, tt)
        elif side == "LR": tL[row] = tt; tR[row] = tt; tRfirst = min(tRfirst, tt)
        else: tb = tt
    pL = ease_out(prog(t, 0.0, 0.4)); pR = ease_out(prog(t, tRfirst - 0.3, tRfirst + 0.1))
    _portrait(c, sh["imgL"], sh.get("cropL", (0.2, 0.05, 0.8, 0.6)), 150, 130, 300, 360, pL)
    _portrait(c, sh["imgR"], sh.get("cropR", (0, 0, 1, 1)), W - 450, 130, 300, 360, pR)
    draw_text(c, sh.get("nameL", "JOHN F. KENNEDY"), 300, 550, "anton", 50, SAL, pL, align="center", tracking=2)
    draw_text(c, sh.get("tagL", "HISTORIA REAL"), 300, 592, "ovmonomd", 24, MAR, pL, align="center", tracking=3)
    draw_text(c, sh.get("nameR", "JOE S. RUSSO"), W - 300, 550, "anton", 50, SAL, pR, align="center", tracking=2)
    draw_text(c, sh.get("tagR", "GTA 6"), W - 300, 592, "ovmonomd", 24, AMA, pR, align="center", tracking=3)
    for j, (k_, a_, b_) in enumerate(rows):
        y = 200 + j * 160; q = ease_out(prog(t, tL.get(j, d + 1), tL.get(j, d + 1) + 0.4))
        if q <= 0: continue
        draw_text(c, k_, W / 2, y - 18, "ovmonomd", 24, GRAY, q, align="center", tracking=4)
        rect(c, 540, y, 840, 96, INK, 0.88 * q, r=14)
        draw_text(c, a_, 735, y + 64, "anton", 46 if len(a_) < 12 else 32, SAL, q, align="center", tracking=1)
        qr = ease_out(prog(t, tR.get(j, d + 1), tR.get(j, d + 1) + 0.35))
        draw_text(c, b_, 1185, y + 64, "anton", 46 if len(b_) < 12 else 32, AMA, qr, align="center", tracking=1)
        if qr > 0:
            same = a_ == b_; col = MAR if same else ROJO
            circle(c, W / 2, y + 48, 30, col, qr); draw_text(c, "=" if same else "+2", W / 2, y + 62, "anton", 36 if same else 30, INK, qr, align="center")
    q = ease_out_back(prog(t, tb, tb + 0.4))
    if q > 0:
        c.save(); c.translate(W / 2, 760 if len(rows) > 2 else 700); c.scale(q, q)
        rect(c, -450, -50, 900, 100, ROJO, 0.95, r=50); draw_text(c, sh.get("badge", "LOS MISMOS MESES, DOS AÑOS DESPUÉS"), 0, 18, "anton", 46, SAL, 1, align="center", tracking=2)
        c.restore()

# ---------------------------------------------------------------- el clic de la rumba
RUMBA_CARDS = [("juego_memo2.jpg", (0.0, 0.53, 0.27, 0.63), "EL MEMORANDO", "Banda de rumba junto a la piscina del hotel"),
               ("juego_rumba_doc.jpg", (0.0, 0.0, 1.0, 0.62), "LA CARPETA", "«Proyecto Rumba»: el plan de la agencia"),
               ("juego_tablero.jpg", (0.75, 0.10, 0.91, 0.45), "EL CARTEL", "El sospechoso, buscado por tocar rumba"),
               ("juego_tablero.jpg", (0.14, 0.29, 0.31, 0.45), "EL RECORTE", "El cadáver, junto a una piscina")]
def g_rumba(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.2)
    st = _st(sh, 5, d, first=0.5, gap=1.4)   # cuatro tarjetas + unión
    join = ease_io(prog(t, st[4], st[4] + 0.9))
    pos0 = [(140, 130), (W - 140 - 700, 130), (140, 560), (W - 140 - 700, 560)]
    pos1 = [(250, 110), (W - 250 - 700, 110), (250, 600), (W - 250 - 700, 600)]
    for j, ((path, crop, head, txt), p0, p1) in enumerate(zip(RUMBA_CARDS, pos0, pos1)):
        q = ease_out_back(prog(t, st[j], st[j] + 0.4))
        if q <= 0: continue
        x, y = lerp(p0[0], p1[0], join), lerp(p0[1], p1[1], join)
        c.save(); c.translate(x + 350, y + 130); c.scale(q, q); c.rotate((-2 if j % 2 else 2) * (1 - join)); c.translate(-(x + 350), -(y + 130))
        rect(c, x + 10, y + 14, 700, 260, "#000000", 0.5, r=18, blur=12); rect(c, x, y, 700, 260, INK, 0.95, r=18)
        _portrait(c, path, crop, x + 20, y + 20, 280, 220, 1.0)
        draw_text(c, head, x + 330, y + 70, "ovmonomd", 24, AMA, 1, tracking=3)
        for k, ln in enumerate(wrap(txt, "anton", 40, 350)): draw_text(c, ln, x + 330, y + 130 + k * 50, "anton", 40, SAL, 1, tracking=1)
        rect(c, x, y, 700, 260, ROJO if join > 0.5 else MAR, 0.9, r=18, stroke=4); c.restore()
    if join > 0:
        for (px, py) in pos1:
            cx, cy = px + 350, py + 130
            line(c, cx, cy, lerp(cx, W / 2, join), lerp(cy, 485, join), ROJO, 0.8 * join, w=6)
        q = ease_out_back(prog(t, st[4] + 0.5, st[4] + 1.0))
        c.save(); c.translate(W / 2, 485); c.scale(q, q)
        rect(c, -330, -95, 660, 190, ROJO, 1, r=26); draw_text(c, "RUMBA", 0, 56, "anton", 150, SAL, 1, align="center", tracking=10)
        c.restore()

# ---------------------------------------------------------------- esquema: la silla y el bucle
def _blueprint(c, t):
    rect(c, 0, 0, W, H, BLUE, 1)
    for x in range(0, W, 60): line(c, x, 0, x, H, "#FFFFFF", 0.05 if x % 300 else 0.11, w=1)
    for y in range(0, H, 60): line(c, 0, y, W, y, "#FFFFFF", 0.05 if y % 300 else 0.11, w=1)

def _spiral(c, cx, cy, r, t, a):
    pth = skia.Path(); n = 220
    for i in range(n):
        th = i / n * 6 * math.pi + t * 3; rr = r * i / n
        x, y = cx + rr * math.cos(th), cy + rr * math.sin(th)
        (pth.moveTo if i == 0 else pth.lineTo)(x, y)
    c.drawPath(pth, R.paint(SAL, a, stroke=5))

def g_loop(c, t, d, sh, ctx):
    """Esquema del final (según las guías). st = [espiral, oficina que se repite, acertijos, pistola y pasillo, el presidente]."""
    _blueprint(c, t)
    st = _st(sh, 5, d, first=0.5, gap=1.6)
    # 1 · la tele con la espiral
    q = ease_out(prog(t, st[0], st[0] + 0.4))
    if q > 0:
        rect(c, 120, 330, 300, 230, "#061019", q, r=18); rect(c, 120, 330, 300, 230, SAL, q, r=18, stroke=4)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(130, 340, 280, 210)); _spiral(c, 270, 445, 100, t, q); c.restore()
        line(c, 230, 560, 200, 620, SAL, q, w=4); line(c, 310, 560, 340, 620, SAL, q, w=4)
        chip(c, "1 · LA ESPIRAL", 270, 650, AMA, q, size=22, align="center")
    # 2 · la oficina que se repite (planta)
    q2 = ease_out(prog(t, st[1], st[1] + 0.5))
    ox, oy, ow, oh = 600, 300, 620, 440
    if q2 > 0:
        line(c, 440, 445, 580, 445, AMA, q2, w=5); line(c, 560, 430, 580, 445, AMA, q2, w=5); line(c, 560, 460, 580, 445, AMA, q2, w=5)
        rect(c, ox, oy, ow, oh, SAL, q2, r=4, stroke=5)
        rect(c, ox + 110, oy + 290, 400, 70, SAL, 0.8 * q2, r=10, stroke=4)
        draw_text(c, "MOSTRADOR", ox + 310, oy + 336, "ovmonomd", 22, SAL, 0.8 * q2, align="center", tracking=2)
        rect(c, ox + ow - 8, oy + 150, 16, 110, AMA, q2)
        draw_text(c, "PUERTA", ox + ow + 24, oy + 214, "ovmonomd", 22, AMA, q2, tracking=2)
        e = prog(t, st[1] + 0.4, st[1] + 1.6)
        pth = skia.Path(); pth.moveTo(ox + ow + 10, oy + 205); pth.cubicTo(ox + ow + 200, oy + 205, ox + ow + 200, oy - 110, ox + ow / 2, oy - 110)
        pth.cubicTo(ox - 110, oy - 110, ox - 110, oy + 205, ox + 20, oy + 205)
        meas = skia.PathMeasure(pth, False); L = meas.getLength(); seg = skia.Path(); meas.getSegment(0, L * e, seg, True)
        c.drawPath(seg, R.paint(AMA, q2, stroke=6))
        draw_text(c, "SE REPITE", ox + ow / 2, oy - 128, "anton", 44, AMA, q2 * clamp(e * 2), align="center", tracking=4)
        chip(c, "2 · UNA OFICINA BLANCA", ox + ow / 2, oy + oh + 24, AMA, q2, size=22, align="center")
    # 3 · acertijos
    q3 = ease_out(prog(t, st[2], st[2] + 0.4))
    if q3 > 0:
        for k in range(3):
            cx, cy = ox + 130 + k * 180, oy + 150
            circle(c, cx, cy, 44, "#061019", q3); circle(c, cx, cy, 44, MAR, q3, stroke=4)
            draw_text(c, "?", cx, cy + 22, "anton", 60, MAR, q3, align="center")
        chip(c, "3 · ACERTIJOS", ox + 310, oy + 40, MAR, q3, size=20, align="center")
    # 4 · pistola y pasillo
    q4 = ease_out(prog(t, st[3], st[3] + 0.5)); px, py = 1400, 230
    if q4 > 0:
        line(c, px, py, px + 180, py + 160, SAL, q4, w=4); line(c, px + 430, py, px + 250, py + 160, SAL, q4, w=4)
        line(c, px, py + 420, px + 180, py + 260, SAL, q4, w=4); line(c, px + 430, py + 420, px + 250, py + 260, SAL, q4, w=4)
        rect(c, px + 180, py + 160, 70, 100, SAL, q4, stroke=3)
        gp = skia.Path(); gx, gy = 1530, 700
        gp.moveTo(gx, gy); gp.lineTo(gx + 170, gy); gp.lineTo(gx + 170, gy + 34); gp.lineTo(gx + 70, gy + 34); gp.lineTo(gx + 56, gy + 100)
        gp.lineTo(gx + 14, gy + 100); gp.lineTo(gx + 26, gy + 34); gp.lineTo(gx, gy + 34); gp.close()
        c.drawPath(gp, R.paint(SAL, q4, stroke=4))
        chip(c, "4 · UNA PISTOLA, UN PASILLO", px + 215, 830, AMA, q4, size=22, align="center")
    # 5 · al fondo, el presidente
    q5 = ease_out(prog(t, st[4], st[4] + 0.6))
    if q5 > 0:
        cx, cy = px + 215, py + 205
        circle(c, cx, cy - 26, 12, ROJO, q5); rect(c, cx - 16, cy - 12, 32, 40, ROJO, q5, r=8)
        draw_text(c, "EL PRESIDENTE", cx, py - 24, "anton", 34, ROJO, q5, align="center", tracking=2)
    recreation_label(c, 1.0, sh.get("sub", "Según las guías · no es una imagen del juego"))

# ---------------------------------------------------------------- dos imágenes enfrentadas (juego / realidad)
def _pane(c, path, box, x, y, w, h, a):
    im = img(path); iw, ih = im.width(), im.height()
    rx, ry, rw, rh = _fit169(*box, iw, ih, aspect=w / h)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h)); pa = skia.Paint(); pa.setAlphaf(a)
    c.drawImageRect(im, skia.Rect.MakeXYWH(rx, ry, rw, rh), skia.Rect.MakeXYWH(x, y, w, h), SO_HQ, pa); c.restore()
    return rx, ry, rw / w

def g_split(c, t, d, sh, ctx):
    """Izquierda y derecha: dos imágenes con su rótulo y un aro sobre el detalle que las une. L/R = dict(img, box, ring, tag, col)."""
    rect(c, 0, 0, W, H, "#000000", 1)
    st = _st(sh, 2, d, first=0.4, gap=1.0)
    for k, side in enumerate(("L", "R")):
        cfg = sh[side]; x0 = 0 if side == "L" else W / 2 + 6; w = W / 2 - 6
        z = 1.0 + 0.04 * clamp(t / max(d, 0.1)); a = ease_out(prog(t, 0.1 * k, 0.1 * k + 0.4))
        bx = cfg["box"]; cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2; hw, hh = (bx[2] - bx[0]) / 2 / z, (bx[3] - bx[1]) / 2 / z
        box = (cx - hw, cy - hh, cx + hw, cy + hh)
        rx, ry, s = _pane(c, cfg["img"], box, x0, 0, w, H, a)
        im = img(cfg["img"]); iw, ih = im.width(), im.height()
        if cfg.get("ring"):
            u0, v0, u1, v1 = cfg["ring"]; q = ease_out_back(prog(t, st[k], st[k] + 0.4))
            if q > 0:
                X0, Y0 = x0 + (u0 * iw - rx) / s, (v0 * ih - ry) / s; X1, Y1 = x0 + (u1 * iw - rx) / s, (v1 * ih - ry) / s
                rect(c, X0 - 4, Y0 - 4, X1 - X0 + 8, Y1 - Y0 + 8, "#000000", 0.5 * clamp(q), r=14, stroke=10)
                rect(c, X0, Y0, X1 - X0, Y1 - Y0, AMA, clamp(q), r=12, stroke=6)
        chip(c, cfg["tag"], x0 + w / 2, 170, cfg.get("col", AMA), a, size=26, align="center")
    rect(c, W / 2 - 6, 0, 12, H, INK, 1)

# ---------------------------------------------------------------- ficha de datos reales
def g_facts(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.2)
    if sh.get("img"):
        im = img(sh["img"]); iw, ih = im.width(), im.height(); x, y, w, h = _fit169(*sh.get("crop", (0, 0, 1, 1)), iw, ih)
        bg = skia.Paint(); bg.setImageFilter(skia.ImageFilters.Blur(26, 26))
        c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.Rect.MakeXYWH(-60, -40, W + 120, H + 80), SO_HQ, bg)
        rect(c, 0, 0, W, H, "#05060A", 0.7)
    p = ease_out(prog(t, 0.05, 0.4))
    draw_text(c, sh.get("kicker", "HISTORIA REAL"), 120, 190, "ovmonomd", 30, MAR, p, tracking=4)
    draw_text(c, sh["title"], 116, 290, "anton", 96, SAL, p, tracking=2)
    st = _st(sh, len(sh["facts"]), d, first=0.8, gap=1.0)
    for j, (k_, v_) in enumerate(sh["facts"]):
        q = ease_out_back(prog(t, st[j], st[j] + 0.35))
        if q <= 0: continue
        y0 = 360 + j * 125; c.save(); c.translate(120, y0); c.scale(clamp(q, 0, 1.2), clamp(q, 0, 1.2))
        rect(c, 0, 0, 1280, 105, INK, 0.88, r=16); rect(c, 0, 0, 12, 105, AMA, 1, r=6)
        draw_text(c, k_, 40, 66, "anton", 50, AMA, 1, tracking=2)
        draw_text(c, v_, 40 + max(220, text_w(k_, font("anton", 50), 2) + 40), 64, "intersb", 40, SAL, 1)
        c.restore()

# ---------------------------------------------------------------- esquema: el expediente junto a José
def g_sofa(c, t, d, sh, ctx):
    _blueprint(c, t)
    st = _st(sh, 2, d, first=1.0, gap=2.0)
    z = 1.0 + 0.06 * clamp(t / max(d, 0.1)); c.save(); c.translate(W / 2, H / 2 + 40); c.scale(z, z); c.translate(-W / 2, -(H / 2 + 40))
    sx, sy = 520, 470
    rect(c, sx, sy, 880, 230, SAL, 1, r=40, stroke=5)                 # sofá
    rect(c, sx - 60, sy + 40, 90, 230, SAL, 1, r=30, stroke=5); rect(c, sx + 850, sy + 40, 90, 230, SAL, 1, r=30, stroke=5)
    rect(c, sx + 30, sy + 150, 820, 120, SAL, 1, r=24, stroke=5)
    circle(c, sx + 150, sy + 120, 48, SAL, 1, stroke=5)                 # José, dormido
    rect(c, sx + 200, sy + 90, 520, 80, SAL, 1, r=36, stroke=5)
    for k in range(3):
        a = 0.5 + 0.5 * math.sin(t * 2 - k)
        draw_text(c, "z", sx + 230 + k * 40, sy + 40 - k * 36, "anton", 40 + k * 10, SAL, 0.4 + 0.5 * a)
    q = ease_out(prog(t, st[0], st[0] + 0.9))
    fx, fy = lerp(sx + 1100, sx + 760, q), lerp(sy - 260, sy + 40, q)
    if t >= st[0] - 0.01:
        rect(c, fx, fy, 220, 150, AMA, 1, r=10); rect(c, fx, fy - 26, 90, 30, AMA, 1, r=8)
        draw_text(c, "EXPEDIENTE", fx + 110, fy + 86, "anton", 30, INK, 1, align="center", tracking=2)
    c.restore()
    q2 = ease_out(prog(t, st[1], st[1] + 0.5))
    if q2 > 0: chip(c, "JOSÉ, DORMIDO · EL EXPEDIENTE, A SU LADO", W / 2, 810, AMA, q2, size=26, align="center")
    recreation_label(c, 1.0, "Según las guías · no es una imagen del juego")

# ---------------------------------------------------------------- cronología real
def g_timeline(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.2)
    p = ease_out(prog(t, 0, 0.35))
    draw_text(c, sh.get("title", "MKULTRA · HISTORIA REAL"), W / 2, 180, "anton", 84, MAR, p, align="center", tracking=4)
    items = sh["items"]; st = list(sh.get("st") or [])
    st = [0.5 + 0.2 * k for k in range(len(items) - len(st))] + st
    y0 = 560; x0, x1 = 170, W - 170; line(c, x0, y0, x0 + (x1 - x0) * p, y0, SAL, 0.6, w=4)
    yrs = [int(it[0]) for it in items]; a, b = min(yrs) - 1, max(yrs) + 1
    for j, (yr, txt) in enumerate(items):
        q = ease_out_back(prog(t, st[j], st[j] + 0.4))
        if q <= 0: continue
        x = x0 + (j + 0.5) / len(items) * (x1 - x0); up = j % 2 == 0
        col = AMA if sh.get("hl") == j else SAL
        circle(c, x, y0, 16 * q, col, 1); line(c, x, y0, x, y0 + (-90 if up else 90) * q, col, 0.8, w=3)
        draw_text(c, str(yr), x, y0 + (-120 if up else 150), "anton", 64, col, clamp(q), align="center", tracking=2)
        for k, ln in enumerate(wrap(txt, "intersb", 32, 340)):
            draw_text(c, ln, x, y0 + (-120 - 70 - 40 * (len(wrap(txt, "intersb", 32, 340)) - 1 - k) if up else 200 + 40 * k), "intersb", 32, SAL, clamp(q) * 0.92, align="center")

# ---------------------------------------------------------------- aviso de spoiler
def g_spoiler(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.25)
    p = ease_out(prog(t, 0.05, 0.4)); q = ease_out_back(prog(t, 0.2, 0.6))
    c.save(); c.translate(W / 2, 380); c.scale(q, q)
    rect(c, -360, -100, 720, 200, ROJO, 1, r=28); draw_text(c, "SPOILER", 0, 58, "anton", 140, SAL, 1, align="center", tracking=8); c.restore()
    draw_text(c, "EL FINAL DE LA MISIÓN", W / 2, 590, "anton", 86, SAL, p, align="center", tracking=4)
    draw_text(c, "Si prefieres descubrirlo tú, salta al capítulo 11 · «Candidatos de verdad»", W / 2, 680, "intersb", 40, GRAY, p, align="center")

# ---------------------------------------------------------------- frase destacada sobre una foto o el fondo
def g_quote2(c, t, d, sh, ctx):
    if sh.get("img"):
        im = img(sh["img"]); iw, ih = im.width(), im.height(); x, y, w, h = _fit169(*sh.get("crop", (0, 0, 1, 1)), iw, ih)
        bg = skia.Paint(); bg.setImageFilter(skia.ImageFilters.Blur(22, 22))
        c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.Rect.MakeXYWH(-60, -40, W + 120, H + 80), SO_HQ, bg)
        rect(c, 0, 0, W, H, "#05060A", 0.6)
    else: R.panel(c, t, ctx, dark=0.2)
    p = ease_out(prog(t, 0.05, 0.45))
    c.save(); c.translate(0, (1 - p) * 30)
    lines = wrap(sh["q"], "dmserif", 76, W - 520); hh = 120 + 92 * len(lines); y0 = H / 2 - hh / 2 - 30
    draw_text(c, "«", 210, y0 + 150, "dmserif", 220, sh.get("col", AMA), p)
    for j, ln in enumerate(lines): draw_text(c, ln, 330, y0 + 100 + j * 92, "dmserif", 76, SAL, p)
    draw_text(c, sh.get("who", ""), 334, y0 + hh + 10, "ovmonomd", 28, sh.get("col", AMA), p, tracking=2)
    c.restore()
    if sh.get("sub"):
        q = ease_out(prog(t, sh.get("sub_at", 1.2), sh.get("sub_at", 1.2) + 0.4)); draw_text(c, sh["sub"], W / 2, 850, "intersb", 40, GRAY, q, align="center")

def g_pool(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.15)
    p = ease_out_back(prog(t, 0.1, 0.5))
    c.save(); c.translate(W / 2, 400); c.scale(p, p)
    draw_text(c, "POOL", 0, 70, "anton", 230, AMA, 1, align="center", tracking=12); c.restore()
    st = _st(sh, 2, d, first=0.9, gap=1.0)
    for j, (txt, x) in enumerate([("BILLAR", W / 2 - 330), ("PISCINA", W / 2 + 330)]):
        q = ease_out_back(prog(t, st[j], st[j] + 0.4))
        if q <= 0: continue
        c.save(); c.translate(x, 720); c.scale(q, q)
        rect(c, -260, -80, 520, 160, INK, 0.92, r=24); rect(c, -260, -80, 520, 160, MAR if j else SAL, 1, r=24, stroke=5)
        draw_text(c, txt, 0, 34, "anton", 96, MAR if j else SAL, 1, align="center", tracking=4); c.restore()
    draw_text(c, "en inglés", W / 2, 560, "ovmonomd", 30, GRAY, ease_out(prog(t, 0.6, 1.0)), align="center", tracking=3)

def g_question(c, t, d, sh, ctx):
    im = img(sh["img"]); iw, ih = im.width(), im.height(); x, y, w, h = _fit169(*sh.get("crop", (0, 0, 1, 1)), iw, ih)
    z = 1.0 + 0.04 * clamp(t / max(d, 0.1)); c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.Rect.MakeWH(W, H), SO_HQ, skia.Paint()); c.restore()
    rect(c, 0, 0, W, H, "#05060A", 0.55)
    p = ease_out(prog(t, 0.3, 0.8))
    for j, ln in enumerate(sh["lines"]):
        draw_text(c, ln, W / 2, 400 + j * 120, "anton", 104, AMA if j == len(sh["lines"]) - 1 else SAL, p, align="center", tracking=2)

GFX = {k[2:]: v for k, v in list(globals().items()) if k.startswith("g_")}
