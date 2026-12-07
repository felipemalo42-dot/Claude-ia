"""50 CURIOSIDADES DE GTA 6 — «El Obsesiómetro» (16:9). Solo partidas reales de GTA 6 publicadas tras el lanzamiento.

Concepto: no es una lista plana. Las 50 curiosidades suben por cinco niveles de «obsesión» (cuánta atención hace falta
para verlas): de lo que ves en tu primera hora a lo que solo encuentra un obsesivo. Un medidor arriba a la derecha marca
el nivel; el número y el rótulo de cada curiosidad aparecen arriba a la izquierda y se recogen a los pocos segundos.

Gancho (0-3 s): el antes y el después real de Jason tras 55.780 calorías (prueba de IGN). Promesa a los 3-15 s: cincuenta
cosas, de la más obvia a la más obsesiva, todas de partidas reales («si no se ve, no entra»). Bucle abierto: lo de Jason,
completo, en el nivel 3. Like y suscripción entre los niveles 3 y 4. El nº 50 es spoiler del final del capítulo 1 y va
avisado antes, en pantalla y con la voz.

Partidas (créditos en la descripción y en el comentario fijado, nunca en pantalla; credit=False):
- IGN · «99 Incredible Little Details» (QV9A1GYQ4Sc), «11 Things You Didn't Know You Could Do» (I7mNZv36mrQ),
  «I Fed Jason 55,780 Calories» (nm8R4rk1-HM) y cuatro Shorts (casa de 2021, libro de RDR2, arreglar la casa, Focus).
- LazarBeam · «Testing Everything In GTA 6» (NwQKirh2dxE): sin su cámara (recorte desde la esquina inferior derecha).
- Vice City Clips (KreekCraft, Tomo, CohhCarnage) y Video Pump (CC BY 4.0) en Internet Archive: franjas 16:9 limpias.
Bajo la narración suena el juego sin voces (Demucs, solo los tramos usados): sep_c50.py → sep/c50/<fuente>.flac.
"""
import json, os
import numpy as np
import audio, gfx
from gfx import draw_text, rect, font, text_w
from videos import dc_render as R
import mezzanine as MZ

_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "50_CURIOSIDADES_GTA6/VIDEO_PRINCIPAL"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)

ASF, SAL, AMA, MAR, ROJO = "#16181B", "#F3F0E9", "#FFC72C", "#13A8A0", "#E5484D"
R.THEMES["obsesion"] = dict(acc=AMA, acc2=SAL, bg=ASF, glow1=MAR, glow2="#0B4F4B", chap="NIVEL")

Q, I, C, L = "QV9A1GYQ4Sc", "I7mNZv36mrQ", "nm8R4rk1-HM", "NwQKirh2dxE"
AUTORES = {Q: "IGN", I: "IGN", C: "IGN", L: "LazarBeam", "igHouseS": "IGN", "igRdrS": "IGN", "igFixS": "IGN", "igFocusS": "IGN",
           "vpUnder": "Video Pump", "vpLoading": "Video Pump", "vpRoof": "Video Pump", "vcTomoSir": "Tomo (Vice City Clips)",
           "vcTomoPho": "Tomo (Vice City Clips)", "vcKreekPoop": "KreekCraft (Vice City Clips)", "vcCohhBike": "CohhCarnage (Vice City Clips)"}
R.AUTHOR.update(AUTORES); R.EDITED |= set(AUTORES)

# ================================================================ planos
B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
def N(v, t, dt=0.0, **k): return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, "dt": dt, **k})
def Gx(anchor, kind, **k): return S(anchor, f"g:{kind}", **k)

def _win(v, x):
    """Tramo extraído que contiene x y deja más material por delante → (inicio, fin) en segundos del original."""
    ws = [(a, b) for a, b in MZ.windows_for(v) if a <= x + 1e-6 < b]
    return max(ws, key=lambda w: w[1]) if ws else None

def _cuts(v, wa, wb):
    p = MZ.name(v, wa, wb)
    if not os.path.exists(p): return []
    return [wa + c * MZ.rate(v) for c in R.mez_cuts(p, v, wa)]

def SEQ(*segs, dt0=0.0, **k):
    """Tramos seguidos (fuente, desde, hasta[, opciones]) en segundos del original, uno detrás de otro desde el inicio del beat.
    Se resuelven al final del guion (_resolve), cuando se conocen los tramos vecinos."""
    return [dict(_seq=list(segs), dt0=dt0, k=k)]

def _expand(v, a, b, t, k, first=None):
    """Tramo → planos: se parte en los cortes del montaje original y donde termina un tramo extraído.
    Cada plano termina 0,05 s antes de un corte del original y el siguiente empieza 0,04 s después (el render no muestra
    material a menos de 0,05 s de un corte): el corte se adelanta esos 0,09 s en vez de congelar 2-3 fotogramas."""
    out = []; x = a; ws = MZ.windows_for(v)
    for _ in range(20):
        w = _win(v, x)
        if w is None: raise ValueError(f"c50: no hay tramo extraído de {v} en {x}")
        end = min(b, w[1] - 0.13); cw = _cuts(v, *w)
        near = [c for c in cw if x - 0.01 < c <= x + 0.15]            # corte pegado al inicio: se empieza después
        if near: x = near[-1] + 0.04
        tail = [c for c in cw if end - 0.15 <= c < end + 0.05]        # corte pegado al final: se termina antes
        if tail: end = tail[0] - 0.05
        inner = [c for c in cw if x + 0.15 < c < end - 0.15]
        for s0, e0 in zip([x] + [c + 0.04 for c in inner], [c - 0.05 for c in inner] + [end]):
            out.append(N(v, round(s0, 3), dt=round(t, 3), **k)); t += (e0 - s0) / MZ.rate(v)
        if end >= b - 0.2: break
        if any(ww != w and ww[0] <= end < ww[1] and ww[1] > w[1] for ww in ws): x = end
        else:
            nxt = [ww[0] for ww in ws if end < ww[0] < b]
            if not nxt: break
            x = min(nxt)
    return out, t

