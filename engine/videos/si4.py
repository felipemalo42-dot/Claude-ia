"""SHORT_INDEPENDIENTE_GTA6_04 — «En GTA 6 hay un contenedor del que no se puede salir» (9:16, 1080×1920, 30 fps).

Short independiente: no promociona ni continúa ningún vídeo largo. Una sola promesa: un contenedor que no te deja salir…
y lo que hay al final.

Microhistoria (imagen → contexto → desarrollo → cambio → recompensa → cierre):
- imagen: Jason corre por un pasillo de contenedores que no se acaba;
- contexto: un aserradero (Rushwood Logging) junto al lago Tallaloko;
- desarrollo: en un contenedor hay una caja con tres ojos dibujados; Jason y Lucía prueban lo que hay dentro y todo se
  vuelve muy raro: cada vez que Jason sale de un contenedor entra en otro; luego, un laberinto de luces;
- cambio: una torre de contenedores para escalar que recuerda muchísimo a «Only Up!»; arriba, a nadar; al final, otro
  Jason lo espera con los brazos abiertos;
- recompensa: al despertar, «Max stamina increased» y un diseño de tatuaje nuevo; Lucía: «Lame prank J»;
- cierre: el dato real («Only Up!» arrasó en 2023 y ese mismo año su creador lo retiró de Steam por el estrés) y la pregunta.
No se habla de drogas: la narración describe solo lo que se ve (una caja rara, lo que hay dentro, el viaje visual).

Material: recortes verticales 4K de la guía en vídeo de IGN sobre este secreto (S94qsR5yYB0; partida posterior al
lanzamiento) a 29,97 fps (si_mez.py solo recorta y escala; cada imagen a su 1/30 s, sin duplicados). Ventanas en
si4v_windows.json. La guía pone rótulos arriba a la izquierda («Pull the lever», «Jump up the shipping containers»…):
quedan tapados por la franja de la cabecera, opaca en este Short; se evitan la tarjeta de título de la guía y los
nombres de la autora.
Sonido: el original no trae sonido del juego aprovechable (solo la voz de la narradora y música de fondo), así que no se
usa: música original que evoluciona (misterio → electrónica → misterio → synthwave) y efectos propios.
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
VID = "S94qsR5yYB0"
D.AUTHOR[VID] = "IGN"
D.THEMES["contenedor"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1="#B04BFF", glow2="#13A8A0", chap="CONTENEDOR")
FOLDER = "SHORT_INDEPENDIENTE_GTA6_04"

def Vs(T, cx, anchor=None, **k):
    """Recorte vertical de la guía: segundo T del original y encuadre cx (debe coincidir con una ventana de si4v_windows.json)."""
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
    dict(on="c1:aserradero", off="c1:end", kind="chip", y=300, kick="RUSHWOOD LOGGING", text="LAGO TALLALOKO", col=AMA),
    dict(on="ch:Recuerda", off="ch:end", kind="chip", y=300, kick="EL JUEGO VIRAL DE 2023", text="«ONLY UP!»", col=AMA),
    dict(on="r1:más", off="r1:y un", kind="chip", y=300, kick="EL JUEGO: «MAX STAMINA INCREASED»", text="+ RESISTENCIA MÁXIMA", col=MAR),
    dict(on="r1:tatuaje", off="r1:end", kind="chip", y=300, kick="EL JUEGO: «NEW TATTOO DESIGN»", text="TATUAJE NUEVO", col=AMA),
    dict(on="r2:Broma", off="r2:end", kind="chip", y=1410, kick="LUCÍA: «LAME PRANK J»", text="BROMA PÉSIMA, J", col=ROJO),
    dict(on="cta:Tú", off="cta:Dale", kind="chip", y=300, kick="TÚ DECIDES", text="¿LLEGARÍAS ARRIBA?", col=AMA),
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

def _icon_box(c, p, acc):
    """Icono de la cabecera: un contenedor (caja con nervios verticales)."""
    rect(c, 76, 146, 76, 50, acc, p, r=4, stroke=5)
    for k in range(4): line(c, 92 + 14 * k, 152, 92 + 14 * k, 190, acc, p, w=3)

def overlay(c, gt, ctx):
    T = table(ctx); import bisect
    i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]; TH = R.th(ctx); V = ctx.V
    # franja opaca arriba: la cabecera tapa los rótulos que la guía pone en la esquina superior
    rect(c, 0, 0, W, 240, ASF, 1.0)
    c.drawRect(skia.Rect.MakeXYWH(0, 240, W, 40), lin_grad(0, 240, 0, 280, [hexc(ASF, 1.0), hexc(ASF, 0.0)]))
    rect(c, 40, 120, W - 80, 104, INK, 1.0, r=52)
    _icon_box(c, 1.0, TH["acc"])
    draw_text(c, V.get("header", ""), W - 90, 188, "anton", 50, TH["acc"], 1.0, align="right", tracking=2)
    if "@128.65@" in sh["src"]:   # el móvil de Lucía: se tapa su segundo mensaje (lleva una palabrota) y lo que asoma en el borde
        rect(c, -40, 1392, W + 80, 340, ASF, 1.0, r=30)   # deja leer «…container, don't.»; tapa el tercer mensaje (desde ~1416 px)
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
# Torre de objetos al azar (como la de «Only Up!», sin copiar su arte): cajas, nevera, auto, tubería, sofá, contenedor…
_TOWER = [(300, 90, "#8B5A2B", -3, -40), (220, 140, SAL, 4, 60), (360, 80, ROJO, -2, -20), (120, 150, MAR, 6, 90),
          (280, 70, AMA, -5, -60), (330, 100, "#13A8A0", 3, 30), (160, 130, "#8B5A2B", -6, -90), (260, 60, SAL, 2, 40),
          (200, 110, ROJO, -4, -30), (300, 70, "#B04BFF", 5, 50)]

def g_onlyup(c, t, d, sh, ctx):
    """En la vida real: «Only Up!» (2023), un juego de escalar una torre de objetos al azar; ese mismo año su creador lo
    retiró de Steam por el estrés. cues: 0 «arrasó» · 1 «quitó» · 2 «estrés»."""
    R.panel(c, t, ctx); st = list(sh.get("st") or [])
    cue = lambda i, dflt: st[i] if i < len(st) else dflt
    c_arr, c_qui, c_est = cue(0, 1.2), cue(1, 3.0), cue(2, 4.4)
    a0 = ease_out(prog(t, 0.0, 0.35))
    G.chip(c, 40, 290, "EN LA VIDA REAL · «ONLY UP!» (2023)", a0, 34, AMA)
    G.chip(c, 40, 360, "ILUSTRACIÓN", ease_out(prog(t, 0.2, 0.5)), 24, SAL)
    # la torre se apila de abajo arriba
    y = 1520; tops = []
    for k, (w, h, col, rot, dx) in enumerate(_TOWER):
        h = h * 0.85
        q = ease_out_back(prog(t, 0.1 + 0.12 * k, 0.4 + 0.12 * k), 1.4)
        if q <= 0: y -= h; tops.append((W / 2 + dx, y)); continue
        cx_, cy_ = W / 2 + dx, y - h / 2 - 60 * (1 - clamp(q))
        c.save(); c.translate(cx_, cy_); c.rotate(rot); c.scale(clamp(q), clamp(q))
        rect(c, -w / 2 + 6, -h / 2 + 8, w, h, "#000000", 0.35, r=8, blur=6)
        rect(c, -w / 2, -h / 2, w, h, col, 1, r=8); rect(c, -w / 2, -h / 2, w, h, "#000000", 0.25, r=8, stroke=4)
        c.restore(); y -= h; tops.append((cx_, y))
    # el escalador: un muñeco que sube de bloque en bloque
    u = prog(t, 0.6, d - 0.3) * (len(tops) - 1); i0 = int(u); f = u - i0
    if i0 < len(tops) - 1:
        (x0, y0), (x1, y1) = tops[i0], tops[i0 + 1]
        px, py = lerp(x0, x1, f), lerp(y0, y1, f) - 60 * math.sin(math.pi * f)
    else: px, py = tops[-1]
    circle(c, px, py - 62, 14, SAL, a0)
    line(c, px, py - 48, px, py - 18, SAL, a0, w=7)
    line(c, px, py - 18, px - 12 + 10 * math.sin(t * 9), py, SAL, a0, w=6); line(c, px, py - 18, px + 12 - 10 * math.sin(t * 9), py, SAL, a0, w=6)
    line(c, px, py - 40, px - 18, py - 52 + 8 * math.sin(t * 9), SAL, a0, w=6); line(c, px, py - 40, px + 18, py - 52 - 8 * math.sin(t * 9), SAL, a0, w=6)
    # «viral en 2023»
    va = ease_out_back(prog(t, c_arr - 0.05, c_arr + 0.35), 1.7)
    if va > 0:
        c.save(); c.translate(W - 230, 560); c.rotate(8); c.scale(clamp(va), clamp(va))
        circle(c, 0, 0, 120, AMA, 1)
        draw_text(c, "VIRAL", 0, -4, "anton", 64, ASF, 1, align="center", tracking=2)
        draw_text(c, "EN 2023", 0, 56, "anton", 44, ASF, 1, align="center", tracking=2)
        c.restore()
    # sello «retirado de Steam»
    sa = prog(t, c_qui - 0.05, c_qui + 0.2)
    if sa > 0:
        sc = 1.6 - 0.6 * ease_out(sa)
        c.save(); c.translate(W / 2, 900); c.rotate(-9); c.scale(sc, sc)
        fs = font("anton", 92); tw = text_w("RETIRADO DE STEAM", fs, 3) + 80
        rect(c, -tw / 2, -78, tw, 156, "#000000", 0.35 * sa, r=14, blur=10)
        rect(c, -tw / 2, -78, tw, 156, ROJO, 0.92 * sa, r=14); rect(c, -tw / 2 + 10, -68, tw - 20, 136, WHITE, 0.9 * sa, r=10, stroke=5)
        draw_text(c, "RETIRADO DE STEAM", 0, 34, "anton", 92, WHITE, sa, align="center", tracking=3)
        c.restore()
    ea = ease_out(prog(t, c_est - 0.05, c_est + 0.35))
    if ea > 0:
        draw_text(c, "SEPTIEMBRE DE 2023", W / 2, 1590, "anton", 50, AMA, ea, align="center", tracking=3)
        draw_text(c, "POR EL ESTRÉS, SEGÚN SU CREADOR", W / 2, 1640, "ovmonomd", 30, SAL, ea, align="center", tracking=2)
R.GFX["onlyup4"] = g_onlyup

# ================================================================ guion, planos y sonido
EX = dict(exag=0.55, cfg=0.42)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

# ---------------------------------------------------------------- imagen: el pasillo de contenedores
beat("En GTA 6 hay un contenedor… del que no se puede salir.", id="h1", tono="intriga", hold=0.05,
     shots=[Vs(45.70, 0.5)],
     sb=dict(accion="Jason corre de espaldas por un pasillo larguísimo de contenedores con luz al fondo; después, su cara, aturdida, en ojo de pez",
             plano="Vertical 9:16 (cx 0,50)", camara="La de la partida", sonido="Zumbido grave y pasos (efectos propios); música de misterio",
             transicion="Corte seco al aserradero", objetivo="Frenar el scroll: un pasillo que no se acaba y una frase rara"))
# ---------------------------------------------------------------- contexto: dónde está
beat("Está en un aserradero, junto al lago {Tallaloko|Talaloco}.", id="c1", tono="calma", hold=0.05,
     shots=[Vs(17.5, 0.5)],
     sb=dict(accion="Un todoterreno blanco avanza entre montañas de troncos apilados", plano="Vertical (cx 0,50)", camara="La de la partida",
             sonido="Motor y grava (efectos propios)", transicion="Corte al contenedor", objetivo="Dónde está, en una imagen"))
# ---------------------------------------------------------------- desarrollo: la caja, el viaje, los contenedores
beat("Dentro, una caja con tres ojos.", id="d1", tono="intriga", hold=0.0,
     shots=[Vs(26.3, 0.47),
            Vs(30.66, 0.47, anchor="caja")],   # la caja; el mismo plano sigue en el bloque siguiente
     sb=dict(accion="Jason entra en un contenedor con una mesa llena de trastos; primer plano: unas manos abren una caja de colores con tres ojos dibujados",
             plano="Vertical (cx 0,47)", camara="La de la partida", sonido="Chasquido al abrir la caja", transicion="Sigue el plano de la caja",
             objetivo="El objeto misterioso"))
beat("Lo prueban los dos… y todo se vuelve muy raro.", id="d2", tono="intriga", hold=0.05,
     shots=[Vs(0, 0.47, cont=True)],   # plano continuo: Lucía también prueba; en «y todo» el original pasa al parpadeo Jason/Lucía y a Jason aturdido
     sb=dict(accion="Sigue el plano de la caja: Jason se lleva algo a la boca y Lucía también; en «y todo», el original parpadea entre las caras de los dos y queda Jason, aturdido",
             plano="Vertical (cx 0,47)", camara="La de la partida", sonido="Distorsión al empezar el parpadeo (efecto propio)",
             transicion="Sin corte: el propio original cambia de plano en «y todo»", objetivo="El cambio de tono, sin hablar de drogas"))
beat("Cada vez que Jason sale del contenedor… entra en otro.", id="d3", tono="animada", hold=0.05,
     shots=[Vs(41.40, 0.5)],   # la puerta (44,3 s del original) se abre en «en otro» y detrás hay otro contenedor
     sb=dict(accion="Jason, de espaldas, cruza el contenedor hasta la puerta del fondo; en «en otro» la abre, un destello azul… y está en otro contenedor", plano="Vertical (cx 0,50)",
             camara="La de la partida (ojo de pez)", sonido="Puertas metálicas; la música pasa a electrónica", transicion="Corte al laberinto",
             objetivo="El bucle: la promesa del gancho, cumplida"))
beat("Luego, un laberinto de luces…", id="d4", tono="intriga", hold=0.0,
     shots=[Vs(56.6, 0.5)],
     sb=dict(accion="Paredes moradas y rojas que brillan; Jason avanza entre ellas", plano="Vertical (cx 0,50)", camara="La de la partida",
             sonido="Neón que zumba", transicion="Corte a la torre", objetivo="Subir la rareza"))
# ---------------------------------------------------------------- cambio: la torre
beat("…y una torre de contenedores para escalar. Recuerda muchísimo a {Only Up!|Ounli Ap}, el juego viral de 2023.", id="ch", tono="sorpresa", hold=0.1,
     shots=[Vs(70.0, 0.5),
            Vs(76.3, 0.5, anchor="Recuerda"),
            Vs(79.1, 0.5, anchor="el juego")],
     sb=dict(accion="Contenedores flotando entre luces de neón rosas; Jason trepa y salta de uno a otro, cada vez más arriba",
             plano="Vertical (cx 0,50)", camara="La de la partida", sonido="Golpes de aterrizaje; la música sube",
             transicion="Cortes en «Recuerda» y «el juego»", objetivo="El giro: un minijuego escondido que homenajea a otro juego"))
beat("Arriba, a nadar… y al final, otro Jason lo espera con los brazos abiertos.", id="d5", tono="intriga", hold=0.1,
     shots=[Vs(97.3, 0.5),
            Vs(113.77, 0.5, anchor="y al final")],   # abre los brazos en «otro Jason»; cae y todo se funde a blanco justo antes de «Al despertar»
     sb=dict(accion="Jason nada en un agua turquesa; después, desde arriba, otro Jason al fondo de un contenedor abre los brazos en «otro Jason»; nuestro Jason se lanza y todo se funde a blanco",
             plano="Vertical (cx 0,50)", camara="La de la partida (cenital)", sonido="Agua; campanita cuando abre los brazos",
             transicion="Corte en «y al final»; fundido a blanco del propio original al final", objetivo="El final del viaje"))
# ---------------------------------------------------------------- recompensa
beat("Al despertar: más resistencia… y un tatuaje nuevo.", id="r1", tono="animada", hold=0.05,
     shots=[Vs(118.85, 0.5)],   # despierta desde el blanco; los avisos del juego quedan fuera del encuadre vertical: los traducen las tarjetas
     sb=dict(accion="Del blanco, Jason despierta de pie en el contenedor; los avisos del juego («Max stamina increased» y «You've unlocked a new tattoo design») quedan fuera del encuadre vertical: los traducen dos tarjetas en «más» y «tatuaje»",
             plano="Vertical (cx 0,50)", camara="La de la partida", sonido="Dos avisos con las tarjetas (efectos propios)", transicion="Corte a Jason mirando el móvil",
             objetivo="La recompensa"))
beat("Lucía solo le escribe: «Broma pésima, {J|Jei}».", id="r2", tono="animada", hold=0.1,
     shots=[Vs(126.55, 0.5),
            Vs(128.65, 0.735, anchor="Broma", cap_y=1690)],
     sb=dict(accion="Jason mira el móvil; en «Broma», el móvil: mensaje de Lucía «Lame prank J. Next time you want to lock yourself in a container, don't.» (el tercer mensaje, con una palabrota, queda tapado); tarjeta «BROMA PÉSIMA, J»",
             plano="Vertical (cx 0,50 · 0,735 sobre el móvil)", camara="La de la partida", sonido="Notificación", transicion="Corte en «Broma» y corte al gráfico",
             objetivo="El remate de humor"))
# ---------------------------------------------------------------- cierre: la vida real y la pregunta
beat("Por cierto, aquel juego arrasó en 2023… y ese mismo año su creador lo quitó de {Steam|Estim}, por el estrés.", id="w1", tono="intriga", hold=0.15,
     shots=[Gx(None, "onlyup4", cues=["arrasó", "quitó", "estrés"], cap_y=1760)],
     sb=dict(accion="Ilustración propia (rotulada «ILUSTRACIÓN»): una torre de objetos al azar que se apila y un muñequito que la escala; «VIRAL EN 2023» y el sello «RETIRADO DE STEAM»",
             plano="Gráfico a pantalla completa con la paleta del canal", camara="—", sonido="Golpe de sello en «quitó»; synthwave",
             transicion="Corte a la salida", objetivo="La sorpresa final: la historia real detrás del guiño"))
beat("¿Tú habrías llegado arriba? Dale {like|laik} y suscríbete a Sal y Asfalto.", id="cta", tono="animada", hold=0.35,
     shots=[Vs(92.12, 0.5),
            Vs(131.5, 0.5, anchor="Dale")],
     sb=dict(accion="Jason trepa por un contenedor rojo («¿Tú habrías llegado arriba?»); en «Dale», abre la puerta del contenedor y sale a la noche del aserradero; tarjeta «¿LLEGARÍAS ARRIBA?» y botón «SAL Y ASFALTO · SUSCRÍBETE»",
             plano="Vertical (cx 0,50)", camara="La de la partida", sonido="La música cierra", transicion="Corte en «Dale»; fin",
             objetivo="Invitar a comentar y a suscribirse (sin enlazar ningún vídeo)"))

# ================================================================ efectos sincronizados con la imagen
SYNC = [(17.6, "rev", 0.25),               # el todoterreno
        (30.75, "pop", 0.35),              # la caja
        (33.68, "glitch", 0.35),           # todo se vuelve raro (empieza el parpadeo Jason/Lucía)
        (44.3, "impact", 0.3),             # la puerta: otro contenedor
        (56.65, "neon", 0.3),              # el laberinto de luces
        (70.0, "whoosh", 0.3), (76.3, "whoosh", 0.25), (79.15, "whoosh", 0.25),
        (97.35, "splash", 0.35),           # al agua
        (114.75, "chime", 0.3),            # los brazos abiertos
        (128.7, "phone", 0.4)]            # el mensaje de Lucía

CUE_SFX = [("r1:más", "ding", 0.3), ("r1:tatuaje", "pop", 0.25)]   # con las tarjetas de los avisos del juego

def sfx_fn(total, beats):
    class C: pass
    ctx = C(); ctx.V = VIDEO; ctx.tl = dict(beats=beats, total=total)
    R._T.clear(); T = table(ctx); out = []
    for S_, name, g in SYNC:
        t = src_to_t(S_, T["shots"])
        if t is not None: out.append((t, name, g))
        else: print(f"   [aviso] efecto {name} ({S_} s del original): ningún plano lo muestra")
    for cue, name, g in CUE_SFX:
        out.append((_cue_t(ctx.tl, cue) - 0.05, name, g))
    for sh in T["shots"]:
        if sh["src"] == "g:onlyup4" and sh.get("st"):
            out.append((sh["t0"] + sh["st"][1], "stamp", 0.45))       # el sello
    R._T.clear(); return out

# ================================================================ música: misterio → electrónica (el viaje) → misterio → synthwave
def music_fn(total, beats_tl):
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    Bm = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (st["d1"][0], 2), (st["r1"][0], 1)], seed=6401)[:n]
    E = audio.compose("electro", total + 1.0, energy=[(0.0, 1), (st["d3"][0], 2), (st["ch"][0], 3), (st["d5"][0], 2)], seed=6402)[:n]
    Sw = audio.compose("synthwave", total + 1.0, energy=[(0.0, 2), (st["cta"][0], 2)], seed=6403)[:n]
    t = np.arange(n) / SR
    def band(a, b, k=0.6):
        w = ((t >= a) & (t < b)).astype(float); kk = int(k * SR); return np.convolve(w, np.ones(kk) / kk, mode="same")
    we = band(st["d3"][0] - 0.2, st["r1"][0])          # electrónica: el viaje
    ws = band(st["w1"][0] - 0.2, total + 1)            # synthwave: «Only Up!» y el cierre
    wm = np.clip(1 - we - ws, 0, 1)
    env = np.ones(n); env[(t >= st["r1"][0] - 0.1) & (t < st["r1"][0] + 0.4)] = 0.4   # silencio corto al despertar
    k2 = int(0.2 * SR); env = np.convolve(env, np.ones(k2) / k2, mode="same")
    y = (Bm * wm[:, None] + E * we[:, None] + Sw * ws[:, None]) * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VIDEO = rp.video("si4", FOLDER, "En GTA 6 hay un contenedor del que no se puede salir", "GTA 6 · EL CONTENEDOR", "box", "contenedor", B, music_fn,
                 {"Primeros 3 s": "Un pasillo de contenedores que no se acaba: «En GTA 6 hay un contenedor… del que no se puede salir».",
                  "Mitad": "La caja con tres ojos, el bucle de contenedores, el laberinto de luces y la torre que recuerda a «Only Up!».",
                  "Final": "El otro Jason con los brazos abiertos, la recompensa, «Broma pésima, J», la historia real de «Only Up!» y la pregunta.",
                  "Experiencia": "Un viaje raro contado en un minuto, con remate de humor y un dato real."},
                 overlay=overlay, cap_hl=AMA, pause_mul=0.9, tail_cut=0.12, tail=0.3,
                 game_audio=None, game_audio_stems=None, sfx_fn=sfx_fn, sfx_gain=0.7, music_gain=0.32,
                 src_names={VID: "IGN · guía en vídeo del secreto del contenedor («Only Up!») de GTA 6"},
                 format="Short (9:16, 1080×1920, 30 fps) · imágenes de GTA 6 con efectos y música propios (el original no trae sonido del juego aprovechable)")

def thumbnail(c):
    """Portada: la torre de contenedores con luces de neón; una sola idea, sin el final."""
    import subprocess, os
    out = f"{rp.SCR}/si4_portada_bg.png"
    if not os.path.exists(out):
        path, loc = MZ.locate_v(VID, 77.6, 0.5)[:2]
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{loc:.3f}", "-i", path, "-frames:v", "1", out], check=True)
    rp.portada(c, out, ["NO PUEDES", "SALIR"], hl=(1,), sizes=[150, 170], z=1.05, fy=0.45, lead=1.15)
