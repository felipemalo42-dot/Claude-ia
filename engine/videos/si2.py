"""SHORT_INDEPENDIENTE_GTA6_02 — «En GTA 6 alguien apuntó la clave… al lado de la caja fuerte» (9:16, 1080×1920, 30 fps).

Short independiente: no promociona ni continúa ningún vídeo largo. Una sola promesa: la clave de la caja fuerte de la bolera
no está en la bolera… y para encontrarla hay que seguir la pista de una libreta.

Microhistoria (imagen → contexto → desarrollo → cambio → recompensa → cierre):
- imagen: una mano teclea en el teclado de una caja fuerte;
- contexto: la caja está en una bolera abandonada (letrero «BOWL · KINGPIN · CLOSING DOWN») que usa una banda (el mapa
  del juego: «Kolt & Associates have a pill operation hidden in the abandoned Kingpin Bowling alley» — no se nombra la
  droga);
- desarrollo: en la oficina, una libreta con tres claves tachadas y la nota «Stop writing this stuff down right by the safe!
  … Or go see Kade at the docks, he got the list»; vamos a los muelles y nos colamos en el astillero (Brooks Boatworks, el
  membrete de la libreta) saltando la valla;
- cambio: en un tráiler está la lista: tres cajas fuertes y tres claves (6823 astillero · 6969 motel · 0300 bolera; el
  juego las apunta en el mapa: «Safe code: 0300»);
- recompensa: de vuelta en la bolera, por el tejado y con un guardia fuera de combate, se teclea la clave: dinero en
  efectivo y «Stealth Bonus» (bonus por sigilo). No se dice cuánto dinero: la cifra no se ve en la imagen;
- cierre: el paralelo real (la foto de la agencia de emergencias de Hawái con una contraseña en un pósit, viral en enero de
  2018 tras la falsa alerta de misil; la agencia confirmó que era real) y la pregunta: quedan dos claves en la lista.

Material: recortes verticales 4K de la guía en vídeo de IGN sobre la caja fuerte de la bolera Kingpin (3--JEQYRQDI;
partida posterior al lanzamiento) a 30 fps reales (si_mez.py recorta y escala; en el mapa,
SI_DUPFILL=1 sustituye las imágenes repetidas sueltas por una intermedia entre sus vecinas). Ventanas en si2v_windows.json;
encuadre 2.0 = paneo de la caja abierta a los bolos y al «Stealth Bonus». Se evitan los rótulos añadidos por la guía
(círculos y flechas rosas en 44, 72-73,5, 109,7-112 y 172-173,5 s).
Sonido: el original no trae sonido del juego aprovechable (solo la voz del narrador y música de fondo), así que no se usa:
música original que evoluciona (noir → tensión → misterio) y efectos propios sincronizados con la imagen.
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
VID = "3--JEQYRQDI"
D.AUTHOR[VID] = "IGN"
D.THEMES["bolera"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1=MAR, glow2="#0B4F4B", chap="BOLERA")
FOLDER = "SHORT_INDEPENDIENTE_GTA6_02"

def Vs(T, cx, anchor=None, **k):
    """Recorte vertical de la guía: segundo T del original y encuadre cx (debe coincidir con una ventana de si2v_windows.json)."""
    return dict(anchor=anchor, src=f"v:{VID}@{T}@{cx}", **k)
def Gx(anchor, kind, **k): return dict(anchor=anchor, src=f"g:{kind}", **k)

# ================================================================ tabla de planos: rp.table (end_at, cont) + sync
# sync=(S, «palabra»): el segundo S del original cae justo al empezar esa palabra. Se recalcula el inicio del plano.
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

# Tarjetas propias sobre la imagen. Los textos del juego van traducidos y con el original debajo (no se presentan como captura).
CARDS = [
    dict(on="c1:bolera", off="c1:end", kind="chip", y=1120, kick="PORT GELLHORN", text="KINGPIN BOWLING", col=AMA),
    dict(on="d2:Deja", off="d2:Ve", kind="quote", y=300, kick="LA NOTA DE LA LIBRETA · TEXTO DEL JUEGO",
         text="¡Deja de apuntar esto al lado de la caja fuerte!", orig="«Stop writing this stuff down right by the safe!»"),
    dict(on="d2:Ve", off="d2:end", kind="quote", y=300, kick="LA NOTA DE LA LIBRETA · TEXTO DEL JUEGO",
         text="…o ve a ver a Kade a los muelles: él tiene la lista.", orig="«…Or go see Kade at the docks, he got the list»"),
    dict(on="ch:tres cajas", off="ch:La de", kind="list", y=300, kick="LA LISTA DEL TRÁILER",
         rows=[("ASTILLERO", "6823"), ("MOTEL", "6969"), ("BOLERA", "0300")]),
    dict(on="ch:0300", off="ch:end", kind="chip", y=300, kick="CLAVE DE LA BOLERA", text="0300", col=AMA),
    dict(on="r2:sigilo", off="r2:end", kind="chip", y=1120, kick="EL JUEGO: «STEALTH BONUS»", text="BONUS POR SIGILO", col=AMA),
    dict(on="cta:Cuál", off="cta:Dale", kind="chip", y=300, kick="TÚ DECIDES", text="¿CUÁL ABRES?", col=AMA),
]
_CT = {}
def _card_times(ctx):
    if not _CT:
        starts = table(ctx)["starts"]
        for i, cd in enumerate(CARDS):
            t0, t1 = _cue_t(ctx.tl, cd["on"]) - 0.05, _cue_t(ctx.tl, cd["off"]) + 0.35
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
    if cd["kind"] == "list":   # la lista: tres filas (lugar · clave) que entran una a una, como apuntadas a mano
        n = len(cd["rows"]); hh = 96 + 110 * n
        c.save(); c.translate(W / 2, y + hh / 2); c.scale(0.92 + 0.08 * aa, 0.92 + 0.08 * aa); c.translate(-W / 2, -(y + hh / 2))
        rect(c, 98, y + 12, W - 180, hh, "#000000", 0.45 * aa, r=28, blur=12)
        rect(c, 90, y, W - 180, hh, SAL, 0.96 * aa, r=28); rect(c, 90, y, W - 180, 14, ROJO, aa, r=6)
        draw_text(c, cd["kick"], W / 2, y + 66, "ovmonomd", 30, "#5A5F66", aa, align="center", tracking=3)
        for j, (lugar, cod) in enumerate(cd["rows"]):
            q = ease_out(prog(gt, t0 + 0.25 + 0.3 * j, t0 + 0.55 + 0.3 * j)) * aa
            if q <= 0: continue
            yy = y + 96 + 110 * j
            line(c, 140, yy + 98, W - 140, yy + 98, "#C9C4B8", q, w=2)
            draw_text(c, lugar, 150, yy + 76, "anton", 64, ASF, q, tracking=2)
            col = ROJO if cod == "0300" else ASF
            draw_text(c, cod, W - 150, yy + 80, "marker", 76, col, q, align="right", tracking=4)
        c.restore(); return
    lines = wrap(cd["text"], "dmserifi", 54, W - 220); ol = wrap(cd["orig"], "intersb", 30, W - 220)
    hh = 104 + 64 * len(lines) + 22 + 40 * len(ol)
    c.save(); c.translate(W / 2, y + hh / 2); c.scale(0.92 + 0.08 * aa, 0.92 + 0.08 * aa); c.translate(-W / 2, -(y + hh / 2))
    rect(c, 78, y + 12, W - 140, hh, "#000000", 0.45 * aa, r=28, blur=12)
    rect(c, 70, y, W - 140, hh, ASF, 0.9 * aa, r=28); rect(c, 70, y, 10, hh, AMA, aa, r=4)
    draw_text(c, cd["kick"], 112, y + 56, "ovmonomd", 28, AMA, aa, tracking=2)
    for j, ln in enumerate(lines): draw_text(c, ln, 112, y + 120 + j * 64, "dmserifi", 54, SAL, aa)
    for j, ln in enumerate(ol): draw_text(c, ln, 112, y + 120 + len(lines) * 64 + 12 + j * 40, "intersb", 30, "#9EA3AA", aa)
    c.restore()

def _icon_safe(c, p, acc):
    """Icono de la cabecera: una caja fuerte (puerta, rueda y bisagras)."""
    rect(c, 78, 134, 66, 70, acc, p, r=8, stroke=5)
    rect(c, 86, 142, 50, 54, acc, 0.25 * p, r=4)
    circle(c, 111, 169, 13, acc, p, stroke=4)
    for k in range(4):
        ang = k * math.pi / 2 + 0.4
        line(c, 111, 169, 111 + 17 * math.cos(ang), 169 + 17 * math.sin(ang), acc, p, w=3)
    rect(c, 86, 204, 10, 6, acc, p, r=2); rect(c, 126, 204, 10, 6, acc, p, r=2)

def overlay(c, gt, ctx):
    T = table(ctx); import bisect
    i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]; TH = R.th(ctx); V = ctx.V
    p = 1.0   # la cabecera se ve desde el primer fotograma: sin sonido ya se sabe de qué va
    rect(c, 40, 120, W - 80, 104, INK, 0.78 * p, r=52)
    _icon_safe(c, p, TH["acc"])
    draw_text(c, V.get("header", ""), W - 90, 188, "anton", 50, TH["acc"], p, align="right", tracking=2)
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
def g_real(c, t, d, sh, ctx):
    """En la vida real (Hawái, 2018): la foto de una sala de control con una contraseña en un pósit pegado a una pantalla.
    No se reproduce la contraseña real (asteriscos). cues: 0 «vida real» · 1 «Hawái» · 2 «contraseña» · 3 «pósit»."""
    R.panel(c, t, ctx); st = list(sh.get("st") or [])
    cue = lambda i, dflt: st[i] if i < len(st) else dflt
    c_real, c_haw, c_pass, c_post = cue(0, 0.3), cue(1, 1.8), cue(2, 3.4), cue(3, 4.4)
    a0 = ease_out(prog(t, 0.0, 0.35))
    G.chip(c, 40, 252, "EN LA VIDA REAL · HAWÁI, 2018", a0, 34, AMA)
    G.chip(c, 40, 322, "ILUSTRACIÓN", ease_out(prog(t, 0.2, 0.5)), 24, SAL)
    # la «foto»: marco blanco que entra con un flash al decir «Hawái»
    pa = ease_out_back(prog(t, c_haw - 0.15, c_haw + 0.35), 1.3)
    if pa > 0:
        fx, fy, fw, fh = 110, 470, W - 220, 700
        c.save(); c.translate(W / 2, fy + fh / 2); c.rotate(-2.5 * clamp(pa)); c.scale(0.85 + 0.15 * clamp(pa), 0.85 + 0.15 * clamp(pa)); c.translate(-W / 2, -(fy + fh / 2))
        rect(c, fx + 10, fy + 14, fw, fh, "#000000", 0.5, r=6, blur=14)
        rect(c, fx, fy, fw, fh, "#F7F5EF", 1, r=6)
        ix, iy, iw, ih = fx + 26, fy + 26, fw - 52, fh - 120
        rect(c, ix, iy, iw, ih, "#1C2228", 1, r=2)
        # sala: dos pantallas grandes al fondo y una mesa
        for k in range(3):
            rect(c, ix + 40 + k * 260, iy + 40, 220, 130, "#2E5A6E", 0.9, r=6)
            for j in range(4): rect(c, ix + 56 + k * 260, iy + 60 + j * 26, 140 - 20 * j, 10, "#7FB3C8", 0.6, r=3)
        rect(c, ix, iy + ih - 120, iw, 120, "#3A3F47", 1)
        # el monitor del primer plano, con el pósit en el borde
        mx, my, mw, mh = ix + 220, iy + 210, 420, 260
        rect(c, mx - 14, my - 14, mw + 28, mh + 28, "#0E1114", 1, r=12)
        rect(c, mx, my, mw, mh, "#3C7FA0", 1, r=4)
        for j in range(5): rect(c, mx + 24, my + 26 + j * 38, mw - 80 - 30 * (j % 2), 14, "#BFE0EE", 0.7, r=4)
        rect(c, mx + mw / 2 - 30, my + mh + 14, 60, 50, "#0E1114", 1)
        draw_text(c, "AGENCIA DE EMERGENCIAS DE HAWÁI", fx + fw / 2, fy + fh - 40, "ovmonomd", 30, "#3A3F47", 1, align="center", tracking=2)
        # pósit amarillo: aparece con «contraseña» y se resalta con «pósit»
        q = ease_out_back(prog(t, c_pass - 0.1, c_pass + 0.3), 1.8)
        if q > 0:
            px, py = mx + mw - 70, my + mh - 120
            c.save(); c.translate(px + 75, py + 75); c.rotate(8); c.scale(clamp(q) * (1 + 0.15 * pulse(t, 0.9) * prog(t, c_post, c_post + 0.2)), clamp(q)); c.translate(-(px + 75), -(py + 75))
            rect(c, px + 6, py + 8, 150, 150, "#000000", 0.35, r=4, blur=6)
            rect(c, px, py, 150, 150, "#FFE45C", 1, r=4)
            draw_text(c, "clave:", px + 16, py + 56, "caveat", 40, "#2A2F36", 1)
            draw_text(c, "••••••", px + 16, py + 106, "caveat", 44, "#2A2F36", 1)
            c.restore()
            r_ = ease_out(prog(t, c_post, c_post + 0.45))
            if r_ > 0: circle(c, px + 75, py + 75, 70 + 50 * r_, ROJO, r_, stroke=8)
        c.restore()
        fl = 1 - prog(t, c_haw, c_haw + 0.35)
        if 0 < fl < 1: rect(c, 0, 0, W, H, WHITE, 0.55 * fl)
    la = ease_out(prog(t, c_post + 0.3, c_post + 0.7))
    if la > 0:
        fs = font("anton", 52); tw = text_w("UNA CONTRASEÑA EN UN PÓSIT", fs, 3) + 60
        rect(c, (W - tw) / 2, 1250, tw, 84, ROJO, la, r=14)
        draw_text(c, "UNA CONTRASEÑA EN UN PÓSIT", W / 2, 1310, "anton", 52, WHITE, la, align="center", tracking=3)
R.GFX["real2"] = g_real

# ================================================================ guion, planos y sonido
EX = dict(exag=0.55, cfg=0.42)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

# ---------------------------------------------------------------- imagen: el teclado de la caja fuerte
beat("Alguien en GTA 6 apuntaba la clave de esta caja fuerte… al lado de la caja fuerte.", id="h1", tono="intriga", hold=0.1,
     shots=[Vs(202.12, 0.56)],   # el plano empieza 0,25 s antes que la voz: arranca en 201,87 del original (justo tras el corte)
     sb=dict(accion="En una oficina en penumbra, la protagonista se agacha ante una caja fuerte negra (en la estantería, dos bolos) y la cámara entra al teclado: su dedo pulsa las teclas",
             plano="Vertical 9:16 (cx 0,56): la caja y su teclado", camara="La de la partida", sonido="Pitidos de teclado propios; música noir baja",
             transicion="Corte seco al letrero", objetivo="Frenar el scroll: una caja fuerte y una frase que no cuadra"))
# ---------------------------------------------------------------- contexto: la bolera
beat("Está en una bolera abandonada… que usa una banda.", id="c1", tono="calma", hold=0.05,
     shots=[Vs(19.95, 0.6),
            Vs(167.1, 3.0, anchor="que usa")],
     sb=dict(accion="La protagonista camina hacia el letrero oxidado «BOWL · KINGPIN · BAR AND LOUNGE · PRO SHOP · CLOSING DOWN»; en «que usa una banda», dentro, un matón de la banda se le acerca y pelean",
             plano="Vertical (cx 0,60) sobre el letrero · el almacén con un paneo corto del matón (0,66) a la pelea (0,50)", camara="La de la partida", sonido="Música noir",
             transicion="Corte a la oficina", objetivo="Dónde estamos, en una imagen"))
# ---------------------------------------------------------------- desarrollo: la libreta y la nota
beat("En la oficina hay una libreta… con tres claves tachadas.", id="d1", tono="intriga", hold=0.05,
     shots=[Vs(27.45, 0.52),
            Vs(33.62, 0.51, anchor="tachadas")],
     sb=dict(accion="La protagonista entra agachada en la oficina y se acerca al escritorio; primer plano de la libreta: «THE SAFE CODE IS NOW» y tres números tachados",
             plano="Vertical (cx 0,52) · libreta (cx 0,51)", camara="La de la partida", sonido="Papel al coger la libreta",
             transicion="Corte en «tres claves»", objetivo="La pista: alguien cambia la clave… y la apunta al lado"))
beat("Y una nota: «¡Deja de apuntar esto al lado de la caja fuerte! Ve a ver a Kade a los muelles: él tiene la lista».", id="d2", tono="animada", hold=0.1,
     shots=[Vs(134.3, 0.42)],
     sb=dict(accion="Dentro de la bolera, en una sala con luz azul, la protagonista avanza agachada entre mesas; tarjetas con la nota traducida (y el original)",
             plano="Vertical (cx 0,42)", camara="La de la partida", sonido="La música sube un punto: humor",
             transicion="Corte a los muelles", objetivo="El chiste y el siguiente paso de la historia"))
beat("Así que fuimos a los muelles… y nos colamos en el astillero.", id="d3", tono="animada", hold=0.05,
     shots=[Vs(46.8, 0.4),
            Vs(58.4, 0.42, anchor="nos colamos", sync=(61.4, "astillero"))],
     sb=dict(accion="Atardecer en el astillero (el de la libreta): la protagonista se agacha frente a la nave; después trepa la valla azul y salta dentro",
             plano="Vertical (cx 0,40 · 0,42)", camara="La de la partida", sonido="Golpe sordo al caer tras la valla; la música pasa a tensión",
             transicion="Corte en «nos colamos»", objetivo="Sigilo: la historia se mueve"))
# ---------------------------------------------------------------- cambio: la lista
beat("Dentro de un tráiler está la lista: tres cajas fuertes, tres claves. La de la bolera: {0300|cero, tres, cero, cero}.", id="ch", tono="sorpresa", hold=0.15,
     shots=[Vs(93.7, 0.42),
            Vs(101.2, 0.42, anchor="tres cajas"),
            Vs(123.05, 0.665, anchor="La de", z=(1.15, 1.2), fy=0.42)],
     sb=dict(accion="Sube la escalera del tráiler y entra; dentro, entre pantallas, registra el escritorio. Tarjeta «LA LISTA DEL TRÁILER» (astillero 6823 · motel 6969 · bolera 0300). Después, el mapa del juego con la ficha «KINGPIN BOWLING · Safe code: 0300»",
             plano="Vertical (cx 0,42) · mapa (cx 0,665) ampliado 1,15→1,2 sobre la ficha", camara="La de la partida",
             sonido="Clic al aparecer la ficha del mapa", transicion="Corte en «La de la bolera»",
             objetivo="El giro: la clave nunca estuvo en la bolera"))
# ---------------------------------------------------------------- recompensa: la vuelta y la caja
beat("De vuelta en la bolera: por el tejado, un guardia fuera de combate… y la clave.", id="r1", tono="animada", hold=0.0,
     shots=[Vs(155.3, 0.48),
            Vs(197.45, 0.45, anchor="un guardia", sync=(199.0, "combate")),
            Vs(0, 0.56, anchor="clave", end_at=210.97)],   # sigue el teclado donde lo dejó el gancho (sin repetir imagen) y enlaza con la caja abierta
     sb=dict(accion="Sube la escalera de la pared trasera y corre por el tejado; dentro, agarra por la espalda a un guardia y lo deja fuera de combate; otra vez el teclado",
             plano="Vertical (cx 0,48 · 0,45 · 0,56)", camara="La de la partida",
             sonido="Golpe al noquear al guardia; pitidos del teclado", transicion="Cortes en «un guardia» y «y la clave»",
             objetivo="El camino de vuelta, rápido"))
beat("Se abre: dinero… y bonus por sigilo.", id="r2", tono="sorpresa", hold=0.15,
     shots=[Vs(211.0, 2.0)],
     sb=dict(accion="La puerta de la caja se abre; la protagonista recoge el dinero («CASH») y el encuadre se desliza hasta los bolos y el aviso «Stealth Bonus»",
             plano="Vertical con paneo (cx 0,56 → 0,80)", camara="La de la partida; paneo de encuadre de 0,8 s",
             sonido="Cerrojo, billetes y una campanita en «sigilo»", transicion="Corte al gráfico", objetivo="La recompensa"))
# ---------------------------------------------------------------- cierre: la vida real y la pregunta
beat("Y pasa en la vida real: en 2018 se viralizó una foto de la agencia de emergencias de Hawái… con una contraseña en un pósit.",
     id="w1", tono="intriga", hold=0.15,
     shots=[Gx(None, "real2", cues=["vida real", "Hawái", "contraseña", "pósit"])],
     sb=dict(accion="Ilustración propia (rotulada «ILUSTRACIÓN»): una foto de una sala de control entra con un flash; en el monitor aparece un pósit amarillo con una clave tapada (••••••) y se marca con un círculo rojo",
             plano="Gráfico a pantalla completa con la paleta del canal", camara="—", sonido="Disparo de cámara en «Hawái»; cambia la música (misterio)",
             transicion="Corte al mapa", objetivo="La sorpresa final: no es un invento del juego"))
beat("La lista trae dos claves más. ¿Cuál abrirías tú? Dale {like|laik} y suscríbete a Sal y Asfalto.", id="cta", tono="animada", hold=0.35,
     shots=[Vs(115.84, 0.665, z=(1.12, 1.16), fy=0.42)],
     sb=dict(accion="El mapa del juego: las fichas «Safe code: 6823» (los muelles) y «Safe code: 6969» (el motel); tarjeta «¿CUÁL ABRES?» y botón «SAL Y ASFALTO · SUSCRÍBETE»",
             plano="Vertical (cx 0,665), ampliado 1,12→1,16", camara="La del mapa",
             sonido="La música cierra", transicion="Fin",
             objetivo="Invitar a comentar y a suscribirse (sin enlazar ningún vídeo)"))

# ================================================================ efectos sincronizados con la imagen
SYNC = [(33.65, "paper", 0.5),          # coge la libreta
        (61.7, "impact", 0.3),          # cae al otro lado de la valla
        (116.9, "tick", 0.3), (119.9, "tick", 0.3), (123.5, "tick", 0.35),   # fichas del mapa
        (199.2, "hit", 0.45),           # guardia fuera de combate
        (211.4, "seal", 0.5),           # cerrojo de la caja
        (212.25, "chime", 0.3),         # «Stealth Bonus»
        (213.9, "cash", 0.5)]
KEYS = [205.9, 207.95, 209.65, 210.05]   # pulsaciones del teclado (s del original), medidas en una hoja a 5 fps del primer plano: 0 · 3 · 0 · 0

def sfx_fn(total, beats):
    class C: pass
    ctx = C(); ctx.V = VIDEO; ctx.tl = dict(beats=beats, total=total)
    R._T.clear(); T = table(ctx); out = []
    for S_, name, g in SYNC + [(k, "beep", 0.35) for k in KEYS]:
        t = src_to_t(S_, T["shots"])
        if t is not None: out.append((t, name, g))
        else: print(f"   [aviso] efecto {name} ({S_} s del original): ningún plano lo muestra")
    st = {b["id"]: b for b in beats}
    out.append((st["w1"]["start"] + 0.9, "shutter", 0.45))   # el «flash» de la foto (gráfico propio)
    R._T.clear(); return out

# ================================================================ música: noir que evoluciona; tensión al colarse; misterio en la vida real
def music_fn(total, beats_tl):
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    A = audio.compose("noir", total + 1.0, energy=[(0.0, 1), (st["c1"][0], 2), (st["d2"][0], 3), (st["ch"][0], 2), (st["r2"][0], 3),
                                                  (st["cta"][0], 2)], seed=6201)[:n]
    Tn = audio.compose("tension", total + 1.0, energy=[(0.0, 2), (st["d3"][0], 2), (st["r1"][0], 3)], seed=6202)[:n]
    Bm = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (st["w1"][0], 2)], seed=6203)[:n]
    t = np.arange(n) / SR
    def band(a, b, k=0.6):
        w = ((t >= a) & (t < b)).astype(float); kk = int(k * SR); return np.convolve(w, np.ones(kk) / kk, mode="same")
    wt = band(st["d3"][0] - 0.2, st["ch"][0]) + band(st["r1"][0] - 0.2, st["r2"][0])   # tensión: colarse y volver
    wm = band(st["w1"][0] - 0.2, st["cta"][0])                                          # misterio: la vida real
    wn = np.clip(1 - wt - wm, 0, 1)
    env = np.ones(n); env[(t >= st["ch"][0] - 0.1) & (t < st["ch"][0] + 0.6)] = 0.35   # respiro antes de la lista
    k2 = int(0.25 * SR); env = np.convolve(env, np.ones(k2) / k2, mode="same")
    y = (A * wn[:, None] + Tn * wt[:, None] + Bm * wm[:, None]) * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VIDEO = rp.video("si2", FOLDER, "En GTA 6 alguien apuntó la clave al lado de la caja fuerte", "GTA 6 · LA CAJA FUERTE", "safe", "bolera", B, music_fn,
                 {"Primeros 3 s": "Un dedo teclea en una caja fuerte: «Alguien en GTA 6 apuntaba la clave de esta caja fuerte… al lado de la caja fuerte».",
                  "Mitad": "La nota de la libreta («¡Deja de apuntar esto al lado de la caja fuerte!») y la lista del tráiler con tres claves.",
                  "Final": "La caja se abre, el paralelo real del pósit de Hawái y la pregunta «¿Cuál abrirías tú?».",
                  "Experiencia": "Un pequeño caso de detective: una pista lleva a otra hasta abrir la caja."},
                 overlay=overlay, cap_hl=AMA, pause_mul=0.86, tail_cut=0.12, tail=0.2,
                 game_audio=None, game_audio_stems=None, sfx_fn=sfx_fn, sfx_gain=0.7, music_gain=0.32,
                 src_names={VID: "IGN · guía en vídeo de la caja fuerte de la bolera Kingpin de GTA 6"},
                 format="Short (9:16, 1080×1920, 30 fps) · imágenes de GTA 6 con efectos y música propios (el original no trae sonido del juego aprovechable)")

def thumbnail(c):
    """Portada: la libreta con las claves tachadas; una sola idea, sin la clave."""
    import subprocess, os
    out = f"{rp.SCR}/si2_portada_bg.png"
    if not os.path.exists(out):
        path, loc = MZ.locate_v(VID, 34.6, 0.51)[:2]
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{loc:.3f}", "-i", path, "-frames:v", "1", out], check=True)
    rp.portada(c, out, ["LA CLAVE", "ESTABA AL LADO"], hl=(1,), sizes=[150, 118], z=1.1, fy=0.3, lead=1.15)