TRIM = []   # registro de recortes (para el informe de montaje)
def _resolve():
    """Quita el trocito del plano vecino del original que asoma al principio o al final de un tramo (los tramos se eligieron
    con medio segundo de margen): si hay un corte en el primer 1,5 s o en el último 1,2 s y el tramo no continúa el plano
    del tramo anterior/siguiente, se empieza/termina en ese corte. «h»/«t» en las opciones conservan cabeza/cola."""
    flat = []
    for bi, b in enumerate(B):
        if b["shots"] and "_seq" in b["shots"][0]:
            for sg in b["shots"][0]["_seq"]: flat.append((bi, sg))
    res = {}
    for i, (bi, sg) in enumerate(flat):
        v, a, b_ = sg[:3]; op = sg[3] if len(sg) > 3 else ""
        pv = flat[i - 1][1] if i > 0 else None; nx = flat[i + 1][1] if i + 1 < len(flat) else None
        cont_p = pv is not None and pv[0] == v and abs(pv[2] - a) < 0.05
        cont_n = nx is not None and nx[0] == v and abs(nx[1] - b_) < 0.05
        w = _win(v, a); cs = _cuts(v, *w) if w else []
        a2, b2 = a, b_
        if not cont_p and "h" not in op:
            h = [c for c in cs if a < c < min(b_, a + 1.5)]
            if h: a2 = h[-1] + 0.1
        if not cont_n and "t" not in op:
            wb = _win(v, max(a2, b_ - 0.2)); cb = _cuts(v, *wb) if wb else cs
            tl = [c for c in cb if max(a2 + 0.5, b_ - 1.2) < c < b_]
            if tl: b2 = tl[0] - 0.06
        if (a2, b2) != (a, b_): TRIM.append(f"{B[bi].get('id')}: {v} {a:.2f}-{b_:.2f} → {a2:.2f}-{b2:.2f}")
        res.setdefault(bi, []).append((v, a2, b2, a))
    for bi, lst in res.items():
        b = B[bi]; m = b["shots"][0]
        b["_segs"] = [(v, a2, b2) for v, a2, b2, a in lst]; b["_dt0"] = m["dt0"]; b["_k"] = m["k"]
        b["_decl"] = [(sg[0], sg[1], sg[2]) for _, sg in flat if _ == bi]
        b["shots"] = _shots_of(b)

def _shots_of(b, segs=None):
    t = b["_dt0"]; out = []
    for v, a2, b2 in (segs or b["_segs"]):
        sh, t = _expand(v, a2, b2, t, b["_k"], first=a2); out += sh
    return out

ITEM = {}   # nº → (rótulo, nivel)
def it(n, rot, lvl, parts, **k):
    """Una curiosidad: varios beats (texto, tramos, qué se ve). El primero lleva el número y el rótulo."""
    ITEM[n] = (rot, lvl)
    for j, (vo, segs, ver, *rest) in enumerate(parts):
        o = dict(rest[0]) if rest else {}
        shots = o.pop("shots", None) or SEQ(*segs)
        sb = dict(accion=ver, plano=o.pop("plano", "Partida real"), camara=o.pop("camara", "Acercamiento lento"),
                  sonido=o.pop("sonido", "Voz + juego sin voces + música"), transicion=o.pop("transicion", "Corte"),
                  objetivo=o.pop("objetivo", f"Nº {n}: {rot}"))
        sfx = o.pop("sfx", None)
        if sfx is None: sfx = [(0.0, "whoosh", 0.35)] if "chapter" in o else ([(0.08, "tick", 0.22)] if j == 0 else [])
        beat(vo, id=f"n{n:02d}{chr(97 + j)}", item=(n if j == 0 else None), item_of=n, nivel=lvl, shots=shots, sb=sb, sfx=sfx,
             mus=o.pop("mus", MUS[lvl]), tono=o.pop("tono", "animada"), hold=o.pop("hold", 0.35 if j == len(parts) - 1 else 0.15),
             **{**k, **o})

MUS = {1: ("synthpop", 1), 2: ("tropical", 1), 3: ("dembow", 1), 4: ("noir", 1), 5: ("mystery", 1)}

# ================================================================ GANCHO (0-3 s) Y PROMESA (3-15 s)
beat("Esto es lo que le pasa a Jason después de comer casi cincuenta y seis mil calorías.", id="o1", pre=0.05,
     mus=("tension", 1), tono="sorpresa", hold=0.25, shots=SEQ((C, 729.6, 734.45), (C, 702.0, 706.0)), sfx=[(0.0, "impact", 0.35)],
     sb=dict(accion="Jason en forma y Jason con sobrepeso, lado a lado (prueba de IGN); después, Jason se mira la barriga", plano="Pantalla partida del original",
             camara="Acercamiento lento", sonido="Golpe + voz", transicion="Entrada en seco", objetivo="Gancho: transformación real en 3 s"))
beat("Es una de las cincuenta cosas de GTA 6 que vas a ver hoy, de la más obvia a la que solo encuentra un obsesivo.", id="o2",
     mus=("tension", 2), tono="animada", hold=0.1, shots=SEQ((I, 93.5, 97.5), ("vcKreekPoop", 11.3, 13.45), (Q, 1148.0, 1153.0)),
     sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="El puente levadizo se abre con la policía encima; un perro y su bolsa; el nido en lo alto de la torre",
             plano="Tres planos rápidos", sonido="Voz + juego + música en subida", objetivo="Promesa: 50 cosas en escalera de obsesión"))
beat("Todo sale de partidas reales: si no se ve, no entra. Y lo de Jason, completo, en el nivel tres.", id="o2b",
     mus=("tension", 2), tono="animada", hold=0.2, shots=SEQ((Q, 799.0, 803.5), (I, 99.0, 106.0)),
     sb=dict(accion="Peces con su sombra en el fondo; el puente partido en dos", plano="Partida real",
             objetivo="Credibilidad (solo lo que se ve) y bucle abierto hacia el nivel 3"))
beat("", id="o3", dur=3.0, mus=("tension", 3),
     shots=[Gx(None, "cover", kicker="EL OBSESIÓMETRO", lines=["50 CURIOSIDADES", "DE GTA 6"],
               sub="de lo más obvio a lo más obsesivo · el nº 50 es spoiler del capítulo 1")],
     sfx=[(0.05, "impact", 0.4)], sb=dict(accion="Portada del vídeo", plano="Gráfico propio", transicion="Corte", objetivo="Título y aviso de spoiler"))

