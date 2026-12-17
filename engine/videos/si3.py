"""SHORT_INDEPENDIENTE_GTA6_03 — «En GTA 6 hay una rivalidad que no se gana a tiros» (9:16, 1080×1920, 30 fps).

Short independiente: no promociona ni continúa ningún vídeo largo. Una sola promesa: el reto de pesca que Cal manda por
el móvil… y cómo se lo ganamos.

Microhistoria (imagen → contexto → desarrollo → cambio → recompensa → cierre):
- imagen: un móvil con la foto de Cal (camisa hawaiana) presumiendo de un pez loro enorme;
- contexto: Cal, el amigo de Jason, pesca un pez loro de dos libras y nos reta por mensaje («Check it out! 2lbs!» ·
  «Parrotfish out the wazoo right here. Beat that!»);
- desarrollo: el mapa marca el sitio y el reto del juego («CATCH A BIGGER FISH · Cal challenged you to catch a stoplight
  parrotfish larger than 2 lbs»); salimos en barca, al concentrarnos los peces brillan bajo el agua, lanzamos y esperamos;
- cambio: pica un pez loro de 2 lb 9 oz («NEW RECORD · 2LB 9OZ»): el de Cal pesaba dos;
- recompensa: foto para Cal y su respuesta: «WTF?! OK! JUST YOU WAIT!»;
- cierre: el dato real (los peces loro muerden el coral y lo convierten en arena: cientos de kilos al año por pez grande)
  y la pregunta.

Material: recortes verticales 4K de la guía en vídeo de IGN sobre la pesca en GTA 6 (E11Ic5s14-0; partida posterior al
lanzamiento) a 30 fps reales (si_mez.py recorta y escala; en el móvil, SI_DUPFILL=1 sustituye las imágenes repetidas sueltas por
una intermedia entre sus vecinas). Ventanas en si3v_windows.json. Se evitan los rótulos
añadidos por la guía (el nombre de la autora al principio, el título «How to Fish in GTA 6» y el rótulo «Cal's Challenge»
de la esquina, que queda fuera del encuadre vertical) y el remate de imágenes de ciudad que no son de la pesca.
Sonido: el original no trae sonido del juego aprovechable (solo la voz de la narradora y música de fondo), así que no se
usa: música original que evoluciona (tropical → calma → tropical → misterio) y efectos propios sincronizados con la imagen.
Sin créditos en pantalla: van en la descripción y en el comentario fijado.
"""
import math
import numpy as np, skia
import audio
import components as K
from gfx import *
from videos import ds_render as R
from videos import dc_render as D
from videos import gl_render as G
from videos import rp
import mezzanine as MZ

W, H = R.W, R.H
INK, WHITE = R.INK, R.WHITE
ASF, SAL, AMA, MAR, ROJO = rp.ASF, rp.SAL, rp.AMA, rp.MAR, rp.ROJO
VID = "E11Ic5s14-0"
D.AUTHOR[VID] = "IGN"
D.THEMES["pesca"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1=MAR, glow2="#0B4F4B", chap="PESCA")
FOLDER = "SHORT_INDEPENDIENTE_GTA6_03"

def Vs(T, cx, anchor=None, **k):
    """Recorte vertical de la guía: segundo T del original y encuadre cx (debe coincidir con una ventana de si3v_windows.json)."""
    return dict(anchor=anchor, src=f"v:{VID}@{T}@{cx}", **k)
def Gx(anchor, kind, **k): return dict(anchor=anchor, src=f"g:{kind}", **k)

# ================================================================ tabla de planos: rp.table (end_at, cont) + sync
_base_table = rp.table
def table(ctx):
    if "shots" in R._T: return R._T
    T = _base_table(ctx); tl = ctx.tl
    for s in T["shots"]:
        if not s.get("sync"): continue
        S_, frag = s["sync"]; wt = None
        for bd in tl["beats"][s["beat"]:]:
            wt, _ = G._word_time(bd["sents"], frag, s["t0"] - 0.05)
            if wt is not None: break
        if wt is None: raise ValueError(f"sync: «{frag}» no encontrada")
        k_, vid_, T_, cx_ = R.parse(s["src"]); T_ = S_ - (wt - s["t0"]) * MZ.rate(vid_)
        s["src"] = f"{k_}:{vid_}@{T_:.3f}@{cx_}"; s.pop("_w", None)
    return T
