"""VIDEO_LARGO_8 — «Investigamos a Mandy: ¿la vecina más peligrosa de GTA 6?» (16:9). Solo GTA 6. Investigación con pistas.

Experiencia: una investigación que va de menos a más. Arranca con el «dedo» que sale del desagüe, presenta la visita, va
sumando pistas (el fregadero, el patio, el maletero, la obsesión, los mensajes), da la palabra a la defensa y cierra con el
expediente completo y la pregunta al espectador. La conexión final: el «dedo» del desagüe y el mensaje en el que Mandy dice que
le cortaría a Jason «todos los dedos».

Partidas reales:
- GTA Series, «GTA 6 Mission #7 - Pipework (Chapter 1)» (PS5 Pro, 4K, sin comentarista): toda la misión con su sonido; se
  recorta el logo del canal y los subtítulos del juego. Las frases de Mandy suenan en las pausas y la narradora las traduce.
- IGN, «GTA 6: Is Mandy Harboring a Dark Secret? | All the Creepy Clues» (21/11/2026): el primer plano del objeto, el patio
  (ácido, sierras, tumba), el maletero (cuerda, cinta, cuchillo de carnicero, ácido) y los mensajes. Solo imagen (lleva locutor).
Datos: IGN, «Can you date Mandy in GTA 6?» (no se puede salir con ella; «la estrella inesperada del juego»).
Lo de que Mandy sea una asesina es una teoría: el juego nunca lo confirma, y así se cuenta.
"""
import os
import numpy as np
import audio
from videos import dc_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
P, I = "gyGEkYIcpYY", "nMZowx_HKzM"
def X(v, t, **k): return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.05), **k})
def XA(anchor, v, t, **k): return S(anchor, f"x:{v}@{t}", **{"z": (1.0, 1.05), **k})
def C(anchor, q, who): return S(anchor, "g:quote", q=q, who=who)
ZIN = dict(z=(1.0, 1.22))     # acercamiento lento: momentos de descubrimiento

# ================================================================ APERTURA
beat("Esto acaba de salir del desagüe de Mandy.", pre=0.2, id="o01", mus=("tension", 1), tono="intriga", hold=1.3,
     shots=[X(P, 275.9, **ZIN)], sfx=[(0.0, "riser", 0.3)],
     sb=dict(accion="Jason, tumbado bajo el fregadero, saca algo del desagüe y Mandy se lo arranca de la mano", plano="Contrapicado bajo el fregadero",
             camara="Acercamiento lento", sonido="Se oye a Mandy: «Oops, forgot about that»", objetivo="Gancho: un objeto que no debería estar ahí"))
beat("Ella se lo quita de la mano antes de que Jason pueda verlo bien.", id="o02", mus=("tension", 1), tono="intriga",
     shots=[X(P, 279.7)], sfx=[])
beat("Pero si congelas la imagen y te acercas… parece un dedo humano.", id="o03", mus=("tension", 2), tono="sorpresa", hold=0.5,
     shots=[X(I, 84.8, z=(1.05, 1.3))], sfx=[("w:dedo", "impact", 0.5)],
     sb=dict(plano="Detalle del objeto", camara="Zoom de revelación", sonido="Golpe sordo en «dedo»", objetivo="Revelación del gancho"))
beat("Internet se ha enamorado de Mandy, la vecina de Jason. Así que hoy vamos a su casa a comprobar si hace bien. Cinco pistas. Y al final, el veredicto lo das tú.",
     id="o04", mus=("tension", 2), tono="animada",
     shots=[X(P, 100.6), S("Cinco pistas", "g:cover", kicker="EXPEDIENTE ABIERTO", lines=["EL CASO", "MANDY"], sub="cinco pistas · un veredicto")],
     sfx=[("w:Cinco pistas", "stamp", 0.45)],
     sb=dict(objetivo="Promesa clara a los 15 s: qué vamos a descubrir y por qué quedarse"))

# ================================================================ 1. LA VISITA
beat("Todo empieza con una llamada. Brian, el casero, tiene un problema: Mandy vuelve a ir atrasada con el alquiler. Y no quiere mandar a cualquiera.",
     id="c1a", chapter=(1, "LA VISITA"), mus=("mystery", 1), tono="calma",
     shots=[X(P, 12.0)], sfx=[],
     sb=dict(accion="Jason conduce mientras habla por teléfono", sonido="Motor y la voz de Brian por debajo", transicion="Continuidad del trayecto"))
beat("Jason intenta librarse… pero Brian insiste: «Ella solo te quiere a ti».", id="c1b", mus=("mystery", 1), hold=0.6,
     shots=[X(P, 37.0)], sfx=[])