# ================================================================ NIVEL 1 · LO VES EN TU PRIMERA HORA
it(1, "El mapa te dice qué edificios se pueden visitar", 1, [
    ("Empezamos fácil. En Leonida hay más de mil quinientos interiores que puedes visitar, desde cuevas inundadas hasta tiendas de barrio.",
     [(I, 25.5, 40.5)], "Cueva inundada con linternas; Lucía entra en una tienda", dict(chapter=(1, "LO VES EN TU PRIMERA HORA"))),
    ("No hace falta probar puerta por puerta.", [(I, 36.0, 40.5)], "Lucía ante la puerta de un local"),
    ("En el mapa, con el zoom al máximo, los edificios en azul oscuro son los que tienen interior.", [(I, 41.0, 49.4)],
     "Mapa ampliado: edificios azul oscuro frente a los grises", dict(plano="Mapa del juego")),
])
it(2, "Excavadoras con garra", 1, [
    ("Regla general: si lo ves, casi seguro que lo puedes manejar. Algunas excavadoras tienen garra y levantan autos.",
     [(Q, 400.5, 408.5)], "Excavadora con garra agarrando un auto"),
])
it(3, "La carretilla elevadora ya levanta autos", 1, [
    ("Las carretillas elevadoras también: ahora tienen fuerza para cargar un auto entero, cosa que en GTA 5 no podían.",
     [(Q, 408.5, 417.0)], "Carretilla elevadora levantando un auto en un desguace"),
])
it(4, "El scooter que sobrevive a la montaña", 1, [
    ("Y sí, hasta los {scooters|escúters} de movilidad. Son lentísimos…", [(Q, 417.0, 427.0)], "Scooter de movilidad junto a un camión"),
    ("pero quisimos comprobar si uno aguantaba una caída desde la montaña más alta del mapa. Sin paracaídas.",
     [(L, 41.5, 58.0)], "El scooter en la cima, entre nubes, y el salto", dict(plano="Partida de LazarBeam sin su cámara", align_end=True)),
    ("Aguantó.", [(L, 58.0, 66.5)], "En el aire… aterriza y sigue rodando montaña abajo", dict(pre=2.6, hold=2.6, tono="sorpresa")),
])
it(5, "Para robar un avión, camina hasta la cabina", 1, [
    ("Los aviones de pasajeros tienen tamaño real, y para robar uno hay que subir la escalera, recorrer el pasillo y sentarse a los mandos.",
     [(Q, 356.5, 370.8)], "Jason sube la escalerilla, cruza la cabina y despega"),
])
it(6, "El control del aeropuerto", 1, [
    ("La terminal del aeropuerto se puede recorrer libremente, pero el control de seguridad va en serio.", [(Q, 512.5, 524.0)],
     "Jason entra en el control de seguridad", dict(align_end=True)),
    ("Intenta cruzar el arco con el arsenal de Jason encima… y mira cómo termina.", [(Q, 524.0, 536.0, "t")],
     "El arco pita, un guardia lo derriba, huye y cae", dict(hold=5.45, tono="sorpresa", nocont=True)),
])
it(7, "Ride Me puede vetarte", 1, [
    ("Los conductores de {Ride Me|Ráid Mi}, la aplicación de viajes, odian que no les cierres la puerta.", [(Q, 884.5, 888.8), (Q, 888.8, 893.0)],
     "Viaje nocturno; Jason baja del auto y deja la puerta abierta"),
    ("Y si te pasas con uno, la aplicación te veta durante un tiempo.", [], "Resumen en dos líneas",
     dict(shots=[Gx(None, "list", title="RIDE ME", items=[("No le cierras la puerta: se enoja", AMA), ("Te pasas con él: te vetan de la app", ROJO)],
                    st=[0.2, 1.6])], plano="Gráfico propio")),
])
it(8, "Puedes meterte atrás en la camioneta", 1, [
    ("Por primera vez en la saga, puedes subirte por detrás a casi cualquier vehículo grande.", [(I, 117.5, 129.5)],
     "Lucía abre las puertas traseras de una van; una casa rodante"),
    ("¿Te disparan y no llegas a la puerta del conductor? Abres atrás, te metes y arrancas.", [(I, 129.5, 139.5)],
     "Tiroteo: Lucía se mete por detrás en la van y arranca", dict(hold=0.0)),
    ("¿Y si te busca la policía? Te escondes dentro de una casa rodante.", [(I, 139.5, 146.8)], "Lucía entra en la casa rodante"),
])
it(9, "Autobuses con horario y boleto de 3 dólares", 1, [
    ("Los autobuses también funcionan: cada parada tiene su horario y su ruta.", [(I, 160.7, 171.0)], "Autobús, cartel de la parada, Lucía sube"),
    ("El boleto cuesta tres dólares y, ya adentro, puedes sentarte, platicar con alguien o agarrarte de la barra.", [(I, 171.0, 181.5)],
     "Interior del autobús en marcha"),
    ("Eso sí: algunos choferes tienen tanta prisa por cumplir el horario que no frenan por nadie.", [(I, 181.5, 190.0)],
     "El autobús arrolla a Lucía", dict(hold=0.72, tono="sorpresa")),
])
it(10, "Viajar gratis en el enganche del tren", 1, [
    ("En tren puedes pagar boleto… o viajar gratis, colgado del enganche de un vagón en marcha.", [(I, 229.5, 240.0)],
     "Lucía salta al enganche trasero del tren"),
    ("Las vistas valen la pena.", [(I, 240.0, 252.5)], "El tren cruza un puente sobre el agua", dict(hold=2.2, tono="calma")),
    ("Eso sí, si calculas mal el salto, el viaje se termina antes de empezar.", [(I, 252.6, 258.2)], "Salta al enganche delantero… y cae"),
])
it(11, "Gatear bajo las casas", 1, [
    ("Algunas casas tampoco son decorado por debajo: puedes meterte… a gatas.", [("vpUnder", 2.5, 7.9)],
     "Jason se mete a gatas bajo una casa de madera", dict(plano="Clip de Video Pump (franja 16:9)")),
])
it(12, "El puente levadizo es tuyo", 1, [
    ("Y para cerrar el nivel: el puente levadizo es tuyo.", [(I, 75.5, 82.5)], "Lucía llega en moto a la caseta del puente"),
    ("Entras en la caseta de control, tocas el panel y puedes subirlo, bajarlo o abrirlo del todo.", [(I, 82.5, 95.0)],
     "Panel de control del puente; Jason en otra caseta"),
    ("Con los autos encima. Y con la policía detrás.", [(I, 95.0, 107.0)], "El puente se parte con patrullas encima", dict(hold=2.0)),
    ("También sirve para intentar saltos como este. Con un auto más rápido, eso sí.", [(Q, 928.5, 940.0)],
     "De noche: rampa del puente abierto y salto que no llega", dict(hold=4.5, tono="sorpresa")),
])

