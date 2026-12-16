"""SHORT_INDEPENDIENTE_GTA6 — «En GTA 6 puedes robar un banco sin entrar al banco» (9:16, 1080×1920, 30 fps).

Short independiente: no promociona ni continúa ningún vídeo largo. Una sola promesa: cómo se roba un cajero en GTA 6 sin
entrar al banco… y por qué casi siempre sale mal.

Microhistoria (imagen → contexto → desarrollo → cambio → recompensa → cierre):
- imagen: de noche, un cajero tirado en la carretera explota y suelta billetes;
- contexto: solo hace falta una camioneta con cabrestante; el taller lo vende «para trabajos con cajeros» (A winch with a
  steel hook and cable used for ATM jobs);
- desarrollo: se retrocede hasta un cajero de la calle, se le pega un explosivo, se acelera y el cajero sale de la pared;
  dentro hay billetes marcados (en ese robo, +$2,700 y +$1,260 en el marcador del juego);
- cambio: algunos fajos esconden un paquete de tinta; si explota, la pantalla se tiñe de rosa y el botín se arruina (el
  propio juego lo avisa: «Dye packs are often hidden in stacks of marked bills and will ruin your take when they detonate»);
- recompensa: el inhibidor de tinta del capítulo 3 (objetivo del juego «Pick up the dye pack jammer»), el perista que compra
  los billetes marcados y el paralelo real: los robos «hook and chain» de EE. UU. y los cajeros con tinta antirrobo;
- cierre: pregunta al espectador y suscripción al canal.
Sin spoilers de la historia: solo se nombra el capítulo en que llega el inhibidor (progresión, no trama).

Material: recortes verticales 4K de la guía en vídeo de IGN sobre los robos de cajeros (gCmnaPvU070, 30/11/2026; partida
posterior al lanzamiento). El original va a 25 fps (captura a 30 sin una de cada seis imágenes): si_mez.py devuelve cada
recorte a 30 fps reales rellenando solo las imágenes que faltan, sin cambiar la duración ni la velocidad. Ventanas en
siv_windows.json; encuadre 2.0 = paneo del taller (del cabrestante a su descripción).
Sonido: la fuente no trae sonido del juego aprovechable (solo la voz del narrador y una música de fondo constante, sin los
golpes de la partida), así que no se usa. En su lugar: música original que evoluciona y efectos propios sincronizados con
la imagen (explosión, metal que se arranca, motor, billetes, tinta). No se presentan como sonido del juego.
Sin créditos en pantalla (credit=False): van en la descripción y en el comentario fijado.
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
VID = "gCmnaPvU070"
D.AUTHOR[VID] = "IGN"
D.THEMES["cajero"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1=MAR, glow2="#0B4F4B", chap="CAJERO")
FOLDER = "SHORT_INDEPENDIENTE_GTA6"

def Vs(T, cx, anchor=None, **k):
    """Recorte vertical de la guía: segundo T del original y encuadre cx (debe coincidir con una ventana de siv_windows.json)."""
    return dict(anchor=anchor, src=f"v:{VID}@{T}@{cx}", **k)
def Gx(anchor, kind, **k): return dict(anchor=anchor, src=f"g:{kind}", **k)

# ================================================================ tabla de planos: rp.table (end_at, cont) + sync
# sync=(S, «palabra»): el segundo S del original cae justo al empezar esa palabra (la explosión con «sin», la chispa con
# «sale», el cabrestante con «cabrestante»…). Se recalcula el segundo de inicio del plano; la duración no cambia.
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

# Tarjetas propias sobre la imagen. Las citas del juego van con su traducción: el texto original se ve en la partida y aquí
# se lee grande y en español (no se presentan como captura).
CARDS = [
    dict(on="c2:taller", off="c2:end", kind="quote", y=300, kick="EN EL TALLER · TEXTO DEL JUEGO",
         text="Cabrestante con gancho y cable de acero, para trabajos con cajeros.",
         orig="«A winch with a steel hook and cable used for ATM jobs.»"),
    dict(on="r1:miles", off="r1:end", kind="chip", y=300, kick="EN ESTE ROBO", text="+ 3.960 $", col=AMA),
    dict(on="t1:esconden", off="t1:end", kind="quote", y=300, kick="AVISO DEL JUEGO",
         text="Los paquetes de tinta suelen ir escondidos entre los billetes marcados…",
         orig="«Dye packs are often hidden in stacks of marked bills…»"),
    dict(on="t2:arruinado", off="t2:end", kind="quote", y=300, kick="AVISO DEL JUEGO",
         text="…y arruinan el botín al explotar.",
         orig="«…and will ruin your take when they detonate.»"),
    dict(on="s1:capítulo", off="s1:end", kind="chip", y=300, kick="PROGRESO", text="CAPÍTULO 3", col=AMA),
    dict(on="s1:inhibidor", off="s1:end", kind="quote", y=510, kick="OBJETIVO DEL JUEGO",
         text="Recoge el inhibidor de tinta.", orig="«Pick up the dye pack jammer»"),
    dict(on="s2:vendes", off="s2:end", kind="chip", y=300, kick="SE VENDEN A", text="UN PERISTA", col=AMA),
    dict(on="cta:arriesgarías", off="cta:Dale", kind="chip", y=300, kick="TÚ DECIDES", text="¿TE ARRIESGARÍAS?", col=AMA),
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
            _CT[i] = (t0, min([t1] + nxt))   # ninguna tarjeta pasa al plano siguiente (p. ej. del perista a la ilustración)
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
    lines = wrap(cd["text"], "dmserifi", 54, W - 220); ol = wrap(cd["orig"], "intersb", 30, W - 220)
    hh = 104 + 64 * len(lines) + 22 + 40 * len(ol)
    c.save(); c.translate(W / 2, y + hh / 2); c.scale(0.92 + 0.08 * aa, 0.92 + 0.08 * aa); c.translate(-W / 2, -(y + hh / 2))
    rect(c, 78, y + 12, W - 140, hh, "#000000", 0.45 * aa, r=28, blur=12)
    rect(c, 70, y, W - 140, hh, ASF, 0.9 * aa, r=28); rect(c, 70, y, 10, hh, AMA, aa, r=4)
    draw_text(c, cd["kick"], 112, y + 56, "ovmonomd", 28, AMA, aa, tracking=2)
    for j, ln in enumerate(lines): draw_text(c, ln, 112, y + 120 + j * 64, "dmserifi", 54, SAL, aa)
    for j, ln in enumerate(ol): draw_text(c, ln, 112, y + 120 + len(lines) * 64 + 12 + j * 40, "intersb", 30, "#9EA3AA", aa)
    c.restore()

def _icon_atm(c, p, acc):
    """Icono de la cabecera: un cajero (pantalla, ranura y teclado)."""
    rect(c, 80, 136, 58, 80, acc, p, r=8, stroke=5)
    rect(c, 91, 148, 36, 22, acc, p, r=3)
    rect(c, 92, 180, 34, 5, acc, p, r=2)
    for i in range(2):
        for j in range(3): rect(c, 93 + j * 12, 192 + i * 10, 7, 6, acc, p, r=1)

def overlay(c, gt, ctx):
    T = table(ctx); import bisect
    i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]; TH = R.th(ctx); V = ctx.V
    p = 1.0   # la cabecera se ve desde el primer fotograma: sin sonido ya se sabe de qué va
    rect(c, 40, 120, W - 80, 104, INK, 0.78 * p, r=52)
    _icon_atm(c, p, TH["acc"])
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
    pulse = 1 + 0.04 * math.sin((gt - t0) * 7)
    c.save(); c.translate(x + w1 + 14 + w2 / 2, y + 55); c.scale(pulse, pulse); c.translate(-(x + w1 + 14 + w2 / 2), -(y + 55))
    rect(c, x + w1 + 14, y, w2, 110, ROJO, 1, r=55)
    draw_text(c, t2, x + w1 + 14 + w2 / 2, y + 79, "anton", 64, WHITE, 1, align="center", tracking=2)
    c.restore(); c.restore()

# ================================================================ gráfico: la vida real (ilustración propia, no captura)
def _truck(c, x, y, s, col, a):
    """Camioneta esquemática mirando a la izquierda: (x, y) = esquina inferior izquierda del chasis."""
    rect(c, x, y - 70 * s, 330 * s, 70 * s, col, a, r=10 * s)                      # caja y chasis
    draw_poly(c, [(x + 40 * s, y - 70 * s), (x + 70 * s, y - 140 * s), (x + 170 * s, y - 140 * s), (x + 180 * s, y - 70 * s)], col, a)
    rect(c, x + 82 * s, y - 128 * s, 76 * s, 48 * s, "#9FD8E6", 0.85 * a, r=6 * s)   # ventanilla
    for wx in (x + 70 * s, x + 260 * s):
        circle(c, wx, y + 6 * s, 38 * s, "#0B0C0E", a); circle(c, wx, y + 6 * s, 16 * s, "#6B6F76", a)

def _atm(c, x, y, w, h, a, door_dx=0.0, door_rot=0.0, door_a=1.0):
    rect(c, x, y, w, h, "#2A2F36", a, r=14); rect(c, x, y, w, h, SAL, a, r=14, stroke=5)
    rect(c, x + 26, y + 30, w - 52, 70, "#0F1A1A", a, r=6); draw_text(c, "ATM", x + w / 2, y + 82, "anton", 48, MAR, a, align="center", tracking=3)
    for i in range(3):
        for j in range(3): rect(c, x + 40 + j * 34, y + 128 + i * 26, 24, 16, "#B9B4A8", 0.8 * a, r=3)
    # puerta de la caja fuerte (abajo): es lo que arranca la cadena
    dx, dy, dw, dh = x + 18, y + h * 0.56, w - 36, h * 0.38
    c.save(); c.translate(dx + dw / 2 + door_dx, dy + dh / 2 + abs(door_dx) * 0.15); c.rotate(door_rot)
    rect(c, -dw / 2, -dh / 2, dw, dh, "#3A3F47", a * door_a, r=8); rect(c, -dw / 2, -dh / 2, dw, dh, AMA, a * door_a, r=8, stroke=4)
    circle(c, 0, 0, 22, AMA, a * door_a, stroke=4); c.restore()
    return (dx + dw / 2 + door_dx, dy + dh / 2 + abs(door_dx) * 0.15)

def g_real(c, t, d, sh, ctx):
    """En la vida real (EE. UU.): una camioneta arranca con una cadena la puerta de un cajero; después, billetes manchados por
    la tinta antirrobo. cues: 0 «vida real» · 1 «camioneta» · 2 «cadena» · 3 «tinta»."""
    R.panel(c, t, ctx); st = list(sh.get("st") or [])
    cue = lambda i, dflt: st[i] if i < len(st) else dflt
    c_real, c_cam, c_cad, c_tin = cue(0, 0.3), cue(1, 2.0), cue(2, 3.2), cue(3, 5.5)
    a0 = ease_out(prog(t, 0.0, 0.35))
    G.chip(c, 40, 252, "EN LA VIDA REAL · EE. UU.", a0, 34, AMA)
    G.chip(c, 40, 322, "ILUSTRACIÓN", ease_out(prog(t, 0.2, 0.5)), 24, SAL)
    # calle
    rect(c, 0, 1010, W, 8, "#3A3F47", a0)
    for k in range(8): rect(c, 40 + k * 140 - (t * 40) % 140, 1040, 70, 6, "#5A5F66", 0.6 * a0)
    # cajero a la derecha
    pa = ease_out_back(prog(t, c_real - 0.1, c_real + 0.35))
    pull = ease_in(prog(t, c_cad + 0.15, c_cad + 0.45)) if t > c_cad else 0.0
    fly = prog(t, c_cad + 0.45, c_cad + 1.4)
    door_dx = -60 * pull - 260 * ease_out(fly); door_rot = -35 * ease_out(fly)
    ax, ay, aw, ah = 690, 600, 300, 410
    c.save(); c.translate(0, (1 - pa) * 60)
    hook = _atm(c, ax, ay, aw, ah, clamp(pa), door_dx, door_rot)
    c.restore()
    # camioneta a la izquierda: entra con «camioneta» y tira al decir «cadena»
    pt = ease_out(prog(t, c_cam - 0.2, c_cam + 0.4))
    tx = lerp(-420, 60, pt) - 120 * ease_out(prog(t, c_cad + 0.15, c_cad + 1.2))
    if pt > 0:
        _truck(c, tx, 1004, 1.0, AMA, 1.0)
        # cadena: del enganche trasero a la puerta del cajero (floja, luego tensa)
        hx, hy = tx + 330, 960
        if t > c_cam + 0.3:
            ca = ease_out(prog(t, c_cam + 0.3, c_cam + 0.7)); ex, ey = lerp(hx, hook[0], ca), lerp(hy, hook[1], ca)
            sag = 60 * (1 - prog(t, c_cad, c_cad + 0.25)); n = 14
            pts = [(lerp(hx, ex, k / n), lerp(hy, ey, k / n) + sag * math.sin(math.pi * k / n)) for k in range(n + 1)]
            for k in range(n):
                line(c, pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], "#C9C4B8", 1, w=9)
                if k % 2 == 0: circle(c, pts[k][0], pts[k][1], 7, "#8A8F96", 1, stroke=3)
    # chispas al arrancar la puerta
    sp = prog(t, c_cad + 0.4, c_cad + 1.1)
    if 0 < sp < 1:
        rs = np.random.default_rng(5)
        for k in range(22):
            ang = rs.uniform(-2.6, -0.4); L = rs.uniform(40, 160) * sp; ox, oy = ax + aw * 0.5 - 40, ay + ah * 0.75
            line(c, ox + math.cos(ang) * L * 0.6, oy + math.sin(ang) * L * 0.6, ox + math.cos(ang) * L, oy + math.sin(ang) * L, AMA, 1 - sp, w=4)
    # tinta antirrobo: un fajo de billetes que se mancha
    q = ease_out_back(prog(t, c_tin - 0.35, c_tin + 0.1))
    if q > 0:
        bx, by = W / 2 - 230, 1090
        c.save(); c.translate(W / 2, by + 110); c.scale(clamp(q), clamp(q)); c.translate(-W / 2, -(by + 110))
        for k in range(4):
            rect(c, bx + k * 8, by + 30 - k * 14, 460, 190, "#CFE3C8", 1, r=12); rect(c, bx + k * 8, by + 30 - k * 14, 460, 190, "#7FA27A", 1, r=12, stroke=4)
        draw_text(c, "$", bx + 24 + 230, by - 12 + 130, "anton", 120, "#7FA27A", 1, align="center")
        ink = ease_out(prog(t, c_tin, c_tin + 0.7)); rs = np.random.default_rng(11)
        for k in range(14):
            ux, uy = rs.uniform(0.1, 0.9), rs.uniform(0.1, 0.9); rr = rs.uniform(28, 80) * ink
            circle(c, bx + 24 + 460 * ux, by - 12 + 190 * uy, rr, MAR, 0.85)
        c.restore()
        la = ease_out(prog(t, c_tin + 0.3, c_tin + 0.6)); fs = font("anton", 52); tw = text_w("TINTA ANTIRROBO", fs, 3) + 60
        rect(c, (W - tw) / 2, by + 250, tw, 84, MAR, la, r=14)
        draw_text(c, "TINTA ANTIRROBO", W / 2, by + 310, "anton", 52, WHITE, la, align="center", tracking=3)

def ease_in(x): return x * x
R.GFX["real"] = g_real

# ================================================================ guion, planos y sonido
EX = dict(exag=0.55, cfg=0.42)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

# ---------------------------------------------------------------- imagen (0-4 s): el cajero que explota en la carretera
# Tiempos de los planos medidos sobre la voz definitiva (timeline.json): dt = instante del corte − inicio de la frase.
beat("En GTA 6 puedes robar un banco… sin entrar al banco.", id="h1", tono="intriga", hold=0.1,
     shots=[Vs(13.2, 0.5, sync=(15.86, "entrar"), z=(1.0, 1.06), gamma=0.8)],
     sb=dict(accion="De noche, en una carretera, un cajero arrancado está tirado en el asfalto; el personaje se aleja de él y el cajero explota con chispas y billetes",
             plano="Vertical 9:16 (cx 0,50): el personaje delante, el cajero detrás; acercamiento lento 1,00→1,06",
             camara="La de la partida; sombras aclaradas (gamma 0,8)", sonido="Explosión propia sincronizada con el fogonazo, justo en «entrar»; música de tensión arriba",
             transicion="Corte seco a la camioneta", objetivo="Frenar el scroll: un cajero que explota en medio de la calle se entiende sin sonido"))
# ---------------------------------------------------------------- contexto (4-11 s): la camioneta, el cabrestante y lo que dice el taller
beat("Solo necesitas una camioneta con cabrestante.", id="c1", tono="calma", hold=0.05,
     shots=[Vs(57.6, 0.7, dt=-0.64),
            Vs(62.48, 2.0, dt=1.36)],
     sb=dict(accion="La camioneta de Yasmani de día, por detrás: en el paragolpes, el cabrestante con su gancho; después, en el taller, el menú de remolque cambia el enganche por el cabrestante y el encuadre se desliza hasta su descripción",
             plano="Vertical (cx 0,70) sobre la parte trasera · taller: paragolpes (cx 0,45) y paneo suave a la izquierda hasta el texto (cx 0,158)",
             camara="La de la partida; paneo de encuadre de 0,75 s en el taller", sonido="Clic de menú al aparecer el cabrestante (en «cabrestante»); aire suave en el paneo",
             transicion="Corte de la calle al taller", objetivo="Qué hace falta: algo que se compra en el juego"))
beat("Y el taller lo vende así: «para trabajos con cajeros».", id="c2", tono="intriga", hold=0.1,
     shots=[Vs(141.45, 0.66, dt=0.07),
            Vs(65.58, 0.63, dt=2.52)],
     sb=dict(accion="Una camioneta amarilla junto a la fachada con el cajero «ATM»; después, la camioneta del atardecer retrocede hacia el cajero de una gasolinera. Tarjeta con el texto del taller traducido",
             plano="Vertical (cx 0,66): camioneta y cajero «ATM» · gasolinera (cx 0,63) con el cajero de marco rojo",
             camara="La de la partida", sonido="Música baja; la tarjeta entra con un golpe suave",
             transicion="Corte durante la cita", objetivo="El detalle que lo hace creíble: el juego lo dice tal cual"))
# ---------------------------------------------------------------- desarrollo (11-20 s): el método
beat("Retrocedes hasta un cajero de la calle, le pegas un explosivo… y aceleras.", id="d1", tono="animada", hold=0.0,
     shots=[Vs(156.97, 0.42, anchor="le pegas", sync=(157.75, "explosivo")),
            Vs(167.915, 0.57, anchor="y aceleras", sync=(169.9, "sale"))],
     sb=dict(accion="La camioneta sigue retrocediendo hasta el cajero de la gasolinera; el personaje, frente a un cajero «ATM» de una calle de Vice City, le pega una carga; vuelve a la camioneta amarilla y arranca",
             plano="Gasolinera (cx 0,63) · cajero de frente con el letrero «ATM» (cx 0,42) · camioneta amarilla y fachada con el cajero (cx 0,57)",
             camara="La de la partida", sonido="Motor propio que acelera en «aceleras»; la música sube",
             transicion="Cortes en «le pegas» y «y aceleras»", objetivo="El paso a paso, en tres imágenes"))
beat("Y el cajero sale arrancado de la pared.", id="d2", tono="sorpresa", hold=0.1,
     sb=dict(accion="El cajero salta de la pared con una lluvia de chispas mientras la camioneta tira de él",
             plano="El mismo plano (cx 0,57): la camioneta abajo, el cajero arrancado arriba a la derecha", camara="La de la partida",
             sonido="Metal que se arranca, sincronizado con las chispas, en «sale»", transicion="Corte a la recogida",
             objetivo="La primera recompensa visual: cómo sale el cajero"))
beat("Adentro hay fajos de billetes marcados: miles de dólares.", id="r1", tono="animada", hold=0.1,
     shots=[Vs(176.83, 0.36, sync=(179.3, "miles"))],
     sb=dict(accion="el personaje corre hacia el cajero destrozado en medio de la calle y recoge los fajos; el marcador del juego suma +$2,700 y +$1,260; tarjeta «EN ESTE ROBO: + 3.960 $»",
             plano="Vertical (cx 0,36): el personaje y el cajero abierto en el asfalto", camara="La de la partida",
             sonido="Billetes (propio) al recogerlos", transicion="Corte a la noche", objetivo="Cuánto se gana: miles"))
# ---------------------------------------------------------------- cambio (25-34 s): la tinta
beat("Pero ojo: algunos fajos esconden un paquete de tinta.", id="t1", tono="intriga", hold=0.05,
     shots=[Vs(17.5, 0.45, gamma=0.85)],
     sb=dict(accion="De noche, el cajero del principio ya abierto: el personaje se acerca y recoge los fajos a la luz de los faros; tarjeta con la primera mitad del aviso del juego traducido",
             plano="Vertical (cx 0,45), el personaje junto al cajero", camara="La de la partida (sombras aclaradas)",
             sonido="La música cae casi a cero: suspense", transicion="Corte seco a rosa", objetivo="El giro: el botín puede tener trampa"))
beat("Si explota, todo se tiñe de rosa… y el botín queda arruinado.", id="t2", tono="sorpresa", hold=0.15,
     shots=[Vs(30.1, 0.5, dt=-0.12),
            Vs(31.1, 0.5, dt=0.48, z=(1.08, 1.14))],
     sb=dict(accion="En plena huida de noche estalla la tinta: la imagen se vuelve rosa; repetición en cámara lenta (del propio juego) de la camioneta volcando; tarjeta con la segunda mitad del aviso",
             plano="Vertical (cx 0,50); la cámara lenta ampliada 1,08→1,14 para dejar fuera las franjas negras",
             camara="La de la partida", sonido="Estallido de tinta propio en el corte a rosa; la música vuelve con fuerza",
             transicion="Corte seco en «Si explota»", objetivo="El momento más visual: la trampa"))
# ---------------------------------------------------------------- recompensa (34-53 s): la solución, el perista y la vida real
beat("La solución llega en el {capítulo 3|capítulo tres}: un inhibidor que no deja que la tinta explote.", id="s1", tono="calma", hold=0.1,
     shots=[Vs(125.96, 0.5, sync=(128.6, "inhibidor"))],
     sb=dict(accion="Sala con pantallas de la banda; en «inhibidor» aparece el objetivo del juego: «Pick up the dye pack jammer»; tarjetas «CAPÍTULO 3» y el objetivo traducido",
             plano="Vertical (cx 0,50)", camara="La de la partida", sonido="Clic al aparecer el objetivo; música más tranquila",
             transicion="Corte al perista", objetivo="Recompensa: cómo se evita la trampa (progreso, sin trama)"))
beat("Y los billetes marcados se los vendes a un perista.", id="s2", tono="calma", hold=0.1,
     shots=[Vs(88.52, 0.55, z=(1.2, 1.24), fy=0.1)],
     sb=dict(accion="La oficina de Yasmani, el perista: él en su escritorio y el personaje de pie",
             plano="Vertical (cx 0,55), ampliado 1,2 y desplazado arriba para dejar fuera los subtítulos del juego", camara="La de la partida",
             sonido="Música", transicion="Corte al gráfico", objetivo="Cerrar el método: qué se hace con los billetes"))
beat("Y esto nos llamó la atención: en la vida real pasa algo parecido. Hay ladrones que revientan cajeros con una camioneta y una cadena… y cajeros que se defienden con tinta.",
     id="w1", tono="intriga", hold=0.15,
     shots=[Gx(None, "real", dt=-0.36, cues=["vida real", "camioneta", "cadena", "tinta"])],
     sfx=[("w:cadena", "tear", 0.45)],
     sb=dict(accion="Ilustración propia (rotulada «ILUSTRACIÓN»): una camioneta arranca con una cadena la puerta de un cajero; después, un fajo de billetes se mancha de tinta antirrobo",
             plano="Gráfico a pantalla completa con la paleta del canal", camara="—", sonido="Cambia la música (misterio); tirón de metal en «cadena»",
             transicion="Corte al cierre", objetivo="La sorpresa final: no es un invento del juego"))
# ---------------------------------------------------------------- cierre (53-59 s)
beat("¿Te arriesgarías sin el inhibidor? Dale {like|laik} y suscríbete a Sal y Asfalto.", id="cta", tono="animada", hold=0.35,
     shots=[Vs(189.1, 0.55),
            Vs(191.45, 0.4, dt=1.9)],
     sb=dict(accion="el personaje camina por una acera hacia un cajero «ATM» de pared; corte a su selfi delante del cajero, con el gesto de «todo tranquilo»; tarjeta «¿TE ARRIESGARÍAS?» y botón «SAL Y ASFALTO · SUSCRÍBETE»",
             plano="Vertical (cx 0,55) con el cajero a la derecha · selfi (cx 0,40), la cara del personaje arriba", camara="La de la partida (andando y en modo selfi)",
             sonido="La música cierra", transicion="Corte en «Dale»; fin",
             objetivo="Invitar a comentar y a suscribirse (sin enlazar ningún vídeo)"))

# ================================================================ efectos sincronizados con la imagen
SYNC = [(15.86, "boom", 0.45),          # la explosión del cajero en la carretera
        (63.44, "tick", 0.35),          # aparece el cabrestante en el menú del taller
        (63.8, "whoosh", 0.18),         # paneo a la descripción
        (168.9, "rev", 0.35),           # la camioneta acelera
        (169.88, "tear", 0.4),         # el cajero sale de la pared
        (179.3, "cash", 0.55), (180.4, "cash", 0.45),   # el personaje recoge los fajos
        (20.45, "cash", 0.4),           # de noche, los fajos
        (30.1, "spray", 0.6),          # estalla la tinta
        (33.6, "impact", 0.35),         # la camioneta vuelca (cámara lenta)
        (128.6, "tick", 0.3)]           # aparece el objetivo del inhibidor

def sfx_fn(total, beats):
    class C: pass
    ctx = C(); ctx.V = VIDEO; ctx.tl = dict(beats=beats, total=total)
    R._T.clear(); T = table(ctx); out = []
    for S_, name, g in SYNC:
        t = src_to_t(S_, T["shots"])
        if t is not None: out.append((t, name, g))
        else: print(f"   [aviso] efecto {name} ({S_} s del original): ningún plano lo muestra")
    R._T.clear(); return out

# ================================================================ música: tensión que evoluciona; misterio en la vida real
def music_fn(total, beats_tl):
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    A = audio.compose("tension", total + 1.0, energy=[(0.0, 3), (st["c1"][0], 1), (st["c2"][0], 2), (st["d1"][0], 2), (st["d2"][0], 3),
                                                     (st["r1"][0], 3), (st["t1"][0], 1), (st["t2"][0], 3), (st["s1"][0], 2), (st["s2"][0], 2),
                                                     (st["cta"][0], 2)], seed=6101)[:n]
    Bm = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (st["w1"][0], 2)], seed=6102)[:n]
    t = np.arange(n) / SR
    wb = ((t >= st["w1"][0] - 0.2) & (t < st["cta"][0])).astype(float)   # «mystery» solo en la vida real
    k_ = int(0.6 * SR); wb = np.convolve(wb, np.ones(k_) / k_, mode="same")
    env = np.ones(n)
    env[(t >= st["t1"][0] + 0.3) & (t < st["t2"][0] + 0.45)] = 0.18   # suspense antes de la tinta
    k2 = int(0.25 * SR); env = np.convolve(env, np.ones(k2) / k2, mode="same")
    y = (A * (1 - wb)[:, None] + Bm * wb[:, None]) * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VIDEO = rp.video("si", FOLDER, "En GTA 6 puedes robar un banco sin entrar al banco", "GTA 6 · EL ROBO DEL CAJERO", "atm", "cajero", B, music_fn,
                 {"Primeros 3 s": "Un cajero tirado en la carretera explota de noche: «En GTA 6 puedes robar un banco… sin entrar al banco».",
                  "Mitad": "La tinta: la pantalla se vuelve rosa y la camioneta vuelca en cámara lenta.",
                  "Final": "La solución (inhibidor), el perista, el paralelo real y la pregunta «¿Te arriesgarías sin el inhibidor?».",
                  "Experiencia": "Un robo contado de principio a fin, con trampa y salida."},
                 overlay=overlay, cap_hl=AMA, pause_mul=0.9, tail_cut=0.12, tail=0.3,
                 game_audio=None, game_audio_stems=None, sfx_fn=sfx_fn, sfx_gain=0.7, music_gain=0.32,
                 src_names={VID: "IGN · guía en vídeo de los robos de cajeros de GTA 6 (30/11/2026)"},
                 format="Short (9:16, 1080×1920, 30 fps) · imágenes de GTA 6 con efectos y música propios (el original no trae sonido del juego aprovechable)")

def thumbnail(c):
    """Portada: el cajero arrancado de la pared con chispas; una sola idea, sin la trampa."""
    import subprocess, os
    out = f"{rp.SCR}/si_portada_bg.png"
    if not os.path.exists(out):
        path, loc = MZ.locate_v(VID, 170.05, 0.57)[:2]
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{loc:.3f}", "-i", path, "-frames:v", "1", out], check=True)
    rp.portada(c, out, ["ROBAR UN BANCO", "SIN ENTRAR"], hl=(1,), sizes=[128, 150], z=1.25, fy=0.25, lead=1.15)