beat("Así que allá va, a un barrio tranquilo… donde nada es tan tranquilo como parece.", id="c1c", mus=("mystery", 1), hold=2.2,
     shots=[X(P, 60.0), XA("donde nada", P, 84.0)], sfx=[],
     sb=dict(sonido="Al llegar, los vecinos discuten a gritos (sonido del juego, en la pausa)", objetivo="Primer toque de humor y ambiente"))
beat("Mandy le abre con una sonrisa: «Vaya, mira quién está aquí». Pero hay un problema: no piensa pagar hasta que alguien le arregle el fregadero.",
     id="c1d", mus=("mystery", 1),
     shots=[X(P, 99.0), XA("Pero hay un problema", P, 107.2)], sfx=[])
beat("Jason ya se lo veía venir: «¿Así que esta vez es el fregadero?». Porque en casa de Mandy, las cosas se rompen mucho.",
     id="c1e", mus=("mystery", 1), tono="calma",
     shots=[X(P, 115.6), XA("Porque en casa", P, 126.2)], sfx=[])
beat("Dentro, ella va un momento al dormitorio a por su portátil… y suelta esto.", id="c1f", mus=("mystery", 1), hold=5.6,
     shots=[X(P, 136.0), XA("y suelta esto", P, 148.8)], sfx=[],
     sb=dict(sonido="Pausa larga: se oye a Mandy en el juego («I'm not gonna jump you… unless you want me to?»)",
             objetivo="Dejar que la escena hable sola"))
beat("«Tranquilo, no me voy a lanzar encima… a menos que tú quieras». Jason ni se inmuta. Va a lo suyo: el desatascador, la llave inglesa… y el fregadero.",
     id="c1g", mus=("mystery", 2), tono="sorpresa",
     shots=[X(P, 164.0), XA("Jason ni se inmuta", P, 176.0), XA("el desatascador", P, 193.5), XA("la llave inglesa", P, 205.5), XA("y el fregadero", P, 214.0)],
     sfx=[("w:desatascador", "pop", 0.3)],
     sb=dict(plano="Del dormitorio al baño y a la cocina", transicion="Cortes en acción, al ritmo de la enumeración", objetivo="Humor y avance rápido"))

# ================================================================ 2. PISTA 1: EL FREGADERO
beat("Mientras Jason trabaja tumbado bajo el fregadero, Mandy le cuenta su pasatiempo favorito: cotillear Snapmatic, la red social del juego.",
     id="c2a", chapter=(2, "PISTA 1 · EL FREGADERO"), mus=("mystery", 2),
     shots=[X(P, 233.0), XA("su pasatiempo", P, 242.0)], sfx=[],
     sb=dict(plano="Contrapicado desde el desagüe, con Mandy de pie", objetivo="Situar la primera pista"))
beat("«Puedes enterarte de todo sobre alguien: qué música escucha, con quién salía… o a qué gimnasio va».", id="c2b", mus=("mystery", 2),
     shots=[X(P, 249.5)], sfx=[])
beat("Jason se lo dice claro: «Eso se llama acosar, Mandy». Y ella, tan tranquila: «No es acosar si ya os conocéis en persona».",
     id="c2c", mus=("mystery", 2), tono="sorpresa",
     shots=[X(P, 258.6), XA("Y ella", P, 262.4)], sfx=[])
beat("Y entonces lo confiesa: «Solo quiero saber por qué tengo que estar rompiendo electrodomésticos para que vengas a verme».",
     id="c2d", mus=("mystery", 2), tono="intriga",
     shots=[X(P, 266.6)], sfx=[])
beat("Rompiendo. A propósito.", id="c2e", pre=0.6, mus=("tension", 1), tono="intriga", hold=0.6,
     shots=[X(P, 272.4, **ZIN)], sfx=[("w:propósito", "stamp", 0.4)],
     sb=dict(sonido="Silencio breve antes y después", objetivo="Primera conexión: el fregadero no se atascó solo"))
beat("Y justo en ese momento, sale lo que viste al principio. En otra partida se ve aún mejor: Mandy se lo arranca de la mano, dice «uy, se me olvidó»… y cambia de tema: «ya te mandé el alquiler».",
     id="c2f", mus=("tension", 2),
     shots=[X(I, 78.6), XA("dice «uy", I, 80.4), XA("y cambia de tema", P, 283.2)], sfx=[],
     sb=dict(gameplay="La misma escena en la partida de IGN", objetivo="Confirmar el hallazgo desde otro ángulo"))