# ================================================================ NIVEL 2 · LO VES SI TE FIJAS
it(13, "El pack de cervezas, como un balón", 2, [
    ("Si echas a correr con un {pack|pak} de cervezas, te lo acomodas bajo el brazo como un balón de fútbol americano.", [(Q, 619.5, 629.0)],
     "Jason corre con el pack bajo el brazo", dict(chapter=(2, "LO VES SI TE FIJAS"))),
])
it(14, "Abrir las papas con los dientes", 2, [
    ("Si tiene las dos manos ocupadas, Jason abre la bolsa de papas con los dientes.", [(Q, 633.0, 642.0)], "Jason en la cocina, bolsa a la boca"),
])
it(15, "Abrir una lata con una sola mano", 2, [
    ("Y Lucía, con una mano ocupada, abre la lata con la otra.", [(Q, 642.0, 650.0)], "Lucía en la tienda abre una lata con el pulgar"),
])
it(16, "Puertas con el hombro", 2, [
    ("Con las manos llenas, tampoco busca la manija: empuja la puerta con el hombro.", [(Q, 652.5, 661.0)], "Jason abre la puerta de casa con el hombro"),
])
it(17, "El modo Focus tiene código de colores", 2, [
    ("El modo Focus, que se activa pulsando los dos sticks a la vez, pinta el mundo por colores: blanco para lo que puedes usar, "
     "rojo para enemigos y explosivos, morado para la droga que se puede vender.", [("igFocusS", 0.0, 16.5)],
     "Objetos resaltados en blanco, rojo y morado", dict(plano="Short de IGN (franja 16:9)")),
    ("Al volante, la policía sale en azul. Y al apuntar, marca en amarillo dónde herir o desarmar, y en rojo los puntos letales.",
     [("igFocusS", 16.85, 34.0)], "Patrulla en azul; puntos amarillos y rojos sobre un enemigo"),
])
it(18, "La pantalla de carga existe de verdad", 2, [
    ("Y esta ilustración de la pantalla de carga no es inventada: ese lugar existe en el mapa.", [("vpLoading", 12.0, 20.7)],
     "Ilustración de carga y, después, el mismo sitio en el juego", dict(plano="Clip de Video Pump (franja 16:9)")),
])
it(19, "El pelo tiene vida propia", 2, [
    ("Y el pelo tiene vida propia: se mueve con cada paso, vuela con el viento y flota bajo el agua.", [(Q, 731.97, 738.95)],
     "Lucía camina con el pelo al viento; buceando, el pelo flota", dict(hold=-0.2)),
])
it(20, "Arreglar la casa enamora a Lucía", 2, [
    ("La primera casa de Jason está hecha un desastre, y arreglarla tiene premio.", [("igFixS", 0.0, 6.0)], "La casa de Jason, destartalada"),
    ("Pon paneles de yeso en el cuarto y píntalo, arregla el techo que gotea, la baranda del patio y la escalera de la entrada…",
     [("igFixS", 6.0, 21.0)], "Panel de yeso, pintura, escalera al techo, baranda y escalones"),
    ("y Lucía se enamora un poco más de ti.", [(Q, 699.5, 705.5)], "Jason y Lucía junto al auto", dict(tono="calma")),
])
it(21, "Cada uno tiene su lado de la cama", 2, [
    ("Y al dormir, Jason y Lucía tienen cada uno su lado de la cama. Siempre el mismo, estén donde estén.",
     [(Q, 705.85, 714.68)], "Jason y Lucía en la cama; otra cama, mismos lados", dict(tono="calma")),
])

# ================================================================ NIVEL 3 · LO VES SI HACES EL TONTO
it(22, "55.780 calorías después", 3, [
    ("Te lo prometí. Quisimos ver qué pasaba si Jason comía sin parar. Así empezó.", [(C, 0.3, 6.87), (C, 66.42, 68.95)], "Jason en forma, sin camiseta; el carrito de perros calientes",
     dict(chapter=(3, "LO VES SI HACES EL TONTO"))),
    ("Veintiún días de juego y casi cincuenta y seis mil calorías después, la aplicación de salud lo dice sin rodeos: "
     "sobrepeso, poco músculo, grasa al máximo.", [(C, 672.62, 678.5), (C, 702.02, 704.1), (C, 688.08, 691.89)], "Jason con sobrepeso en la cocina; de frente en el lago; la app: «Overweight · Muscle Low · Body Fat Max»"),
    ("Y el cuerpo cambia de verdad. Para celebrarlo, volvió en traje de baño al puesto de perros calientes donde empezó todo.", [(C, 708.48, 720.8)], "Jason con sobrepeso, en traje de baño, camino del puesto de perros calientes"),
    ("Antes… y después.", [(C, 728.6, 735.0)], "Antes y después, lado a lado", dict(hold=1.2, tono="sorpresa")),
])
it(23, "La canasta que rompe tu propio parabrisas", 3, [
    ("Ojo si estacionas junto al aro de la primera casa de Jason: un buen tiro te puede romper el parabrisas.", [(Q, 156.5, 166.0)],
     "Tiro a canasta bajo la casa; el balón revienta el parabrisas"),
])
it(24, "Puedes recoger la caca de tu perro (y lanzarla)", 3, [
    ("Cuando tu perro hace sus necesidades, puedes recogerlas con una bolsa… o lanzárselas a una bañista, como hicimos nosotros.",
     [("vcKreekPoop", 2.28, 3.58), ("vcKreekPoop", 4.06, 5.33), ("vcKreekPoop", 7.3, 9.92), ("vcKreekPoop", 10.01, 13.5)], "Lucía se agacha junto al patinete; camino a la playa; la bolsa vuela hacia una bañista", dict(plano="Clip de KreekCraft sin su cámara", hold=-0.05)),
])
it(25, "Un cuchillo lanzado abre una puerta", 3, [
    ("Lanza un cuchillo a una puerta y se queda clavado… o la abre de golpe.", [(Q, 916.5, 922.5)], "Lucía lanza un cuchillo y la puerta se abre"),
])
it(26, "Hazle una foto a un desconocido…", 3, [
    ("A algunos no les gusta salir en tus fotos. Fotografiamos a este señor, que nos tiró el cigarro… "
     "y en la siguiente foto lo captamos a punto de soltarnos un puñetazo.", [("vcTomoPho", 3.22, 12.85)],
     "Foto a un desconocido; le lanza el cigarro; segunda foto con el puño en alto (la imagen se congela: es «la foto»)", dict(plano="Clip de Tomo sin su cámara", hold=0.0, freeze_end=True)),
])
it(27, "Cuanto más alto lo lanzas, más salpica", 3, [
    ("El agua es otra liga. La lluvia hace ondas que se cruzan entre sí…", [(Q, 771.5, 776.8)], "Lluvia sobre el agua"),
    ("si tiras a alguien al mar, se forma una ola que se expande… y al volver nadando deja su estela.", [(Q, 776.8, 789.5)],
     "Lucía lanza a un hombre al agua; la ola; él nada de vuelta"),
    ("Y cuanto más alto lo lanzas, más grande es el chapuzón.", [(Q, 790.37, 796.0)], "Lanzado desde un muelle alto: gran salpicadura"),
])
it(28, "Sirenas de mentira", 3, [
    ("Con sirenas en un vehículo que no es de la policía, conseguimos que los autos nos abrieran paso… "
     "hasta que la policía de verdad se dio cuenta.", [("vcTomoSir", 2.21, 9.17), ("vcTomoSir", 10.72, 11.95), ("vcTomoSir", 12.15, 13.5)], "De noche, los autos se apartan; una patrulla reacciona",
     dict(plano="Clip de Tomo sin su cámara", hold=0.15)),
])
it(29, "El disco de freno al rojo", 3, [
    ("Los frenos se calientan y brillan si abusas de ellos.", [(Q, 256.5, 262.0)], "Auto azul frenando en la autopista"),
    ("Y si pierdes una rueda, el disco raspa el asfalto hasta ponerse al rojo vivo.", [(Q, 173.5, 181.0)],
     "De noche, el disco al rojo bajo un auto sin rueda; abolladuras"),
])
it(30, "El volquete descarga de verdad", 3, [
    ("Los volquetes descargan de verdad: la caja se levanta y las rocas caen una a una. Lo probamos encima de unos obreros…",
     [(L, 627.5, 640.0)], "Volquete en una obra; la caja sube y caen las rocas", dict(plano="Partida de LazarBeam sin su cámara")),
    ("y a uno lo dejó enterrado.", [(L, 640.0, 643.5)], "Un obrero bajo las rocas", dict(hold=0.8)),
])
it(31, "La moto regresa por ti", 3, [
    ("", [("vcCohhBike", 0.0, 2.2)], "La moto cae encima de Lucía", dict(dur=2.2, mus=("dembow", 2))),
    ("Lo que acabas de ver nos pasó jugando: Lucía se cayó de la moto… y la moto, que siguió sola, volvió por ella.",
     [("vcCohhBike", 2.2, 11.2)], "Lucía tendida en la calle junto a la moto", dict(plano="Clip de CohhCarnage (retrato centrado)", hold=0.1)),
])
it(32, "Tu pareja es invencible fuera de misión", 3, [
    ("Y para cerrar el nivel, la prueba más extrema. Fuera de las misiones, tu pareja es invencible.", [(I, 433.5, 446.0)],
     "Lucía junto a Jason en pleno tiroteo con la policía", dict(align_end=True)),
    ("Lo comprobamos: dejamos a Lucía en medio de un tiroteo con la policía durante una hora entera… y ni un rasguño.",
     [(I, 446.0, 481.0)], "La policía dispara; Lucía sigue en pie junto a los agentes", dict(hold=1.5, tono="sorpresa")),
])
beat("Si llegaste hasta aquí, ya sabes más de GTA 6 que mucha gente. Dale like y suscríbete, que lo que viene es para obsesivos.",
     id="cta", cta=True, mus=("tropical", 1), tono="animada", hold=0.6, shots=SEQ(("vpRoof", 22.0, 36.0)),
     sb=dict(accion="Jason arreglando el techo (plano tranquilo)", plano="Clip de Video Pump", sonido="Voz + música",
             transicion="Corte", objetivo="Like y suscripción a mitad del vídeo, antes de lo más difícil"))