rp.table = table; R.table = table
_T, validate, window, x_window = R._T, R.validate, R.window, D.x_window   # gx_qa lee estas funciones del módulo del overlay

def src_to_t(S_, shots=None):
    """Segundo S del original → instante del Short (si algún plano lo muestra), o None."""
    for s in (shots or R._T.get("shots", [])):
        if s["src"].startswith("g:"): continue
        k_, vid_, T_, cx_ = R.parse(s["src"])
        if vid_ != VID: continue
        t = s["t0"] + (S_ - T_) / MZ.rate(vid_)
        if s["t0"] - 1e-3 <= t < s["t1"]: return t
    return None

# ================================================================ rótulos (tiempos por palabra: «beat:palabra», «beat:end»)
def _cue_t(tl, spec):
    bid, frag = spec.split(":", 1)
    bd = next(b for b in tl["beats"] if b.get("id") == bid)
    if frag == "end": return bd["end"]
    if frag == "start": return bd["start"]
    t, _ = G._word_time(bd["sents"], frag, bd["start"] - 0.05)
    if t is None: raise ValueError(f"rótulo: «{frag}» no encontrada en {bid}")
    return t

# Tarjetas propias sobre la imagen. Los textos del juego van traducidos y con el original (no se presentan como captura).
CARDS = [
    dict(on="c1:Supéralo", off="c1:end", kind="chip", y=1000, kick="CAL: «BEAT THAT!»", text="¡SUPÉRALO!", col=AMA),
    dict(on="d1:reto", off="d1:Así", kind="chip", y=300, kick="EL RETO: «CATCH A BIGGER FISH»", text="PEZ LORO DE +2 LB", col=AMA),
    dict(on="d2:concentramos", off="d2:end", kind="chip", y=1120, kick="EL JUEGO: «FOCUS»", text="CONCENTRACIÓN", col=MAR),
    dict(on="ch:dos libras", off="ch:Cal", kind="chip", y=1160, kick="EL JUEGO: «NEW RECORD»", text="2 LB 9 OZ", col=AMA),
    dict(on="ch:Cal", off="ch:end", kind="vs", y=1160),
    dict(on="r1:contesta", dt=0.2, off="r1:end", kind="chip", y=300, kick="CAL: «OK! JUST YOU WAIT!»", text="¡YA VERÁS!", col=ROJO),
    dict(on="cta:ganarías", off="cta:Dale", kind="chip", y=300, kick="TÚ DECIDES", text="¿LE GANARÍAS?", col=AMA),
]
_CT = {}
def _card_times(ctx):
    if not _CT:
        starts = table(ctx)["starts"]
        for i, cd in enumerate(CARDS):
            t0, t1 = _cue_t(ctx.tl, cd["on"]) - 0.05 + cd.get("dt", 0.0), _cue_t(ctx.tl, cd["off"]) + 0.35
            bid, frag = cd["off"].split(":", 1)
            if frag == "end":   # «fin del bloque» incluye la pausa: se mide desde la última palabra dicha
                ref = next(b for b in ctx.tl["beats"] if b.get("id") == bid)["sents"][-1]["words"][-1][2]
            else: ref = _cue_t(ctx.tl, cd["off"])
            nxt = [s_ for s_ in starts if ref - 0.3 < s_ < t1]
            _CT[i] = (t0, min([t1] + nxt))   # ninguna tarjeta pasa al plano siguiente
    return _CT

