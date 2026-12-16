"""SHORT_PROMOCIONAL_03 — «Esta palabra abre un búnker secreto en GTA 6» (9:16). Short único: un acertijo resuelto.

Lleva al vídeo largo «¿Quién mató al presidente de GTA 6? El caso Russo» (VIDEO_LARGO_12) con UNA microhistoria completa:
- inicio: detrás de una foto guardada en la caja fuerte del presidente asesinado hay una sola palabra, «OBSESS»;
- cambio: no es una palabra. Está escrita con trazos rectos, como en una calculadora: O = 0, B = 8, S = 5 y la E, al
  revés, 3 → 085355;
- recompensa: ese número se marca en el teclado atornillado a un árbol (la pantalla del juego muestra las seis cifras), se
  baja a un sitio negro de la IAA y en el hangar hay un tanque;
- puente: abajo quedó una carpeta que apunta a quién mató al presidente; la traducimos en el vídeo largo (Vídeo relacionado).
No cuenta los otros dos códigos, el contenido de la carpeta, la espiral ni el final.

Distinto de los dos Shorts anteriores del caso: rp1 cuenta una escena (la Oficina Oval y la cinta) y rp2 compara pruebas
(Russo y Kennedy); este resuelve un acertijo con el espectador.

Material:
- recortes verticales 4K del original (GN3y7scpMYw): caja fuerte, foto, teclado del árbol, escalera, sitio negro, sala de
  control, carpeta, hangar y tanque (ventanas en rpv_windows.json);
- el fotograma del dorso de la foto (trabajo/fotos/juego_obsess.jpg) como fondo del gráfico de la calculadora;
- gráficos propios: la marca de la palabra, la calculadora de siete segmentos (con su aspecto de gráfico del canal, no de
  captura del juego) y la tarjeta del vídeo relacionado.
Sonido: dos músicas originales («mystery» al principio y en el puente, «tension» en el acertijo y la recompensa), el juego
sin voces (Demucs) con todo su volumen en el tecleo y en el tanque, pitidos sincronizados con cada cifra que aparece en la
pantalla del teclado del juego.
"""
import math
import numpy as np, skia
import audio
import components as K
from gfx import *
from videos import ds_render as R
from videos import dc_render as D
from videos import gl_render as G
from videos.rp import S, Vc, Gx, GN, ROOT, LONG, video, foto
from videos import rp
import mezzanine as MZ

W, H = R.W, R.H
INK, WHITE = R.INK, R.WHITE
ASF, SAL, AMA, MAR, ROJO = rp.ASF, rp.SAL, rp.AMA, rp.MAR, rp.ROJO

# Cortes del original entre 247 y 386 s (detección de escena con umbral bajo, revisados a ojo; el sitio negro es muy oscuro)
D.MANUAL_CUTS[GN] = sorted(set(D.MANUAL_CUTS.get(GN, []) + [255.9, 260.5, 264.04, 277.55, 284.66, 288.56, 303.21, 304.58,
                                                            314.56, 315.15, 321.86, 337.28, 352.06, 353.43, 355.33, 360.0, 367.81]))
D.THEMES["codigo"] = dict(acc=AMA, acc2=SAL, bg="#0E1012", glow1=MAR, glow2="#0B4F4B", chap="CÓDIGO")

CROPW = 1215 / 3840   # ancho del recorte 9:16 en fracción del original 4K

# Segundos del original en que aparece cada cifra en la pantalla del teclado del árbol (revisado a 10 fps)
DIGITS_T = [272.5, 273.3, 274.15, 275.15, 276.35, 277.25]
TREE_T0 = 268.95   # primer fotograma del plano del bosque (antes, el rótulo del vídeo original)

# ================================================================ siete segmentos
SEG = {"0": "abcdef", "8": "abcdefg", "5": "acdfg", "3": "abcdg",
       "O": "abcdef", "B": "abcdefg", "S": "acdfg", "E": "adefg"}