# ================================================================ NIVEL 4 · LA LETRA PEQUEÑA
it(33, "Testículos de camión", 4, [
    ("Las camionetas pueden llevar colgando… testículos de camión. Así, sin más.", [(Q, 276.4, 284.0)],
     "Autopista; pickup con banderas; detalle del enganche", dict(chapter=(4, "LA LETRA PEQUEÑA"))),
])
it(34, "La letra pequeña del lubricante", 4, [
    ("Muchos objetos tienen letra diminuta que casi nadie va a leer. Como esta lata de lubricante, que promete «mejor penetración».",
     [(Q, 555.5, 574.0)], "Lata de lubricante en una mesa; acercamiento a la etiqueta"),
])
it(35, "Una novela con apodos de ciudades de GTA", 4, [
    ("En casa de Jason hay una novela de la Segunda Guerra Mundial cuyos soldados se apodan como ciudades de GTA: {Liberty|Líberti}, Alderney…", [(Q, 903.6, 904.6), (Q, 905.0, 913.0, "h")],
     "Jason junto a la mesita; «Ashes of Glory»: abre el libro", dict(hold=0.15)),
])
it(36, "«Key Lento», el DVD", 4, [
    ("En una tienda de segunda mano está «Key Lento», guiño a «Cayo Largo», el clásico de {Humphrey Bogart|Jámfri Bógart} de mil novecientos cuarenta y ocho.",
     [(Q, 995.95, 1006.0)], "Póster y DVD de «Key Lento» en la tienda"),
])
it(37, "McClane Ventilation", 4, [
    ("En la tienda de segunda mano de Hamlet se vende la gorra de {McClane Ventilation|Mak Kléin Ventiléishon}… y a unas calles está su almacén. "
     "Todo apunta a {John McClane|Yon Mak Kléin}, el de Duro de matar, y sus famosos conductos de ventilación.", [(Q, 1060.5, 1074.8)],
     "Jason con la gorra McClane; el almacén con el letrero"),
])
it(38, "Un libro sobre un pistolero de RDR2", 4, [
    ("En {Brian's Marina|Bráians Marina} hay un libro sobre Flaco Hernández, un pistolero de Red Dead Redemption 2. "
     "Su autor dice que encontró el cadáver en la nieve… justo donde lo dejó Arthur Morgan.", [("igRdrS", 0.0, 8.0), ("igRdrS", 17.5, 23.0)],
     "El libro abierto en el puerto deportivo", dict(plano="Short de IGN (franja 16:9)", hold=0.2)),
])
it(39, "Love Fist, gira de 1986", 4, [
    ("En un bar cuelga el póster de la gira de {Love Fist|Lov Fist} de mil novecientos ochenta y seis: la banda y el año de GTA Vice City.",
     [(Q, 1100.5, 1111.0)], "Póster de Love Fist en la pared de un bar"),
])
it(40, "El anuncio de Phil Cassidy", 4, [
    ("Y {Phil Cassidy|Fil Kásidi}, de Vice City, ahora tiene armería y anuncio propio en la tele.", [(Q, 1119.82, 1126.0)], "El anuncio de Phil's Ammunition en la tele"),
])
it(41, "El huevo de Pascua literal", 4, [
    ("En lo alto de la torre que hay junto a Hamlet espera un huevo de Pascua. Literal: un huevo en un nido.", [(Q, 1147.5, 1161.0)],
     "Lucía en lo alto de la torre; el nido con el huevo"),
])
it(42, "La casa de la foto filtrada en 2021", 4, [
    ("Y la última de este nivel viene de lejos. En dos mil veintiuno apareció, dentro del remaster de San Andreas, la foto de una casa "
     "que no era de San Andreas.", [("igHouseS", 0.0, 12.0)], "La casa en el juego y la foto enmarcada", dict(plano="Short de IGN (franja 16:9)")),
    ("Los fans dijeron que era un adelanto de GTA 6. Tenían razón: la casa está en {Belleville|Bélvil}… y se puede entrar.", [("igHouseS", 12.0, 22.0)],
     "Jardín y garaje de la casa"),
    ("En el garaje hay un tablero de alguien convencido de que vive en un videojuego: anota que los desconocidos repiten cara, "
     "que la gente atraviesa paredes, que todo gira alrededor del número seis… y que no existen los niños.", [("igHouseS", 22.0, 44.0)],
     "El tablero de la conspiración, nota a nota", dict(hold=0.25, tono="intriga")),
])