def draw_card(c, gt, cd, t0, t1):
    a = ease_out_back(prog(gt, t0, t0 + 0.35), 1.5) * (1 - prog(gt, t1 - 0.25, t1))
    if a <= 0: return
    aa = clamp(a); y = cd["y"]
    if cd["kind"] == "chip":
        fs = font("anton", 76); tw = text_w(cd["text"], fs, 2); kw = text_w(cd["kick"], font("ovmonomd", 28), 2)
        w = max(tw, kw) + 90; x = (W - w) / 2
        c.save(); c.translate(W / 2, y + 80); c.scale(0.9 + 0.1 * aa, 0.9 + 0.1 * aa); c.translate(-W / 2, -(y + 80))
        rect(c, x + 8, y + 12, w, 170, "#000000", 0.45 * aa, r=26, blur=12)
        rect(c, x, y, w, 170, ASF, 0.9 * aa, r=26); rect(c, x, y, w, 170, cd.get("col", AMA), aa, r=26, stroke=5)
        draw_text(c, cd["kick"], W / 2, y + 50, "ovmonomd", 28, "#B9B4A8", aa, align="center", tracking=2)
        draw_text(c, cd["text"], W / 2, y + 138, "anton", 76, cd.get("col", AMA), aa, align="center", tracking=2)
        c.restore(); return
    if cd["kind"] == "vs":   # el marcador: Cal 2 lb · nosotros 2 lb 9 oz
        w, h = 860, 190; x = (W - w) / 2
        c.save(); c.translate(W / 2, y + h / 2); c.scale(0.9 + 0.1 * aa, 0.9 + 0.1 * aa); c.translate(-W / 2, -(y + h / 2))
        rect(c, x + 8, y + 12, w, h, "#000000", 0.45 * aa, r=26, blur=12)
        rect(c, x, y, w, h, ASF, 0.92 * aa, r=26)
        rect(c, x + w / 2, y, w / 2, h, AMA, aa, r=26); rect(c, x + w / 2, y, 30, h, AMA, aa)
        draw_text(c, "CAL", x + w / 4, y + 58, "ovmonomd", 30, "#B9B4A8", aa, align="center", tracking=3)
        draw_text(c, "2 LB", x + w / 4, y + 150, "anton", 80, SAL, aa, align="center", tracking=2)
        draw_text(c, "NOSOTROS", x + 3 * w / 4, y + 58, "ovmonomd", 30, ASF, aa, align="center", tracking=3)
        draw_text(c, "2 LB 9 OZ", x + 3 * w / 4, y + 150, "anton", 80, ASF, aa, align="center", tracking=2)
        c.restore(); return

def _icon_fish(c, p, acc):
    """Icono de la cabecera: un pez (cuerpo, cola y ojo)."""
    path = skia.Path(); path.addOval(skia.Rect.MakeLTRB(82, 150, 134, 188))
    c.drawPath(path, paint(acc, p, stroke=5))
    draw_poly(c, [(132, 169), (150, 152), (150, 186)], acc, p, stroke=5)
    circle(c, 96, 164, 4, acc, p)

# Parches del color de la pantalla del móvil: tapan la respuesta que el juego ofrece y que no se elige (lleva una palabrota).
# (segundo inicial y final del original, rectángulo x, y, ancho, alto en el recorte vertical, color medido en esos fotogramas)
PATCHES = [(169.15, 171.08, 448, 1514, 436, 110, "#8D9A99")]
def _patches(c, gt, sh):
    if sh["src"].startswith("g:"): return
    k_, vid_, T_, cx_ = R.parse(sh["src"]); tau = gt - sh["t0"]; d = sh["t1"] - sh["t0"]
    S_ = T_ + tau * MZ.rate(vid_)
    z0, z1 = sh.get("z", (1.0, 1.05)); z = lerp(z0, z1, clamp(tau / max(d, 0.1))); fy = sh.get("fy", 0.5)
    ox, oy = (W - W * z) * 0.5, (H - H * z) * fy   # el mismo zum lento que aplica el plano
    for a, b, x, y, w, h, col in PATCHES:
        if a <= S_ <= b: rect(c, ox + x * z, oy + y * z, w * z, h * z, col, 1.0, r=14 * z)

def overlay(c, gt, ctx):
    T = table(ctx); import bisect
    i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]; TH = R.th(ctx); V = ctx.V
    p = 1.0   # la cabecera se ve desde el primer fotograma: sin sonido ya se sabe de qué va
    rect(c, 40, 120, W - 80, 104, INK, 0.78 * p, r=52)
    _icon_fish(c, p, TH["acc"])
    draw_text(c, V.get("header", ""), W - 90, 188, "anton", 50, TH["acc"], p, align="right", tracking=2)
    _patches(c, gt, sh)
    for k, (t0, t1) in _card_times(ctx).items(): draw_card(c, gt, CARDS[k], t0, t1)
    draw_subscribe(c, gt, ctx)
    if not sh.get("nocap"):
        K.short_captions(c, gt, ctx, y=sh.get("cap_y", V.get("cap_y", 1420)), size=V.get("cap_size", 86), maxw=860, hl=V.get("cap_hl", AMA))