def seg_glyph(c, ch, x, y, L, T, col, a, ghost=0.16, mirror=1.0):
    """Cifra o letra de siete segmentos con el borde superior izquierdo en (x, y); mirror < 1 la voltea en horizontal."""
    on = SEG.get(ch, "")
    pos = {"a": (T, 0, L, T), "g": (T, L + T, L, T), "d": (T, 2 * L + 2 * T, L, T),
           "f": (0, T, T, L), "b": (L + T, T, T, L), "e": (0, L + 2 * T, T, L), "c": (L + T, L + 2 * T, T, L)}
    gw = L + 2 * T; c.save(); c.translate(x + gw / 2, y); c.scale(mirror, 1); c.skew(-0.08, 0); c.translate(-gw / 2, 0)
    for k, (dx, dy, w, h) in pos.items():
        if k in on: rect(c, dx + 1, dy + 1, w - 2, h - 2, col, a, r=T / 2)
        elif ghost > 0: rect(c, dx + 1, dy + 1, w - 2, h - 2, "#9AA0A8", a * ghost, r=T / 2)
    c.restore()

# ================================================================ el acertijo: la foto y la calculadora
WORD_SRC = (2175, 1325)   # centro de la palabra en el fotograma 4K del dorso de la foto
WORD_LEN, WORD_HGT, WORD_ROT = 668, 172, -26.5   # largo y alto de la palabra (px del 4K) e inclinación

def _word_box(c, x, y, s, a, col, label=None, lab_a=None):
    """Marca rectangular inclinada alrededor de la palabra escrita a lápiz y, encima, la palabra en limpio."""
    if a <= 0: return
    w, h = (WORD_LEN + 90) * s, (WORD_HGT + 70) * s
    c.save(); c.translate(x, y); c.rotate(WORD_ROT)
    rect(c, -w / 2, -h / 2, w, h, "#000000", 0.35 * a, r=18, stroke=14)
    rect(c, -w / 2, -h / 2, w * a, h, col, a, r=18, stroke=7)
    c.restore()
    if label:
        la = a if lab_a is None else lab_a
        fs = 74; tw = text_w(label, font("anton", fs), 8) + 60; ly = y - h / 2 - 150 * s - 20
        rect(c, x - tw / 2, ly - fs * 0.92, tw, fs * 1.32, INK, 0.82 * la, r=16)
        draw_text(c, label, x, ly + 6, "anton", fs, col, la, align="center", tracking=8)