beat("Si amplías la imagen, se distingue una uña… y algo que parece hueso. Guárdate esta palabra: dedo. Volverá a aparecer.",
     id="c2g", mus=("tension", 2), tono="intriga",
     shots=[X(I, 88.3, **ZIN), XA("Guárdate", I, 173.4, **ZIN)], sfx=[("w:dedo", "impact", 0.4)],
     sb=dict(camara="Acercamiento", objetivo="Pregunta abierta que se resuelve en la pista 5"))

# ================================================================ 3. PISTA 2: EL PATIO
beat("Con el fregadero arreglado, cualquiera se iría a casa. Pero si das la vuelta a la casa de Mandy…",
     id="c3a", chapter=(3, "PISTA 2 · EL PATIO"), mus=("mystery", 1), tono="intriga",
     shots=[X(P, 287.6), XA("Pero si das la vuelta", I, 95.6)], sfx=[])
beat("…encuentras garrafas y bidones de ácido, sierras… y, según la guía de IGN, cosas que servirían para deshacerse de un cuerpo.",
     id="c3b", mus=("tension", 1),
     shots=[X(I, 99.7, **ZIN), XA("sierras", I, 103.3), XA("y, según", I, 105.4)], sfx=[("w:cuerpo", "impact", 0.35)],
     sb=dict(plano="Modo enfoque del juego, como unos prismáticos", objetivo="Las pruebas empiezan a pesar"))
beat("Y justo al lado, tierra removida. Algo que parece una tumba… recién cavada.", id="c3c", pre=0.8, mus=("tension", 2), tono="intriga", hold=0.8,
     shots=[X(I, 107.4)], sfx=[],
     sb=dict(sonido="Silencio antes de la frase", objetivo="Momento de más tensión de la primera mitad"))

beat("Antes de abrir el maletero: si te gusta investigar Vice City con nosotros, dale like y suscríbete a Sal y Asfalto. Así sabemos que quieres más casos como este.",
     id="cta", cta=True, mus=("mystery", 1), tono="animada",
     shots=[X(P, 350.0), S("dale like", "g:subscribe")], sfx=[("w:dale like", "ding", 0.45), ("w:suscríbete", "pop", 0.45)])

# ================================================================ 4. PISTA 3: EL MALETERO
beat("El coche de Mandy está aparcado delante de casa. Y su maletero se puede abrir.",
     id="c4a", chapter=(4, "PISTA 3 · EL MALETERO"), mus=("mystery", 2),
     shots=[X(I, 111.8)], sfx=[])
beat("Dentro: una cuerda, cinta, más ácido… y un cuchillo de carnicero.", id="c4b", pre=0.5, mus=("tension", 2), tono="intriga",
     shots=[X(I, 116.0), XA("Dentro", I, 119.2, **ZIN)], sfx=[("w:carnicero", "impact", 0.4)])
beat("Que, siendo justos, también podría ser el maletero de alguien que hace muchas barbacoas.", id="c4c", mus=("mystery", 1), tono="calma",
     shots=[X(I, 122.6)], sfx=[],
     sb=dict(objetivo="Respiro de humor antes de la parte más incómoda"))

# ================================================================ 5. PISTA 4: LA OBSESIÓN
beat("Volvamos al salón. Antes de que Jason se vaya, Mandy le corta el paso: «¿Por qué no te gusto? ¿Con quién estás?».",
     id="c5a", chapter=(5, "PISTA 4 · LA OBSESIÓN"), mus=("tension", 1),
     shots=[X(P, 297.0), XA("Mandy le corta", P, 302.6)], sfx=[])
beat("Ha preguntado en el bar Rusty Anchor… y sabe que Jason tiene una exnovia en la cárcel. Sí: Lucía.",
     id="c5b", mus=("tension", 1),
     shots=[X(P, 313.6), XA("Sí: Lucía", P, 320.4)], sfx=[("w:Lucía", "ding", 0.4)])
beat("«¿Qué tiene una presidiaria que no tenga yo?». Y luego, esto…", id="c5c", mus=("tension", 2), tono="intriga", hold=2.6,
     shots=[X(P, 329.4), XA("Y luego", P, 334.6)], sfx=[],
     sb=dict(sonido="Pausa: se oye a Mandy gritar «You and me, we were supposed to get married!»", objetivo="Que la escena estalle sola"))
beat("«Tú y yo… íbamos a casarnos». A lo que Jason responde lo que todos pensamos: «¡Si apenas nos conocemos!».",
     id="c5d", mus=("tension", 2), tono="sorpresa",
     shots=[X(P, 337.6), XA("A lo que Jason", P, 339.0)], sfx=[])