def draw_subscribe(c, gt, ctx):
    """Cierre: botón de suscripción del canal al decir «suscríbete» (sin enlaces a otros vídeos)."""
    try: t0 = _cue_t(ctx.tl, "cta:suscríbete") - 0.1
    except Exception: return
    a = ease_out_back(prog(gt, t0, t0 + 0.4), 1.6)
    if a <= 0: return
    aa = clamp(a); y = 1080
    fs = font("anton", 64); t1, t2 = "SAL Y ASFALTO", "SUSCRÍBETE"
    w1 = text_w(t1, fs, 2) + 70; w2 = text_w(t2, fs, 2) + 70; x = (W - w1 - w2 - 14) / 2
    c.save(); c.translate(W / 2, y + 55); c.scale(aa, aa); c.translate(-W / 2, -(y + 55))
    rect(c, x + 8, y + 12, w1 + w2 + 14, 110, "#000000", 0.45, r=55, blur=12)
    rect(c, x, y, w1, 110, ASF, 0.92, r=55); rect(c, x, y, w1, 110, SAL, 1, r=55, stroke=4)
    draw_text(c, t1, x + w1 / 2, y + 79, "anton", 64, SAL, 1, align="center", tracking=2)
    pulse_ = 1 + 0.04 * math.sin((gt - t0) * 7)
    c.save(); c.translate(x + w1 + 14 + w2 / 2, y + 55); c.scale(pulse_, pulse_); c.translate(-(x + w1 + 14 + w2 / 2), -(y + 55))
    rect(c, x + w1 + 14, y, w2, 110, ROJO, 1, r=55)
    draw_text(c, t2, x + w1 + 14 + w2 / 2, y + 79, "anton", 64, WHITE, 1, align="center", tracking=2)
    c.restore(); c.restore()