# ================================================================ NIVEL 5 · SOLO LO VE UN OBSESIVO
it(43, "Pintura barata con piel de naranja", 5, [
    ("Hay talleres profesionales… y talleres baratos. En los baratos, la pintura queda con «piel de naranja»: rugosa, como la cáscara.",
     [(Q, 197.5, 207.5)], "Taller profesional; el auto azul con la pintura rugosa", dict(chapter=(5, "SOLO LO VE UN OBSESIVO"), hold=-0.1)),
])
it(44, "Rayones en el vidrio y vetas del limpiaparabrisas", 5, [
    ("Los vidrios tampoco son perfectos: con buena luz se ven rayones. Y si llueve, los limpiadores dejan vetas… "
     "algo que solo notarás mirando el celular en primera persona.", [(Q, 207.5, 223.0)], "Parabrisas al sol; el celular en mano bajo la lluvia"),
])
it(45, "Tiza en las bolas de billar", 5, [
    ("Las bolas de billar se manchan de tiza.", [(Q, 939.75, 942.45)], "Bola blanca con puntos de tiza", dict(hold=0.0)),
])
it(46, "La ropa se moja hasta donde tocó el agua", 5, [
    ("La ropa se moja hasta donde tocó el agua.", [(Q, 942.6, 946.0)], "Lucía sale del mar con la ropa mojada solo abajo", dict(hold=0.2)),
])
it(47, "La tele se refleja en el vidrio del cuadro", 5, [
    ("Esta tele se refleja en el vidrio de los cuadros que hay detrás del sillón.", [(Q, 864.5, 866.95), (Q, 867.6, 871.0)],
     "Sala de estar; el cuadro con el reflejo de la tele"),
])
it(48, "El reloj de pie marca la hora real", 5, [
    ("Este reloj de pie funciona… y marca la misma hora que el juego.", [(Q, 1038.3, 1044.0)], "El reloj de pie y la hora en el celular"),
])
it(49, "Los peces proyectan sombra", 5, [
    ("Y bajo el agua, los peces proyectan su sombra en el fondo, mientras la superficie refleja lo de arriba y deforma lo de abajo.",
     [(Q, 798.5, 811.0)], "Agua clara: peces y sus sombras en el fondo"),
])
beat("Y llegamos al número cincuenta. Aviso: es un spoiler del final del capítulo uno. Si todavía no llegas ahí, este es buen momento "
     "para saltar al final del video.", id="spoiler", mus=("storm", 1), tono="intriga", hold=0.8, nivel=5,
     shots=[Gx(None, "spoiler")], sfx=[(0.05, "alarm", 0.25)],
     sb=dict(accion="Aviso de spoiler a pantalla completa", plano="Gráfico propio", sonido="Voz + pulso grave", transicion="Corte",
             objetivo="Avisar antes del spoiler (el nº 50)"))
it(50, "Dolores sigue en casa", 5, [
    ("Al empezar el capítulo dos, la casa de Jason está quemada y el juego te pide que no vuelvas. Pero no está prohibido.",
     [(I, 315.5, 330.0)], "Mapa con la zona vigilada; Jason se acerca a escondidas", dict(mus=("tension", 1), tono="intriga")),
    ("Si esquivas a la policía que vigila, puedes recuperar tu dinero escondido y tus fotos…", [(I, 330.0, 340.0)],
     "Jason bajo la casa quemada recupera el alijo", dict(mus=("tension", 1), tono="intriga", align_end=True)),
    ("y en un nido, junto a la escalera de atrás, sigue Dolores, la serpiente de Jason. Cuidando sus huevos.", [(I, 340.0, 353.0)],
     "Escalera trasera; Dolores enroscada sobre sus huevos", dict(mus=("tension", 2), tono="calma", hold=4.0)),
])

# ================================================================ CIERRE
beat("Esos son los cincuenta. ¿Cuál te pareció el más obsesivo? ¿Y cuál nos faltó? Te leo en los comentarios.", id="e1",
     mus=("tropical", 1), tono="animada", hold=0.8, shots=[Gx(None, "subscribe")], sfx=[(0.1, "pop", 0.35)],
     sb=dict(accion="Logo del canal y botón de suscripción", plano="Gráfico propio", objetivo="Pregunta para comentarios"))
beat("", dur=20.0, mus=("tropical", 1), id="end",
     shots=[Gx(None, "end", title="SIGUIENTE OBSESIÓN", sub="Más GTA 6, contado de otra forma")], trans="fade",
     sb=dict(accion="Pantalla final con vídeos sugeridos", plano="Gráfico propio", objetivo="Siguiente vídeo"))

_resolve()

# todos los planos sin el rótulo de capítulo arriba (lo sustituye el medidor) ni créditos en pantalla
for _b in B:
    for _s in _b["shots"]: _s.setdefault("clean", True)

# ================================================================ ajuste a la narración grabada
# Con timeline.json ya creado, beat a beat y en orden:
#  · align_end: el beat termina justo donde termina su tramo (se recorta por delante), p. ej. el salto antes de «Aguantó».
#  · continuidad: si el primer tramo de un beat sigue el mismo plano donde lo dejó el beat anterior, empieza donde de verdad
#    terminó la imagen del anterior (sin salto adelante dentro de un plano), salvo que entre medias haya un corte del original.
#  · se quitan los planos que empiezan después del final del beat y se anotan en montaje_c50.txt los beats con menos imagen
#    que voz, para corregirlos antes del render.
_TL = os.path.join(_ROOT, FOLDER, "trabajo", "timeline.json")
def _mat_end(b, d):
    """(fuente, segundo del original) donde termina la imagen del beat si dura d segundos."""
    xs = [s_ for s_ in b["shots"] if s_["src"].startswith("x:")]
    if not xs: return None
    s_ = xs[-1]; v, t = s_["src"][2:].split("@")
    return v, float(t) + (d - s_.get("dt", 0.0)) * MZ.rate(v)

def _avail(v, t):
    w = _win(v, t)
    if not w: return 0.0
    cs = [c for c in _cuts(v, *w) if c > t + 0.05]
    return (min([w[1] - 0.13] + cs) - t) / MZ.rate(v)