beat("Mandy lo echa de casa. Y fuera, los vecinos siguen a gritos. En este barrio, nadie es normal.", id="c5e", mus=("mystery", 1), tono="calma", hold=1.4,
     shots=[X(P, 343.0), XA("Y fuera", P, 355.0), XA("En este barrio", P, 365.0)], sfx=[],
     sb=dict(sonido="Los vecinos discutiendo, en la pausa", transicion="Salida de la casa a la calle", objetivo="Bajar la tensión antes de la última pista"))

# ================================================================ 6. PISTA 5: LOS MENSAJES
beat("Días después, a Jason le llega un mensaje de Mandy. Y es largo.", id="c6a", chapter=(6, "PISTA 5 · LOS MENSAJES"), mus=("mystery", 2),
     shots=[X(I, 152.6)], sfx=[("w:mensaje", "pop", 0.35)])
beat("«Sé lo que eres, Jason. Te crees un buen tipo porque haces lo mínimo… pero en realidad eres un raro inseguro y malvado».",
     id="c6b", mus=("mystery", 2),
     shots=[X(I, 155.4, z=(1.1, 1.3), f=(0.5, 0.45))], sfx=[])
beat("Y entonces: «Si no fueras tan guapo, te cortaría todos los dedos… para que te volvieras loco y ninguna chica te quisiera nunca más».",
     id="c6c", pre=0.8, mus=("tension", 2), tono="intriga",
     shots=[X(I, 160.6, z=(1.2, 1.45), f=(0.5, 0.55))], sfx=[("w:dedos", "impact", 0.45)],
     sb=dict(plano="El texto del móvil, ampliado", camara="Acercamiento a la frase de los dedos", objetivo="La conexión con el desagüe"))
beat("Los dedos. Otra vez.", id="c6d", pre=0.6, mus=("tension", 2), tono="sorpresa", hold=0.6,
     shots=[X(I, 89.4, **ZIN)], sfx=[("w:Otra vez", "stamp", 0.45)])
beat("Y remata: «Pero yo no te haría eso, porque soy una BUENA PERSONA… no como tú».", id="c6e", mus=("mystery", 1), tono="calma",
     shots=[X(I, 165.2, z=(1.15, 1.3), f=(0.5, 0.7))], sfx=[])

# ================================================================ 7. LA DEFENSA
beat("Ahora, seamos justos con Mandy. Para mucha gente es la gran sorpresa de GTA 6: IGN la llama la estrella inesperada del juego. Y la pregunta que más se repite es si se puede salir con ella.",
     id="c7a", chapter=(7, "LA DEFENSA"), mus=("tropical", 1), tono="calma",
     shots=[X(I, 188.6), XA("IGN la llama", I, 194.4), XA("Y la pregunta", P, 150.6)], sfx=[])
beat("La respuesta es no. Según la guía de IGN, puedes pasarte por su casa a ver qué hace… y poco más.", id="c7b", mus=("tropical", 1),
     shots=[X(I, 182.6), XA("puedes pasarte", P, 370.0)], sfx=[])
beat("Y en su defensa: el juego nunca dice que Mandy haya matado a nadie. No hay confesión, ni cadáver, ni policía. Solo pistas… y el humor negro de Rockstar.",
     id="c7c", mus=("tropical", 1), tono="calma",
     shots=[X(P, 375.0), XA("No hay confesión", I, 15.0), XA("Solo pistas", P, 122.0)], sfx=[],
     sb=dict(objetivo="Equilibrio: es una teoría, no un hecho"))

# ================================================================ 8. EL VEREDICTO
beat("Repasemos el expediente. Un dedo en el desagüe. Ácido y sierras en el patio. Una tumba recién cavada. Cuerda, cinta y un cuchillo en el maletero. Electrodomésticos rotos a propósito. Y un mensaje que amenaza con cortar dedos.",
     id="r0a", chapter=(8, "EL VEREDICTO"), mus=("tension", 2), tono="animada",
     shots=[S(None, "g:list", title="EL CASO MANDY", subt="Las cinco pistas",
              items=["Un dedo en el desagüe", "Ácido y sierras", "Una tumba recién cavada", "Cuerda, cinta y cuchillo", "Electrodomésticos rotos", "«Te cortaría los dedos»"],
              cues=["Un dedo", "Ácido", "Una tumba", "Cuerda", "Electrodomésticos", "Y un mensaje"])], sfx=[],
     sb=dict(plano="Expediente en pantalla, punto a punto", objetivo="Recompensa: todas las pistas juntas"))