def g_calc(c, t, d, sh, ctx):
    """El dorso de la foto con la palabra y, al decir «calculadora», una calculadora de siete segmentos que la descifra.
    cues: 0 código · 1 trazos · 2 calculadora · 3-6 la O, la B, la S, la E · 7 «al revés» · 8-13 las seis cifras dichas."""
    st = list(sh.get("st") or []); cue = lambda i, dflt: st[i] if i < len(st) else dflt
    c_cod, c_tra, c_cal = cue(0, 2.0), cue(1, 4.0), cue(2, 6.0)
    c_let = {"O": cue(3, 7.0), "B": cue(4, 7.8), "S": cue(5, 8.6), "E": cue(6, 9.4)}; c_rev = cue(7, 10.2)
    c_dig = [cue(8 + k, 11.0 + 0.5 * k) for k in range(6)]
    rect(c, 0, 0, W, H, "#0E1012", 1)
    # --- la foto: primero como en el gancho, luego se acerca a los trazos y sube para dejar sitio a la calculadora
    img = G.load_img(foto("juego_obsess.jpg"), maxw=4000)
    e_tr = ease_io(prog(t, c_tra - 0.25, c_tra + 0.6)); e_ca = ease_io(prog(t, c_cal - 0.3, c_cal + 0.45))
    s = lerp(0.98, 1.06, prog(t, 0, c_tra)); s = lerp(s, 1.3, e_tr); s = lerp(s, 1.16, e_ca) + 0.04 * prog(t, c_cal, d)
    yc = lerp(lerp(900, 840, e_tr), 585, e_ca); xc = W / 2
    c.drawImageRect(img, skia.Rect.MakeXYWH(xc - WORD_SRC[0] * s, yc - WORD_SRC[1] * s, 3840 * s, 2160 * s), R.SO_HQ, skia.Paint())
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, H), (0, H - 1050)], [skia.Color(14, 16, 18, 255), skia.Color(14, 16, 18, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, H - 1050, W, 1050), g)
    if e_ca > 0: rect(c, 0, 0, W, H, "#05060A", 0.28 * e_ca)
    # marca de la palabra: blanca al principio, amarilla cuando se dice «código»
    pa = ease_out(prog(t, 0.05, 0.4)); col = AMA if t >= c_cod else SAL
    _word_box(c, xc, yc, s, pa, col, label="OBSESS", lab_a=pa * (1 - e_tr))
    # aviso breve: lo que sigue es la solución del acertijo
    q = ease_out(prog(t, 0.2, 0.5)) * (1 - prog(t, 3.2, 3.6))
    if q > 0: G.chip(c, 40, 252, "AVISO: AQUÍ VA LA SOLUCIÓN", q, 38, AMA)
    # --- la calculadora
    p = ease_out_back(prog(t, c_cal - 0.15, c_cal + 0.4), 1.4)
    if p <= 0: return
    oy = (1 - p) * 700; bx, by, bw, bh = 100, 930 + oy, 880, 390
    rect(c, bx + 12, by + 18, bw, bh, "#000000", 0.55, r=46, blur=18)
    rect(c, bx, by, bw, bh, "#23272D", 1, r=46); rect(c, bx, by, bw, bh, AMA, 1, r=46, stroke=5)
    lx, ly, lw, lh = bx + 40, by + 66, bw - 80, 236
    rect(c, lx, ly, lw, lh, "#0B0C0E", 1, r=18); rect(c, lx, ly, lw, lh, "#3A3F47", 1, r=18, stroke=3)
    for k, lab in enumerate(["7", "8", "9", "C"]):   # una fila de teclas
        kx = bx + 70 + k * 200; rect(c, kx, by + bh - 72, 150, 46, "#353A42", 1, r=14)
        draw_text(c, lab, kx + 75, by + bh - 36, "anton", 34, "#C9C4B8", 1, align="center")
    word, digs = "OBSESS", "085355"; L, T = 74, 15; gw = L + 2 * T; gap = 26; x0 = W / 2 - (6 * gw + 5 * gap) / 2; gy = ly + (lh - (2 * L + 3 * T)) / 2
    for i, (ch, dg) in enumerate(zip(word, digs)):
        tc = c_let[ch]; m = ease_out(prog(t, tc, tc + 0.25)); x = x0 + i * (gw + gap)
        # pulso al decir cada cifra
        pk = c_dig[i]; pulse = math.sin(math.pi * prog(t, pk - 0.05, pk + 0.3)) if t < pk + 0.3 else 0.0
        c.save(); c.translate(x + gw / 2, gy + (2 * L + 3 * T) / 2); c.scale(1 + 0.16 * pulse, 1 + 0.16 * pulse); c.translate(-(x + gw / 2), -(gy + (2 * L + 3 * T) / 2))
        if pulse > 0: circle(c, x + gw / 2, gy + L + 1.5 * T, 110, AMA, 0.18 * pulse, blur=30)
        if ch == "E":   # la E gira sobre su eje vertical y, vista del revés, es un 3
            f = ease_io(prog(t, c_rev, c_rev + 0.5)); mir = math.cos(math.pi * f); colr = AMA if (m > 0.5 or f > 0.5) else SAL
            if f < 0.5: seg_glyph(c, "E", x, gy, L, T, colr, 1, mirror=max(mir, 0.03))
            else: seg_glyph(c, "3", x, gy, L, T, colr, 1, mirror=max(-mir, 0.03))
        else:
            seg_glyph(c, dg if m > 0.5 else ch, x, gy, L, T, AMA if m > 0.5 else SAL, 1)
        c.restore()
        # etiqueta encima de cada casilla: la letra y, cuando cambia, «O→0»
        lab = f"{ch}→{dg}" if (m > 0.5 and (ch != "E" or t >= c_rev + 0.25)) else ch
        draw_text(c, lab, x + gw / 2, ly - 14, "anton", 34, AMA if lab != ch else "#B9B4A8", 1, align="center", tracking=1)

R.GFX["calc"] = g_calc

# ================================================================ rótulos propios sobre los recortes
def _screen(sh, tau, u, v):
    """Punto (u, v) del recorte vertical (0-1) → píxel de pantalla, con la ampliación del plano en ese instante."""
    d = max(0.1, sh["t1"] - sh["t0"]) if "t1" in sh else 3.0
    z0, z1 = sh.get("z", (1.0, 1.05)); z = lerp(z0, z1, clamp(tau / d)); dw, dh = W * z, H * z
    return (W - dw) * sh.get("fx", 0.5) + u * dw, (H - dh) * sh.get("fy", 0.5) + v * dh, z