# ================================================================ gráfico: la vida real (ilustración propia, no captura)
def _parrotfish(c, x, y, s, a, t):
    """Pez loro estilizado (verde y azul, con la mancha amarilla de la cola y el «pico»), mirando a la izquierda."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(3 * math.sin(t * 5))
    wag = 10 * math.sin(t * 9)
    draw_poly(c, [(150, 0), (235, -70 + wag), (215, 0), (235, 70 + wag)], "#2E8BC0", a)            # cola
    circle(c, 168, 0, 22, "#FFD23F", a)                                                                # mancha amarilla
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-170, -95, 190, 95))
    c.drawPath(body, lin_grad(-170, -95, 190, 95, ["#19C2A0", "#2A7FC0"], a=a))
    for k in range(5):   # escamas
        line(c, -60 + 45 * k, -70, -30 + 45 * k, 70, "#0E6E6A", 0.35 * a, w=4)
    draw_poly(c, [(-20, -88), (60, -140), (110, -90)], "#FFD23F", 0.9 * a)                            # aleta dorsal
    draw_poly(c, [(-150, -30), (-210, 0), (-150, 30)], "#E8E2D0", a)                                   # «pico»
    circle(c, -105, -30, 17, WHITE, a); circle(c, -110, -30, 8, "#12161A", a)                          # ojo
    c.restore()

def _coral(c, x, y, a, bitten):
    """Coral ramificado; con la mordida pierde la punta de la rama derecha."""
    if a <= 0: return
    col = "#FF7F6E"
    branches = [((0, 0), (0, -240)), ((0, -120), (-90, -230)), ((0, -170), (80, -290)), ((-90, -230), (-120, -320)),
                ((0, -240), (-30, -340))]
    for (x0, y0), (x1, y1) in branches: line(c, x + x0, y + y0, x + x1, y + y1, col, a, w=34)
    tip = 1 - bitten
    if tip > 0:
        line(c, x + 80, y - 290, x + 80 + 70 * tip, y - 290 - 90 * tip, col, a, w=34)
    for dx, rr in ((-120, 40), (-50, 52), (55, 46), (125, 34)): circle(c, x + dx, y + 22, rr, "#B8544F", 0.9 * a)

def g_reef(c, t, d, sh, ctx):
    """En la vida real: el pez loro muerde el coral y lo devuelve convertido en arena (cientos de kilos al año por pez grande).
    cues: 0 «vida real» · 1 «coral» · 2 «arena» · 3 «cientos»."""
    R.panel(c, t, ctx); st = list(sh.get("st") or [])
    cue = lambda i, dflt: st[i] if i < len(st) else dflt
    c_real, c_coral, c_arena, c_cien = cue(0, 0.3), cue(1, 2.6), cue(2, 4.0), cue(3, 5.6)
    a0 = ease_out(prog(t, 0.0, 0.35))
    G.chip(c, 40, 252, "EN LA VIDA REAL · EL PEZ LORO", a0, 34, AMA)
    G.chip(c, 40, 322, "ILUSTRACIÓN", ease_out(prog(t, 0.2, 0.5)), 24, SAL)
    # el agua: una ventana azul con rayos de luz y el fondo de arena
    wx, wy, ww, wh = 70, 410, W - 140, 760
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(wx, wy, ww, wh), 40, 40), skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeXYWH(wx, wy, ww, wh), lin_grad(0, wy, 0, wy + wh, ["#1C8FB0", "#0B3550"], a=a0))
    for k in range(4):
        xx = wx + 120 + 230 * k + 40 * math.sin(t * 0.7 + k)
        draw_poly(c, [(xx, wy), (xx + 90, wy), (xx + 220, wy + wh), (xx + 60, wy + wh)], WHITE, 0.05 * a0)
    # la arena que se acumula: crece desde «arena» hasta el final
    g = ease_out(prog(t, c_arena + 0.3, d))
    sand_h = 40 + 150 * g; floor = wy + wh - 40
    sp = skia.Path(); sp.moveTo(wx, wy + wh); sp.lineTo(wx, floor)
    sp.quadTo(W / 2 + 120, floor - 2 * (sand_h - 40) - 10, wx + ww, floor); sp.lineTo(wx + ww, wy + wh); sp.close()
    c.drawPath(sp, paint("#E9D8B0", a0))
    cx_, cy_ = 300, wy + wh - 50
    _coral(c, cx_, cy_, a0, ease_out(prog(t, c_coral, c_coral + 0.15)))
    # el pez entra por la derecha, baja hasta la punta del coral, muerde y se aparta hacia arriba
    tipx, tipy = cx_ + 150, cy_ - 380          # punta de la rama derecha
    mouth = 210 * 0.85                           # del centro del pez a la punta del «pico»
    q_in = ease_io(prog(t, c_real, c_coral - 0.05)); q_out = ease_out(prog(t, c_coral + 0.15, c_coral + 1.0))
    fx = lerp(lerp(W + 260, tipx + mouth, q_in), 700, q_out)
    fy = lerp(lerp(wy + 200, tipy, q_in), wy + 230, q_out) + 12 * math.sin(t * 2.2)
    _parrotfish(c, fx, fy, 0.85, a0, t)
    # trocitos de coral al morder
    if c_coral <= t < c_coral + 0.7:
        q = prog(t, c_coral, c_coral + 0.7)
        for k in range(7):
            ang = k * 0.9; r_ = 30 + 120 * q
            circle(c, tipx + r_ * math.cos(ang), tipy + r_ * math.sin(ang) + 80 * q * q, 10, "#FF7F6E", 1 - q)
    # la arena que sale del pez y cae al fondo
    if t >= c_arena:
        for k in range(110):
            ts = c_arena + k * 0.04
            u = (t - ts) / 1.1
            if not (0 <= u < 1): continue
            sx = fx + 150 * 0.85 + 10 * math.sin(k * 1.7); sy = fy + 20
            ex = sx + 70 * math.sin(k * 2.3); ey = floor - (sand_h - 40) * 1.2
            circle(c, lerp(sx, ex, u), lerp(sy, ey, u * u), 7, "#F3E6C4", 0.95 * (1 - prog(u, 0.8, 1.0)))
    c.restore()
    rect(c, wx, wy, ww, wh, SAL, 0.25 * a0, r=40, stroke=4)
    # rótulos
    la = ease_out_back(prog(t, c_arena - 0.05, c_arena + 0.35), 1.6)
    if la > 0:
        yy = wy + wh + 95
        draw_text(c, "CORAL", 300, yy, "anton", 64, "#FF7F6E", clamp(la), align="center", tracking=3)
        draw_text(c, "→", W / 2, yy, "anton", 64, SAL, clamp(la), align="center")
        draw_text(c, "ARENA", W - 300, yy, "anton", 64, "#E9D8B0", clamp(la), align="center", tracking=3)
    ba = ease_out(prog(t, c_cien - 0.05, c_cien + 0.4))
    if ba > 0:
        fs = font("anton", 64); txt = "CIENTOS DE KILOS AL AÑO"; tw = text_w(txt, fs, 3) + 70; by = 1320
        c.save(); c.translate(W / 2, by + 50); c.scale(0.85 + 0.15 * ba, 0.85 + 0.15 * ba); c.translate(-W / 2, -(by + 50))
        rect(c, (W - tw) / 2, by, tw, 100, AMA, ba, r=16)
        draw_text(c, txt, W / 2, by + 74, "anton", 64, ASF, ba, align="center", tracking=3)
        draw_text(c, "POR CADA PEZ LORO GRANDE", W / 2, by + 150, "ovmonomd", 32, SAL, ba, align="center", tracking=3)
        c.restore()
R.GFX["reef3"] = g_reef

# ================================================================ guion, planos y sonido
EX = dict(exag=0.55, cfg=0.42)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

# ---------------------------------------------------------------- imagen: la foto de Cal en el móvil
beat("En GTA 6 hay una rivalidad que no se gana a tiros.", id="h1", tono="intriga", hold=0.05,
     shots=[Vs(164.17, 0.685, z=(1.0, 1.05), fy=0.45)],   # el plano empieza 0,25 s antes que la voz: 163,92 del original (el móvil aparece en 163,84)
     sb=dict(accion="Un móvil, al volante: un mensaje de Cal con su foto (camisa hawaiana) sosteniendo un pez loro enorme",
             plano="Vertical 9:16 (cx 0,685) sobre el móvil; acercamiento lento 1,00→1,05", camara="La de la partida",
             sonido="Notificación del móvil (efecto propio); música tropical baja",
             transicion="Sigue el mismo plano", objetivo="Frenar el scroll: una foto para presumir y una frase que no cuadra con GTA"))
# ---------------------------------------------------------------- contexto: el reto de Cal
beat("Cal, el amigo de Jason, pesca un pez loro de dos libras… y nos reta: «¡Supéralo!».", id="c1", tono="animada", hold=0.05,
     shots=[Vs(0, 0.685, cont=True, z=(1.05, 1.1), fy=0.45),
            Vs(173.7, 0.62, anchor="Supéralo", dt=0.99)],   # el mapa entra en la pausa, justo después de «¡Supéralo!» (el móvil se acaba en 173,6)
     sb=dict(accion="El mensaje sube: «Check it out! 2lbs!», la foto y «Parrotfish out the wazoo right here. Beat that!»; tarjeta «¡SUPÉRALO!» con el original; en la pausa, corte al mapa del juego",
             plano="El mismo plano (continuo), acercamiento 1,05→1,10", camara="La de la partida", sonido="Música tropical",
             transicion="Corte al mapa en la pausa tras «¡Supéralo!»", objetivo="Quién reta y qué hay en juego"))
# ---------------------------------------------------------------- desarrollo: el sitio, el reto y la salida en barca
beat("Nos marca el sitio… y el reto: un pez loro de más de dos libras. Así que salimos en barca.", id="d1", tono="animada", hold=0.05,
     shots=[Vs(176.45, 0.5, anchor="y el reto")],   # el mapa viene del bloque anterior
     sb=dict(accion="El mapa del juego (viene del bloque anterior): círculo morado en el mar y la ficha «CATCH A BIGGER FISH»; en «y el reto», la barca sale a toda velocidad",
             plano="Vertical (cx 0,62 · 0,50)", camara="La del mapa · la de la partida", sonido="Clic al abrir el mapa; motor y agua (efectos propios)",
             transicion="Corte en «y el reto»", objetivo="El objetivo, claro y medible"))
beat("Al llegar, nos concentramos… y los peces brillan bajo el agua.", id="d2", tono="intriga", hold=0.05,
     shots=[Vs(188.52, 0.5)],   # la barca ya parada; el «Focus» oscurece el agua en 191,0 (en «peces») y brillan los peces
     sb=dict(accion="En la proa con la caña; al activar «Focus» el agua se oscurece y aparecen manchas que brillan: los peces",
             plano="Vertical (cx 0,50)", camara="La de la partida", sonido="La música baja a calma; campanita al brillar",
             transicion="Corte al lanzamiento", objetivo="El truco visual del juego"))
beat("Lanzamos… y a esperar.", id="d3", tono="calma", hold=0.1,
     shots=[Vs(195.0, 0.44, sync=(195.0, "Lanzamos"))],
     sb=dict(accion="Lanza la caña desde la barca y espera con el sedal en el agua",
             plano="Vertical (cx 0,44)", camara="La de la partida", sonido="Silbido del lanzamiento y carrete",
             transicion="Corte en seco a la captura", objetivo="Un respiro antes del giro"))
# ---------------------------------------------------------------- cambio: la captura
beat("¡Y pica! Un pez loro de dos libras y nueve onzas. Y el de Cal pesaba dos.", id="ch", tono="sorpresa", hold=0.1,
     shots=[Vs(205.8, 0.42)],
     sb=dict(accion="El pez sale del agua colgado del sedal; luego lo levanta: un pez loro verde, azul y amarillo. El juego: «NEW RECORD · 2LB 9OZ»; tarjeta con el marcador Cal 2 lb · nosotros 2 lb 9 oz",
             plano="Vertical (cx 0,42) sobre el pez", camara="La de la partida", sonido="Chapuzón, carrete; la música sube",
             transicion="Sigue el mismo plano", objetivo="El giro: le ganamos por nueve onzas"))
# ---------------------------------------------------------------- recompensa: la foto y la respuesta
beat("Le hacemos una foto… se la mandamos a Cal… y contesta: «¡Ya verás!».", id="r1", tono="animada", hold=0.0,
     shots=[Vs(0, 0.42, cont=True),
            Vs(215.13, 0.675, anchor="contesta", dt=0.2)],   # el móvil solo dura 1,7 s en el original (cortes en 215,1 y 216,8)
     sb=dict(accion="Destello del modo foto y obturador; el móvil con nuestra foto («Now this is a parrotfish») y la respuesta de Cal: «WTF?! OK! JUST YOU WAIT!»",
             plano="El mismo plano (continuo) · móvil (cx 0,675)", camara="La de la partida",
             sonido="Obturador; notificación al llegar la respuesta", transicion="Corte en «contesta»",
             objetivo="La recompensa: la cara de Cal (por mensaje)"))
# ---------------------------------------------------------------- cierre: la vida real y la pregunta
beat("Y en la vida real, el pez loro hace algo increíble: muerde el coral… y lo convierte en arena. Uno grande puede producir cientos de kilos al año.",
     id="w1", tono="intriga", hold=0.15,
     shots=[Gx(None, "reef3", cues=["vida real", "coral", "arena", "cientos"], cap_y=1680, dt=-0.33)],   # entra en la pausa tras «¡Ya verás!»
     sb=dict(accion="Ilustración propia (rotulada «ILUSTRACIÓN»): un pez loro entra, muerde la punta de un coral y suelta arena que se acumula en el fondo; «CORAL → ARENA» y «CIENTOS DE KILOS AL AÑO»",
             plano="Gráfico a pantalla completa con la paleta del canal", camara="—", sonido="Mordisco; arena que cae; cambia la música (misterio)",
             transicion="Corte al atardecer", objetivo="La sorpresa final: un dato real que nadie espera de un minijuego"))
beat("¿Le ganarías tú a Cal? Dale {like|laik} y suscríbete a Sal y Asfalto.", id="cta", tono="animada", hold=0.35,
     shots=[Vs(182.0, 0.5), Vs(222.9, 0.5, anchor="Dale")],   # la barca a toda velocidad con la pregunta; el regreso al atardecer con la despedida
     sb=dict(accion="La barca sale a toda velocidad con la tarjeta «¿LE GANARÍAS?»; en «Dale», la barca vuelve al atardecer y aparece el botón «SAL Y ASFALTO · SUSCRÍBETE»",
             plano="Vertical (cx 0,50) · (cx 0,50)", camara="La de la partida", sonido="La música cierra", transicion="Fin",
             objetivo="Invitar a comentar y a suscribirse (sin enlazar ningún vídeo)"))

# ================================================================ efectos sincronizados con la imagen
SYNC = [(174.0, "tick", 0.3),            # el mapa
        (176.6, "splash", 0.25),         # la barca rompe una ola
        (190.95, "chime", 0.25),         # los peces brillan
        (195.25, "whoosh", 0.35), (195.7, "reel", 0.3),   # lanzamiento
        (205.85, "splash", 0.5), (206.4, "reel", 0.35),   # la captura
        (213.1, "shutter", 0.5),         # la foto
        (215.25, "phone", 0.45)]         # la respuesta de Cal

def sfx_fn(total, beats):
    class C: pass
    ctx = C(); ctx.V = VIDEO; ctx.tl = dict(beats=beats, total=total)
    R._T.clear(); T = table(ctx); out = []
    for S_, name, g in SYNC:
        t = src_to_t(S_, T["shots"])
        if t is not None: out.append((t, name, g))
        else: print(f"   [aviso] efecto {name} ({S_} s del original): ningún plano lo muestra")
    st = {b["id"]: b for b in beats}
    out.append((0.05, "phone", 0.4))                                  # el mensaje de Cal al empezar
    for sh in T["shots"]:
        if sh["src"] == "g:reef3" and sh.get("st"):
            out.append((sh["t0"] + sh["st"][1], "snap", 0.3))         # el mordisco al coral
            out.append((sh["t0"] + sh["st"][2], "water", 0.25))       # la arena que cae
    R._T.clear(); return out

# ================================================================ música: tropical que evoluciona; calma al esperar; misterio en la vida real
def music_fn(total, beats_tl):
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    A = audio.compose("tropical", total + 1.0, energy=[(0.0, 1), (st["c1"][0], 2), (st["d1"][0], 2), (st["ch"][0], 3),
                                                      (st["cta"][0], 2)], seed=6301)[:n]
    Cn = audio.compose("nature", total + 1.0, energy=[(0.0, 1), (st["d2"][0], 1)], seed=6302)[:n]
    Bm = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (st["w1"][0], 2)], seed=6303)[:n]
    t = np.arange(n) / SR
    def band(a, b, k=0.6):
        w = ((t >= a) & (t < b)).astype(float); kk = int(k * SR); return np.convolve(w, np.ones(kk) / kk, mode="same")
    wc = band(st["d2"][0] - 0.2, st["ch"][0])           # calma: concentrarse, lanzar y esperar
    wm = band(st["w1"][0] - 0.2, st["cta"][0])          # misterio: la vida real
    wa = np.clip(1 - wc - wm, 0, 1)
    env = np.ones(n); env[(t >= st["ch"][0] - 0.1) & (t < st["ch"][0] + 0.3)] = 0.35   # silencio corto antes de «¡Y pica!»
    k2 = int(0.2 * SR); env = np.convolve(env, np.ones(k2) / k2, mode="same")
    y = (A * wa[:, None] + Cn * wc[:, None] + Bm * wm[:, None]) * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VIDEO = rp.video("si3", FOLDER, "En GTA 6 hay una rivalidad que no se gana a tiros", "GTA 6 · EL RETO DE PESCA", "fish", "pesca", B, music_fn,
                 {"Primeros 3 s": "La foto de Cal presumiendo de pez en el móvil: «En GTA 6 hay una rivalidad que no se gana a tiros».",
                  "Mitad": "El reto («un pez loro de más de dos libras»), los peces que brillan y la captura: 2 lb 9 oz.",
                  "Final": "Cal contesta «¡Ya verás!», el dato real del pez loro que fabrica arena y la pregunta «¿Le ganarías tú a Cal?».",
                  "Experiencia": "Un pique entre amigos contado como un pequeño duelo, con un final que se puede contar en la cena."},
                 overlay=overlay, cap_hl=AMA, pause_mul=0.9, tail_cut=0.12, tail=0.3,
                 game_audio=None, game_audio_stems=None, sfx_fn=sfx_fn, sfx_gain=0.7, music_gain=0.32,
                 src_names={VID: "IGN · guía en vídeo de la pesca en GTA 6"},
                 format="Short (9:16, 1080×1920, 30 fps) · imágenes de GTA 6 con efectos y música propios (el original no trae sonido del juego aprovechable)")

def thumbnail(c):
    """Portada: el pez loro recién pescado; una sola idea, sin el resultado."""
    import subprocess, os
    out = f"{rp.SCR}/si3_portada_bg.png"
    if not os.path.exists(out):
        path, loc = MZ.locate_v(VID, 210.5, 0.42)[:2]
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{loc:.3f}", "-i", path, "-frames:v", "1", out], check=True)
    rp.portada(c, out, ["UNA RIVALIDAD", "SIN DISPAROS"], hl=(1,), sizes=[128, 128], z=1.05, fy=0.35, lead=1.15)