beat("¿Casualidad? Puede ser. Pero Rockstar dejó demasiadas pistas como para no sospechar.", id="r0b", mus=("tension", 2), tono="intriga",
     shots=[X(I, 198.6), XA("Pero Rockstar", I, 205.0)], sfx=[])
beat("Ahora te toca a ti: ¿Mandy es inocente… o la vecina más peligrosa de Vice City? Déjalo en los comentarios. Y suscríbete: en Sal y Asfalto, el próximo caso ya está abierto.",
     id="r01", mus=("tension", 1), hold=0.8, tono="animada",
     shots=[C(None, "¿Mandy es inocente… o la vecina más peligrosa de Vice City?", "TU VEREDICTO, EN LOS COMENTARIOS"), S("Y suscríbete", "g:subscribe")],
     sfx=[("w:suscríbete", "pop", 0.45)])
beat("", dur=20.0, mus=("tension", 1), id="end", shots=[S(None, "g:end")], trans="fade")

def music_fn(total, beats_tl):
    segs = []
    for b, bd in zip(B, beats_tl):
        st, lv = b.get("mus", ("tension", 1))
        if segs and segs[-1]["style"] == st: segs[-1]["en"].append((bd["start"] - segs[-1]["t0"], lv))
        else: segs.append(dict(style=st, t0=bd["start"], en=[(0.0, lv)]))
    n = int(total * audio.SR); out = np.zeros((n, 2)); xf = 1.2
    for i, sg in enumerate(segs):
        t1 = segs[i + 1]["t0"] if i + 1 < len(segs) else total
        a0 = max(0.0, sg["t0"] - (xf / 2 if i else 0)); dur = (t1 - a0) + (xf / 2 if i + 1 < len(segs) else 0)
        en = [(max(0.0, tt + (sg["t0"] - a0)), lv) for tt, lv in sg["en"]]
        y = audio.compose(sg["style"], dur, energy=en, seed=9400 + 17 * i, key_shift=0)
        L = len(y); s = int(a0 * audio.SR)
        fi = int((xf if i else 0.05) * audio.SR); y[:fi] *= np.linspace(0, 1, fi)[:, None] ** 1.2
        fo = int(xf * audio.SR)
        if i + 1 < len(segs) and L > fo: y[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
        e = min(n, s + L); out[s:e] += y[: e - s]
    return out / (np.abs(out).max() + 1e-9) * 0.8

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "VIDEO_LARGO_8_GTA6_EL_CASO_MANDY"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)
VIDEO = dict(id="md", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="terror", credit=False,
             title="Investigamos a Mandy: ¿la vecina más peligrosa de GTA 6?",
             format="Largo (16:9, 1920×1080, 30 fps) · escenas reales del juego con su sonido", music="mystery", music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.26, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={P: -2.0}, game_duck_db=-15.0, src_names={P: "GTA Series · misión «Pipework»", I: "IGN · pistas de Mandy"},
             retencion={"Primeros 15 s": "Un objeto sale del desagüe, Mandy lo arranca de la mano y el zoom muestra lo que parece un dedo; promesa: cinco pistas y un veredicto.",
                        "Minuto 1": "Ya estamos en camino a casa de Mandy, con la voz de Brian y los vecinos gritando: la historia avanza, no hay contexto suelto.",
                        "Mitad": "Pista 2 (ácido, sierras y la tumba) y el maletero: la tensión sube; la llamada a la acción llega antes de abrirlo.",
                        "Final": "El mensaje de los dedos conecta con el desagüe; la defensa equilibra; el expediente reúne todo y el espectador emite su veredicto.",
                        "Experiencia": "Una investigación con escenas reales y su sonido, no una lista de curiosidades."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

def thumbnail(c):
    """Fotograma real de Mandy + «EL CASO MANDY» (sin spoilers: la pista del dedo no se ve)."""
    import skia
    from gfx import draw_text, rect
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo")
    R._bg(c, os.path.join(base, "miniatura_fondo.png"), 0, 0, Wt, Ht)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 330)], [skia.Color(10, 6, 10, 245), skia.Color(10, 6, 10, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 330, Wt, 330), g)
    rect(c, 40, 36, 470, 64, "#E5483B", 1, r=12); draw_text(c, "EXPEDIENTE ABIERTO", 275, 84, "anton", 44, "#FFFFFF", 1, align="center", tracking=3)
    draw_text(c, "¿QUÉ ESCONDE", Wt / 2, Ht - 140, "anton", 104, "#FFFFFF", 1, align="center", tracking=2)
    draw_text(c, "MANDY?", Wt / 2, Ht - 40, "anton", 96, "#FFC72C", 1, align="center", tracking=4)