def draw_mark(c, tau, sh):
    """La palabra del dorso de la foto, marcada (gancho)."""
    mk = sh["mark"]; u = (mk["src"][0] - (mk["cx"] - CROPW / 2)) / CROPW
    x, y, z = _screen(sh, tau, u, mk["src"][1])
    s = z * (1080 / 1215)
    a = ease_out(prog(tau, mk.get("at", 0.25), mk.get("at", 0.25) + 0.35))
    _word_box(c, x, y, s, a, AMA, label="OBSESS")

def draw_check(c, tau, sh):
    """Visto bueno junto a la pantalla del teclado cuando ya están las seis cifras."""
    ck = sh["check"]; a = ease_out_back(prog(tau, ck["at"], ck["at"] + 0.35), 2.0)
    if a <= 0: return
    x, y = ck["xy"]
    c.save(); c.translate(x, y); c.scale(a, a)
    circle(c, 0, 0, 48, MAR, 1); line(c, -20, 2, -6, 18, WHITE, 1, w=10); line(c, -6, 18, 22, -16, WHITE, 1, w=10)
    c.restore()

def draw_bridge(c, gt, sh):
    """Tarjeta del vídeo relacionado, abajo a la izquierda (donde YouTube pone el enlace), con una flecha que apunta al enlace."""
    t0 = sh.get("bridge_t", 0.0); tau = gt - sh["t0"]; a = ease_out_back(prog(tau, t0, t0 + 0.4), 1.6)
    if a <= 0: return
    x, y = 60, 1395; c.save(); c.translate(x, y + (1 - clamp(a)) * 60); aa = clamp(a)
    k1, k2 = "VIDEO RELACIONADO", "El caso Russo, completo"
    w = max(text_w(k1, font("anton", 44), 3), text_w(k2, font("intersb", 40), 0)) + 80
    rect(c, 8, 12, w, 148, "#000000", 0.5 * aa, r=22, blur=12)
    rect(c, 0, 0, w, 148, INK, 0.92 * aa, r=22); rect(c, 0, 0, 10, 148, AMA, aa, r=4)
    draw_text(c, k1, 34, 60, "anton", 44, AMA, aa, tracking=3)
    draw_text(c, k2, 34, 118, "intersb", 40, SAL, aa)
    c.restore()
    yy = y + 178 + 14 * math.sin(gt * 6)
    draw_poly(c, [(x + 40, yy), (x + 110, yy), (x + 75, yy + 46)], AMA, aa)

def _icon_calc(c, p, acc):
    """Icono de la cabecera: una calculadora."""
    rect(c, 76, 140, 60, 72, acc, p, r=10, stroke=5); rect(c, 86, 150, 40, 16, acc, p, r=3)
    for i in range(2):
        for j in range(3): rect(c, 86 + j * 14, 174 + i * 16, 10, 10, acc, p, r=2)

def overlay(c, gt, ctx):
    T = rp.table(ctx); import bisect
    i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]; TH = R.th(ctx); V = ctx.V; tau = gt - sh["t0"]
    if sh.get("mark"): draw_mark(c, tau, sh)
    if sh.get("check"): draw_check(c, tau, sh)
    p = ease_out(prog(gt, 0.0, 0.4))
    rect(c, 40, 120, W - 80, 104, INK, 0.78 * p, r=52)
    _icon_calc(c, p, TH["acc"])
    draw_text(c, V.get("header", ""), W - 90, 188, "anton", 50, TH["acc"], p, align="right", tracking=2)
    if sh.get("subs_t") is not None:   # invitación secundaria a suscribirse, sin voz, durante la recompensa
        s0 = sh["subs_t"]; q = ease_out_back(prog(tau, s0, s0 + 0.35), 1.6) * (1 - prog(tau, s0 + 2.6, s0 + 3.0))
        if q > 0:
            fs = font("anton", 44); t1, t2 = "¿TE GUSTÓ?", "SUSCRÍBETE"
            w1 = text_w(t1, fs, 2) + 50; w2 = text_w(t2, fs, 2) + 50
            c.save(); c.translate(W - 60 - w1 - w2 - 10, 262); c.scale(clamp(q), clamp(q))
            rect(c, 0, 0, w1, 80, INK, 0.85, r=40); draw_text(c, t1, w1 / 2, 56, "anton", 44, SAL, 1, align="center", tracking=2)
            rect(c, w1 + 10, 0, w2, 80, ROJO, 1, r=40); draw_text(c, t2, w1 + 10 + w2 / 2, 56, "anton", 44, WHITE, 1, align="center", tracking=2)
            c.restore()
    if sh.get("bridge"): draw_bridge(c, gt, sh)
    if not sh.get("nocap"):
        K.short_captions(c, gt, ctx, y=sh.get("cap_y", V.get("cap_y", 1420)), size=V.get("cap_size", 86), maxw=960, hl=V.get("cap_hl", AMA))