if os.path.exists(_TL):
    try:
        _tl = json.load(open(_TL)); _rep = []
        assert len(_tl["beats"]) == len(B), "timeline.json no corresponde a este guion"
        _prev = None
        for _b, _bd in zip(B, _tl["beats"]):
            _d = _bd["end"] - _bd["start"]
            if "_segs" in _b:
                segs = list(_b["_segs"])
                if _b.get("align_end") and len(segs) == 1:
                    v, a2, b2 = segs[0]; tot = (b2 - a2) / MZ.rate(v)
                    if _d < tot - 0.05: segs = [(v, b2 - _d * MZ.rate(v), b2)]
                if _prev is not None and "_segs" in _prev[0]:
                    pv, pa, pb = _prev[0]["_decl"][-1]; v, a2, b2 = _b["_decl"][0]
                    me = _mat_end(_prev[0], _prev[1])
                    if pv == v and abs(pb - a2) < 0.05 and me and me[0] == v:
                        E = me[1]; w = _win(v, E)
                        if E < segs[0][1] - 0.1 and w and not [c for c in _cuts(v, *w) if E - 0.05 < c < segs[0][1] + 0.2]:
                            if segs[0][1] - E <= 2.0 and not _b.get("nocont"):
                                segs[0] = (v, E + 0.0, segs[0][2]); _rep.append(f"{_b.get('id')}: continúa el plano desde {E:.2f} (en vez de {a2:.2f})")
                            else: _rep.append(f"SALTO {_b.get('id')}: el plano salta de {E:.2f} a {segs[0][1]:.2f} dentro de la misma toma")
                _b["shots"] = _shots_of(_b, segs)
            _b["shots"] = [s_ for k_, s_ in enumerate(_b["shots"]) if k_ == 0 or s_.get("anchor") or s_.get("dt", 0) < _d - 0.25]
            _xs = [s_ for s_ in _b["shots"] if s_["src"].startswith("x:")]
            if _xs and _b.get("freeze_end"):   # congelado deliberado al final del beat («la foto»): el clip no da más material limpio
                _s = _xs[-1]; _v, _t = _s["src"][2:].split("@"); _s["freeze"] = round(max(0.3, _avail(_v, float(_t)) - 0.2), 2)
                _rep.append(f"CONGELADO {_b.get('id')}: el último plano se congela a los {_s['freeze']:.2f} s (deliberado)")
            if _xs and not _b.get("freeze_end") and not any(s_.get("anchor") for s_ in _xs) and not any(s_.get("end_at") for s_ in _xs):
                _s = _xs[-1]; _v, _t = _s["src"][2:].split("@"); _av = _avail(_v, float(_t))
                if _s.get("dt", 0) + _av < _d - 0.05:
                    _rep.append(f"FALTA IMAGEN {_b.get('id')}: dura {_d:.2f} s, imagen hasta {_s.get('dt', 0) + _av:.2f} s (faltan {_d - _s.get('dt', 0) - _av:.2f} s)")
            _prev = (_b, _d)
        open(os.path.join(_ROOT, FOLDER, "trabajo", "montaje_c50.txt"), "w").write("\n".join(TRIM + _rep) + "\n")
    except Exception as _e:
        import traceback; traceback.print_exc()

# ================================================================ gráficos propios
LV_COL = {1: MAR, 2: MAR, 3: AMA, 4: AMA, 5: ROJO}
NIVELES = {1: "LO VES EN TU PRIMERA HORA", 2: "LO VES SI TE FIJAS", 3: "LO VES SI HACES EL TONTO", 4: "LA LETRA PEQUEÑA", 5: "SOLO LO VE UN OBSESIVO"}

def gauge(c, x, y, lvl, a=1.0, pulse=0.0, big=False):
    """Obsesiómetro: cinco segmentos; se encienden hasta el nivel actual (el último late al cambiar de nivel)."""
    k = 2.2 if big else 1.0; sw, sh, gap = 44 * k, 16 * k, 7 * k
    w = 5 * sw + 4 * gap
    if not big:
        rect(c, x - 16, y - 34, w + 32, 74, ASF, 0.78 * a, r=12)
        draw_text(c, "OBSESIÓMETRO", x, y - 10, "ovmonomd", 17, SAL, 0.9 * a, tracking=3)
    for j in range(5):
        on = j < lvl; col = LV_COL[j + 1] if on else "#3A3F47"
        s = 1 + (0.35 * pulse if j == lvl - 1 else 0)
        cx, cy = x + j * (sw + gap) + sw / 2, y + 8 * k
        c.save(); c.translate(cx, cy); c.scale(s, s)
        rect(c, -sw / 2, -sh / 2, sw, sh, col, a, r=4 * k); c.restore()
    if not big: draw_text(c, f"{lvl}/5", x + w - 2, y - 10, "anton", 22, LV_COL[lvl], a, align="right", tracking=1)
    return w

def g_spoiler(c, t, d, sh, ctx):
    R.panel(c, t, ctx, dark=0.2)
    p = R.ease_out(R.prog(t, 0.05, 0.4)); q = R.ease_out_back(R.prog(t, 0.3, 0.75))
    c.save(); c.translate(R.W / 2, 360); c.scale(q, q)
    rect(c, -330, -95, 660, 190, ROJO, 1, r=26); draw_text(c, "SPOILER", 0, 56, "anton", 132, SAL, 1, align="center", tracking=8); c.restore()
    draw_text(c, "FINAL DEL CAPÍTULO 1", R.W / 2, 560, "anton", 84, SAL, p, align="center", tracking=4)
    draw_text(c, "Nº 50 · si aún no llegas, salta al final del video", R.W / 2, 650, "intersb", 42, "#B8B3A8", p, align="center")
    gauge(c, R.W / 2 - (5 * 44 * 2.2 + 4 * 7 * 2.2) / 2, 800, 5, p, pulse=max(0.0, np.sin(t * 5)) * 0.6, big=True)

R.GFX["spoiler"] = g_spoiler

# ================================================================ capa de rótulos
_IT = {}
def _items(ctx):
    if _IT: return _IT
    T = R.table(ctx); starts = []
    for bi, x in enumerate(T["beats"]):
        b = x["b"]
        if b.get("item"): starts.append((x["bd"]["start"], b["item"], b["nivel"]))
    _IT["starts"] = starts; return _IT

def overlay(c, gt, ctx):
    R.overlay(c, gt, ctx)
    T = R.table(ctx)
    i = max(0, R.bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]
    if sh["src"].startswith("g:") or gt > ctx.total - 20.3: return
    bi = max(0, R.bisect.bisect_right(T["bstarts"], gt) - 1); b = T["beats"][bi]["b"]
    if b.get("cta"): return
    cur = None
    for st, n, lvl in _items(ctx)["starts"]:
        if gt >= st - 0.01: cur = (st, n, lvl)
    if cur is None: return
    st, n, lvl = cur; tt = gt - st
    # medidor (arriba a la derecha): late 1 s cuando cambia de nivel
    first_of_level = n == min(k for k, (r, l) in ITEM.items() if l == lvl)
    pulse = max(0.0, 1 - tt) * abs(np.sin(tt * 9)) if first_of_level else 0.0
    gauge(c, R.W - 300, 52, lvl, 0.95, pulse)
    item_chip(c, n, lvl, tt)

def item_chip(c, n, lvl, tt):
    """Número y rótulo arriba a la izquierda, junto al logo: entra con un rebote; el rótulo se recoge a los 6 s."""
    p = R.ease_out_back(R.prog(tt, 0.05, 0.4)); fold = R.ease_io(R.prog(tt, 6.0, 6.5))
    if p <= 0: return
    num = f"{n:02d}"; rot = ITEM[n][0].upper()
    x, y, h = 92, 26, 66
    c.save(); c.translate(x, y + h / 2); c.scale(p, p); c.translate(-x, -(y + h / 2))
    rect(c, x, y, 92, h, LV_COL[lvl] if lvl != 5 else AMA, 1, r=12)
    draw_text(c, num, x + 46, y + 53, "anton", 52, ASF, 1, align="center", tracking=1)
    if fold < 1:
        f = font("anton", 34); tw = text_w(rot, f, 1) + 40
        ww = tw * (1 - fold)
        if ww > 8:
            c.save(); c.clipRect(gfx.skia.Rect.MakeXYWH(x + 100, y, ww, h))
            rect(c, x + 100, y, tw, h, ASF, 0.88, r=12)
            draw_text(c, rot, x + 120, y + 46, "anton", 34, SAL, 1, tracking=1); c.restore()
    c.restore()