# ================================================================ guion, planos y sonido
EX = dict(exag=0.55, cfg=0.42)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

# ---------------------------------------------------------------- gancho (0-3 s): la palabra recién vuelta
beat("Esta palabra abre un búnker secreto en GTA 6.", id="h1", tono="intriga", hold=0.05,
     shots=[Vc(257.95, 0.53, z=(1.2, 1.28), fx=1.0, fy=1.0, mark=dict(src=(0.5664, 0.6134), cx=0.53, at=0.3))],
     sfx=[("w:búnker", "hit", 0.18)],
     sb=dict(accion="Las manos de Lucía terminan de dar la vuelta a una foto: en el dorso, «OBSESS» escrito a lápiz; marca amarilla y la palabra en limpio encima",
             encuadre="Recorte vertical centrado en la palabra, ampliado 1,2→1,28 desde abajo (la palabra queda en el centro, lejos de los subtítulos)",
             sonido="El juego (el papel); golpe suave en «búnker»", objetivo="Detener y prometer: una palabra que abre un búnker"))
# ---------------------------------------------------------------- contexto (3-10 s)
beat("Estaba en la caja fuerte de Russo, el presidente asesinado del juego, detrás de una foto aérea.", id="c1", tono="calma", hold=0.0,
     shots=[Vc(247.6, 0.38, z=(1.04, 1.1), fy=0.4, gamma=0.85),
            Vc(255.92, 0.53, anchor="detrás de una foto", z=(1.14, 1.2), fy=0.6)],
     sb=dict(accion="Lucía abre la caja fuerte del búnker del presidente (dentro, su pistola); la foto aérea en sus manos, que empieza a girar",
             encuadre="Caja fuerte y Lucía de espaldas (cx 0,38); la foto en primer plano (cx 0,53)", sonido="El juego; música de misterio muy baja",
             objetivo="La mínima información: de dónde sale la palabra"))
# ---------------------------------------------------------------- desarrollo (10-27 s): el acertijo
CALC_CUES = ["código", "trazos", "calculadora", "O es", "B un", "S un", "E, al", "al revés", "Cero", "ocho", "cinco", "tres", "cinco", "cinco"]
beat("{OBSESS|obsés}. Parece una palabra, pero es un código.", id="d1", tono="intriga", hold=0.1,
     shots=[Gx(None, "calc", cues=CALC_CUES)],
     sfx=[("w:código", "tick", 0.25)],
     sb=dict(accion="El dorso de la foto (fotograma del juego) con la palabra marcada; la marca se vuelve amarilla en «código»; aviso «AQUÍ VA LA SOLUCIÓN»",
             encuadre="Gráfico a pantalla completa", sonido="Cambia la música: entra la de tensión", objetivo="El cambio: no es una palabra"))
beat("Nos fijamos en las letras: trazos rectos, como en una calculadora.", id="d2", tono="intriga", hold=0.05,
     sfx=[("w:calculadora", "whoosh", 0.25)],
     sb=dict(accion="La cámara se acerca a los trazos de la palabra; en «calculadora» sube una calculadora con «OBSESS» en su pantalla de siete segmentos",
             encuadre="Foto arriba, calculadora abajo (por encima de los subtítulos)", sonido="Golpe de aire al entrar la calculadora",
             objetivo="La pista que da el propio juego: cómo está escrita"))
beat("La O es un cero, la B un ocho, la S un cinco… y la E, al revés, un tres.", id="d3", tono="animada", hold=0.05,
     sfx=[("w:O es", "tick", 0.22), ("w:B un", "tick", 0.22), ("w:S un", "tick", 0.22), ("w:al revés", "whoosh", 0.2)],
     sb=dict(accion="Cada letra de la pantalla se vuelve amarilla y su etiqueta pasa a «O→0», «B→8», «S→5»; la E se voltea y queda un 3",
             encuadre="Gráfico", sonido="Un tic por letra; la E gira con un golpe de aire", objetivo="La demostración"))