# ================================================================ música, vídeo y miniatura
from videos.ll import music_fn as _ll_music
def music_fn(total, beats_tl):
    import videos.ll as LL
    old = LL.B; LL.B = B
    try: return _ll_music(total, beats_tl)
    finally: LL.B = old

_ST = lambda v: f"{_SCR}/sep/c50/{v}.flac"
_FUENTES = [Q, I, C, L, "igHouseS", "igRdrS", "igFixS", "igFocusS", "vpUnder", "vpLoading", "vpRoof", "vcTomoSir", "vcTomoPho", "vcKreekPoop", "vcCohhBike"]
VIDEO = dict(id="c50", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="obsesion", credit=False,
             title="50 detalles de GTA 6, del más obvio al más obsesivo",
             format="Largo (16:9, 1920×1080, 30 fps) · partidas reales de GTA 6 con su sonido", music="synthpop", music_fn=music_fn,
             voice="host", beats=B, overlay=overlay, grade=None, music_gain=0.24, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)],
                                   "animada": [(0.6, 0.4), (0.7, 0.4)]}),
             game_audio={v: 0.0 for v in _FUENTES}, game_duck_db=-15.0, game_level=-16.0,
             game_audio_stems={v: (_ST(v), 6.0) for v in _FUENTES},
             src_names={Q: "IGN · 99 Incredible Little Details", I: "IGN · 11 Things You Didn't Know You Could Do",
                        C: "IGN · I Fed Jason 55,780 Calories", L: "LazarBeam · Testing Everything In GTA 6",
                        "igHouseS": "IGN · Short de la casa de 2021", "igRdrS": "IGN · Short del libro de RDR2", "igFixS": "IGN · Short de arreglar la casa",
                        "igFocusS": "IGN · Short del modo Focus", "vpUnder": "Video Pump · bajo la casa", "vpLoading": "Video Pump · pantalla de carga",
                        "vpRoof": "Video Pump · el techo", "vcTomoSir": "Tomo · sirenas", "vcTomoPho": "Tomo · fotos",
                        "vcKreekPoop": "KreekCraft · el perro", "vcCohhBike": "CohhCarnage · la moto"},
             retencion={"Primeros 3 s": "El antes y el después de Jason tras 55.780 calorías, con la cifra en la primera frase.",
                        "3-15 s": "La promesa (50, de lo más obvio a lo más obsesivo, todo de partidas reales) sobre tres imágenes raras.",
                        "Cada 30-60 s": "Cambio de curiosidad con número y rótulo; cada nivel cambia de música y de color en el medidor.",
                        "Momentos fuertes": "El puente que se parte con la policía encima; las 55.780 calorías; la caca del perro; la casa de la foto de 2021; Dolores.",
                        "Mitad": "Like y suscripción entre el nivel 3 y el 4, con la promesa de que lo que queda es para obsesivos.",
                        "Final": "Aviso de spoiler y el nº 50: Dolores cuidando sus huevos en la casa quemada."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

def _frame(v, t, out):
    """Fotograma del tramo extraído (1080p) para la miniatura."""
    if os.path.exists(out): return out
    for wa, wb in MZ.windows_for(v):
        if wa <= t < wb:
            import subprocess
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{(t - wa) / MZ.rate(v):.3f}", "-i", MZ.name(v, wa, wb), "-frames:v", "1", out])
            return out

def thumbnail(c, variant="A"):
    """A (principal): Jason en forma frente a Jason con sobrepeso (fotogramas reales de la prueba de IGN), «55.780 KCAL».
    B: Lucía en el puente levadizo que se abre con la policía encima, «50» y el medidor al máximo. C: la tele reflejada en el
    vidrio del cuadro, con un círculo y «¿LO VISTE?»."""
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo")
    rect(c, 0, 0, Wt, Ht, ASF, 1)
    if variant == "A":
        fa = _frame(C, 3.0, f"{base}/mini_fit.png"); fb = _frame(C, 702.5, f"{base}/mini_gordo.png")
        R._bg(c, fa, 0, 0, Wt // 2, Ht, crop=TH_CROP["fit"]); R._bg(c, fb, Wt // 2, 0, Wt // 2, Ht, crop=TH_CROP["gordo"])
        rect(c, Wt // 2 - 5, 0, 10, Ht, AMA, 1)
        rect(c, 22, 22, 210, 76, ASF, 0.9, r=14); draw_text(c, "DÍA 1", 127, 82, "anton", 58, SAL, 1, align="center", tracking=3)
        rect(c, Wt - 252, 22, 230, 76, ASF, 0.9, r=14); draw_text(c, "DÍA 21", Wt - 137, 82, "anton", 58, SAL, 1, align="center", tracking=3)
        rect(c, Wt // 2 - 330, Ht - 158, 660, 128, AMA, 1, r=20)
        draw_text(c, "55.780 KCAL", Wt / 2, Ht - 56, "anton", 108, ASF, 1, align="center", tracking=2)
    elif variant == "B":
        fb = _frame(I, 97.5, f"{base}/mini_puente.png"); R._bg(c, fb, 0, 0, Wt, Ht, crop=TH_CROP["puente"])
        rect(c, 0, 0, 430, Ht, ASF, 0.62)
        draw_text(c, "50", 215, 380, "anton", 340, AMA, 1, align="center", tracking=2)
        rect(c, 30, 440, 370, 78, ROJO, 1, r=14); draw_text(c, "NIVEL OBSESIVO", 215, 497, "anton", 50, SAL, 1, align="center", tracking=2)
        gauge(c, 38, 570, 5, 1.0, big=True)
    else:
        fc = _frame(Q, 866.7, f"{base}/mini_reflejo.png"); R._bg(c, fc, 0, 0, Wt, Ht, crop=TH_CROP["reflejo"])
        cx, cy, rr = TH_CROP["circulo"]
        p = gfx.skia.Paint(Color=gfx.skia.Color(255, 199, 44), Style=gfx.skia.Paint.kStroke_Style, StrokeWidth=14, AntiAlias=True)
        c.drawCircle(cx, cy, rr, p)
        rect(c, 40, Ht - 170, 560, 130, ASF, 0.92, r=20); draw_text(c, "¿LO VISTE?", 320, Ht - 66, "anton", 110, AMA, 1, align="center", tracking=3)

# encuadres de la miniatura (x0, y0, x1, y1 en fracción del fotograma); se ajustan mirando los fotogramas
TH_CROP = {"fit": (0.25, 0.0, 0.75, 1.0), "gordo": (0.40, 0.0, 0.90, 1.0), "puente": (0.0, 0.0, 1.0, 1.0),
           "reflejo": (0.45, 0.05, 1.0, 0.60), "circulo": (1000, 360, 150)}