beat("Cero, ocho, cinco, tres, cinco, cinco.", id="d4", tono="sorpresa", hold=0.3,
     sfx=[(f"w:{w}", "beep", 0.22) for w in ["Cero", "ocho", "cinco", "tres", "cinco, cinco", "cinco."]],
     sb=dict(accion="Las seis cifras se encienden una a una al decirlas: 085355", encuadre="Gráfico", sonido="Pitido de tecla en cada cifra",
             objetivo="Primera recompensa: el código"))
# ---------------------------------------------------------------- recompensa (27-45 s)
_r = MZ.rate(GN)
beat("¿Y dónde se marca? En un teclado atornillado a un árbol.", id="r1", tono="intriga", pre=0.05, hold=4.25,
     shots=[Vc(TREE_T0, 0.49, z=(1.0, 1.05)),
            Vc(0, 0.49, anchor="En un teclado", cont=True, z=(1.1, 1.16), fx=0.62, fy=0.35),
            # cuando aparece la primera cifra, plano más cerrado de la pantalla del teclado
            Vc(0, 0.49, anchor="árbol", dt=0.45, cont=True, z=(1.5, 1.62), fx=0.64, fy=0.25,
               check=dict(at=None, xy=(870, 740)))],
     sfx=[((T - TREE_T0) / _r, "beep", 0.3) for T in DIGITS_T],
     sb=dict(accion="Lucía llega a un árbol en un bosque; en el tronco, un teclado; marca el código y en su pantalla aparece 0-8-5-3-5-5",
             encuadre="Plano abierto del árbol; más cerca del teclado; plano cerrado de su pantalla (ampliado 1,5→1,62)",
             sonido="Sin voz durante el tecleo: el juego y un pitido sincronizado con cada cifra que aparece; visto bueno al completar",
             objetivo="La prueba: el código descifrado funciona en el juego"))
beat("Debajo hay un sitio negro de la {IAA|i a a}: la {CIA|sía} de GTA.", id="r2", tono="intriga", hold=0.1,
     shots=[Vc(277.6, 0.44, z=(1.04, 1.12), gamma=0.8, top="EN EL JUEGO: «IAA BLACK SITE»"),
            Vc(290.9, 0.4, anchor="la CIA", z=(1.04, 1.1), gamma=0.85)],
     sb=dict(accion="Lucía baja por una escalera bajo tierra; el juego rotula el lugar «IAA Black Site»; avanza con la linterna por los pasillos",
             encuadre="Escalera desde arriba (cx 0,44); pasillo con Lucía a contraluz (cx 0,40)", sonido="El juego; vuelve la música de tensión",
             objetivo="Adónde lleva el código"))
beat("Y en el hangar, el premio: un tanque.", id="r3", tono="sorpresa", hold=0.25,
     shots=[Vc(337.3, 0.44, z=(1.0, 1.06)),
            Vc(352.1, 0.5, anchor="un tanque", z=(1.02, 1.06))],
     sfx=[("w:un tanque", "impact", 0.3)],
     sb=dict(accion="Lucía empuja las puertas del hangar y entra; corte al tanque en la calle", encuadre="Lucía de espaldas (cx 0,44); el tanque de frente (cx 0,50)",
             sonido="Golpe en «tanque»", objetivo="La recompensa visual"))
beat(id="t1", dur=2.7, hold=0.0,
     shots=[Vc(360.05, 0.38, z=(1.04, 1.1), fy=0.55, subs_at=0.6)],
     sb=dict(accion="Lucía, asomada a la torreta del tanque, dispara por una carretera; explosiones", encuadre="Lucía y la torreta (cx 0,38)",
             sonido="Solo el juego (motor, disparos, explosiones); la música baja; invitación a suscribirse en pantalla, sin voz",
             objetivo="Respiro y recompensa; invitación secundaria"))
# ---------------------------------------------------------------- puente (45 s - final)
beat("Mucha gente se queda con el tanque.", id="b1", tono="calma", hold=0.05,
     sb=dict(accion="Sigue la persecución con el tanque", encuadre="El mismo plano", sonido="El juego baja bajo la voz; vuelve la música de misterio",
             objetivo="Girar hacia lo que queda abierto"))
beat("Pero abajo quedó una carpeta que apunta a quién mató al presidente.", id="b2", tono="intriga", hold=0.05,
     shots=[Vc(305.4, 0.45, z=(1.05, 1.1), gamma=0.75),
            Vc(315.5, 0.6, anchor="una carpeta", z=(1.14, 1.17), fy=0.3)],
     sfx=[("w:una carpeta", "paper", 0.25)],
     sb=dict(accion="La sala de control del sitio negro; Lucía abre una carpeta con el sello de la agencia", encuadre="Consola (cx 0,45); la carpeta (cx 0,60, ampliada para dejar fuera los subtítulos del juego)",
             sonido="Papel al abrir la carpeta", objetivo="La pregunta mayor, honesta: quién mató al presidente"))
beat("La traducimos en el video relacionado.", id="b3", tono="animada", hold=0.9,
     shots=[Vc(0, 0.6, anchor="La traducimos", cont=True, z=(1.17, 1.2), fy=0.3, bridge=True, cap_y=1080)],
     sfx=[("w:video relacionado", "ding", 0.22)],
     sb=dict(accion="La carpeta abierta; tarjeta «VIDEO RELACIONADO · El caso Russo, completo» con una flecha hacia el enlace",
             encuadre="El mismo plano; subtítulos más arriba para dejar sitio a la tarjeta", sonido="Campanita suave en «video relacionado»",
             objetivo="Puente al vídeo largo: qué gana quien sigue"))

# ---------------------------------------------------------------- tiempos de los rótulos que dependen del original
_orig_table = rp.table
def table(ctx):
    if "shots" in R._T: return R._T
    T = _orig_table(ctx)
    for s in T["shots"]:
        if s.get("check") is not None and s["check"].get("at") is None:   # visto bueno 0,25 s después de la sexta cifra
            _, vid_, T_, _ = R.parse(s["src"]); s["check"]["at"] = (DIGITS_T[-1] - T_) / MZ.rate(vid_) + 0.25
        if s.get("subs_at") is not None: s["subs_t"] = s["subs_at"]
        if s.get("bridge"): s["bridge_t"] = 0.15
    return T
rp.table = table; R.table = table

# ================================================================ música: dos piezas originales que se relevan
def music_fn(total, beats_tl):
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    A = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (st["b1"][0], 1)], seed=3301)[:n]
    Bm = audio.compose("tension", total + 1.0, energy=[(0.0, 1), (st["d1"][0], 1), (st["d3"][0], 2), (st["d4"][0], 3),
                                                       (st["r1"][0], 1), (st["r2"][0], 2), (st["r3"][0], 3)], seed=3302)[:n]
    t = np.arange(n) / SR
    wb = ((t >= st["d1"][0] - 0.3) & (t < st["b1"][0])).astype(float)   # «tension» del acertijo a la recompensa; «mystery» al principio y en el puente
    k_ = int(0.7 * SR); wb = np.convolve(wb, np.ones(k_) / k_, mode="same")
    env = np.ones(n)
    tq = st["r1"][1] - 4.25   # tecleo (sin voz) y tanque: manda el juego
    env[(t >= tq) & (t < st["r1"][1])] = 0.15
    env[(t >= st["t1"][0]) & (t < st["t1"][1])] = 0.12
    k2 = int(0.3 * SR); env = np.convolve(env, np.ones(k2) / k2, mode="same")
    y = (A * (1 - wb)[:, None] + Bm * wb[:, None]) * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

FOLDER = f"{LONG}/SHORT_PROMOCIONAL_03"
VIDEO = video("rp3", FOLDER, "Esta palabra abre un búnker secreto en GTA 6", "GTA 6 · EL CASO RUSSO", "calc", "codigo", B, music_fn,
              {"Primeros 3 s": "La foto termina de girar y aparece «OBSESS», marcada: «Esta palabra abre un búnker secreto en GTA 6».",
               "Mitad": "La calculadora: O = 0, B = 8, S = 5 y la E, al revés, 3 → 085355.",
               "Final": "El teclado del árbol muestra 085355, el sitio negro, el tanque; abajo quedó una carpeta que se traduce en el vídeo largo.",
               "Experiencia": "Un acertijo que se resuelve con el espectador y se comprueba en el juego."},
              overlay=overlay, cap_hl=AMA, pause_mul=0.9)

THUMB_MARK = None
def thumbnail(c):
    """Portada: el dorso de la foto con la palabra marcada; una sola idea, sin la solución ni el tanque."""
    rp.portada(c, foto("juego_obsess.jpg"), ["ESTA PALABRA", "ABRE UN BÚNKER"], hl=(1,), sizes=[118, 132],
               view=(0.5677, 0.9, 0.25), lead=1.2)
