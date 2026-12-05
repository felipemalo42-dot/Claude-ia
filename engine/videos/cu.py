"""SHORT_22 — «Dejaron un cadáver en un pueblo de GTA 6… y nadie llamó a la policía en 1 hora» (9:16).

Por qué este tema: es el formato que más se ha visto en español desde el lanzamiento («ESTO PASA SI…»: los experimentos de
Cano rondan 7–9 millones de vistas cada uno; «qué pasa si le das tu arma al cajero», 2,2 millones). Aquí el experimento es
real y está cronometrado en la partida: en GTA 6 la policía solo llega si un NPC la llama.

Experiencia: escándalo (una mujer pasa al lado de un cadáver y sigue) → la regla del juego y el experimento → la referencia
(junto a la carretera: dos minutos y un sheriff) → la escalada absurda (el lago: los pájaros, la gente, la policía ocupada en
otro arresto que discute de arena para gatos, la noche) → el giro (lo llevan a la carretera y por fin llaman… pero por otra
razón) → el contraste (Vice City: menos de tres minutos) → la pregunta abierta (¿y en la isla de los millonarios?) que
contesta el vídeo largo.

Partida: jmwFILMS, «What Happens When NPCs Find a Dead Body in GTA 6?» (KBJzcFvhkBo, 26/11/2026). El autor comenta encima:
bajo la narración suena la pista sin voces (Demucs) y el original solo en los dos huecos donde él calla (comprobado con
reconocimiento de voz): el arresto (453–457 s) y la radio de la policía (816–822 s). Los tiempos vienen de su cronómetro en
pantalla (02:05 con el sheriff, 23:34 al atardecer, «1hr 52s – Police (FINALLY) Called») y de su comentario (Vice City: «two
minutes and 51 seconds», cronómetro 02:50:54). Créditos solo en la descripción y en el comentario fijado.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
JM = "KBJzcFvhkBo"
_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LONG_THUMB = os.path.join(_ROOT, "VIDEO_LARGO_11_GTA6_QUE_PASA_SI", "MINIATURA.png")

beat("Esta mujer acaba de pasar junto a un cadáver en GTA 6… y ni se detuvo.", id="s1", pre=0.1, tono="sorpresa", hold=0.2,
     shots=[S(None, f"v:{JM}@543.3@0.52", z=(1.0, 1.06)), S("y ni se detuvo", f"v:{JM}@540.9@0.38")],
     sfx=[("w:y ni se detuvo", "impact", 0.3)],
     sb=dict(accion="Plano fijo de un estacionamiento junto al lago: una mujer cruza caminando al lado de un cuerpo tirado; Jason la mira desde la cerca",
             plano="General desde lo alto → Jason de espaldas", camara="Acercamiento lento", sonido="Ambiente del juego, sin música al principio",
             transicion="Corte seco", objetivo="Gancho: escándalo visual en el primer fotograma"))
beat("En GTA 6, la policía solo viene si alguien la llama. Un jugador lo puso a prueba en un pueblo.", id="s2", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{JM}@79.0@0.5", step="EL EXPERIMENTO"), S("si alguien la llama", f"v:{JM}@139.0@0.42")],
     sb=dict(accion="Jason baja un cuerpo de la caja de una camioneta junto a la carretera; después espera detrás de una cerca",
             objetivo="La regla del juego y la pregunta: ¿cuánto tardan en llamar?"))
beat("Junto a la carretera: dos minutos, y ya había un sheriff.", id="s3", tono="animada", hold=0.2,
     shots=[S(None, f"v:{JM}@184.0@0.5", step="2 MINUTOS"), S("y ya había", f"v:{JM}@187.0@0.5")],
     sfx=[(0.1, "ding", 0.35)],
     sb=dict(accion="Por los binoculares: la camioneta del sheriff del condado y un agente bajando", objetivo="La referencia: así debería funcionar"))
beat("Luego lo dejó junto al lago. Los primeros en verlo… fueron los pájaros.", id="s4", tono="intriga", hold=0.3,
     shots=[S(None, f"v:{JM}@255.0@0.5"), S("junto al lago", f"v:{JM}@289.0@0.5"), S("Los primeros", f"v:{JM}@291.2@0.45", z=(1.0, 1.08))],
     sb=dict(accion="Jason saca el cuerpo de una camioneta; desde la cerca, el estacionamiento; por los binoculares, un ave junto al cuerpo",
             objetivo="Escalada: humor negro"))
beat("Pasó gente. Pasó la policía… ocupada con otro arresto.", id="s5", tono="animada", hold=0.1,
     shots=[S(None, f"v:{JM}@363.6@0.4"), S("Pasó la policía", f"v:{JM}@431.0@0.5", z=(1.34, 1.36), fy=0.0)],
     sb=dict(accion="Dos mujeres caminando por la calle; un arresto a pocos pasos de Jason («¡Manos arriba!»)", objetivo="Escalada: nadie mira"))
beat("", id="s5b", dur=3.9,
     shots=[S(None, f"v:{JM}@452.9@0.35", ga="orig", z=(1.12, 1.14), fy=0.0, say="Es una vela aromática. También hago… ¿arena para gatos?")],
     sb=dict(accion="Una agente de policía frente a una casa; el detenido se excusa", sonido="Solo el juego (traducido en pantalla)",
             objetivo="Risa: la policía está en otra cosa"))
beat("Veintitrés minutos. Se hizo de noche. Los autos pasaban al lado… y nadie llamó.", id="s6", tono="intriga", hold=0.3,
     shots=[S(None, f"v:{JM}@565.5@0.5", step="23 MINUTOS"), S("Se hizo de noche", f"v:{JM}@737.0@0.5", z=(1.0, 1.06))],
     sfx=[("w:y nadie llamó", "heartbeat", 0.4)],
     sb=dict(accion="El estacionamiento al atardecer; de noche, una camioneta pasa con los faros sobre el cuerpo", objetivo="Tensión: el tiempo pasa"))
beat("Así que lo arrastró hasta la carretera.", id="s7", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{JM}@796.5@0.5")],
     sb=dict(accion="Jason agarra el cuerpo bajo un farol", objetivo="El giro empieza"))
beat("", id="s7b", dur=6.0,
     shots=[S(None, f"v:{JM}@816.0@0.5", ga="orig", step="1 HORA DESPUÉS", say="Atención: reportan una agresión a un cadáver en Grayson.")],
     sb=dict(accion="De noche, junto a una camioneta; suena la radio de la policía", sonido="Solo el juego: la radio (traducida en pantalla)",
             objetivo="Pago: por fin llaman"))
beat("Ojo: no llamaron por el muerto. Llamaron porque alguien lo estaba moviendo.", id="s8", tono="sorpresa", hold=0.3,
     shots=[S(None, f"v:{JM}@801.1@0.5")],
     sfx=[("w:moviendo", "impact", 0.35)],
     sb=dict(accion="Jason carga el cuerpo al hombro hacia los faros", objetivo="Remate: el giro que nadie espera"))
beat("En Vice City, en menos de tres minutos alguien lo vio.", id="s9", tono="animada", hold=0.2,
     shots=[S(None, f"v:{JM}@1007.0@0.45", step="VICE CITY"), S("alguien lo vio", f"v:{JM}@1019.5@0.45")],
     sb=dict(accion="Un cuerpo junto a un camión bajo un puente con murales; dos personas lo encuentran", objetivo="Contraste: la ciudad sí mira"))
beat("¿Y en la isla de los millonarios? Eso, y tres experimentos más, en el vídeo completo.", id="s10", tono="intriga", hold=1.6,
     shots=[S(None, "g:scta", thumb=LONG_THUMB, sub="¿Qué pasa si…? 4 experimentos en GTA 6", cues=["en el vídeo completo"])],
     sfx=[(0.0, "pop", 0.45), ("w:en el vídeo completo", "ding", 0.45)],
     sb=dict(accion="Miniatura del vídeo completo", objetivo="Pregunta abierta y llamada al vídeo largo"))

def music_fn(total, beats_tl):
    """Pulso de misterio con ticks de reloj; casi silencio cuando el juego suena solo (el arresto y la radio)."""
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    y = audio.compose("tension", total + 1.0, energy=[(0.0, 1), (st["s6"][0], 2), (st["s9"][0], 1)], seed=5221)[:n]
    t = np.arange(n) / SR; env = np.ones(n)
    for k in ("s5b", "s7b"):
        s0, s1 = st[k]; env[(t >= s0) & (t < s1)] = 0.1
    k_ = int(0.25 * SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    y = y * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "cu", "SHORT_22_GTA6_NADIE_LLAMO_A_LA_POLICIA", "tension", "policia", "GTA 6 · EXPERIMENTO"
TITLE = "Dejaron un cadáver en un pueblo de GTA 6… y nadie llamó a la policía"

os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)],
                                   "animada": [(0.6, 0.4), (0.7, 0.4)]}),
             game_audio={JM: 0.0}, game_duck_db=-17.0, game_level=-16.0,
             game_audio_stems={JM: (f"{_SCR}/sep/out/htdemucs/{JM}/no_vocals.wav", 6.0)},
             src_names={JM: "jmwFILMS · cuerpos y policía"},
             retencion={"Primeros 3 s": "Una mujer pasa caminando al lado de un cadáver en el primer fotograma, y la voz lo dice.",
                        "Mitad": "La policía está a unos pasos… discutiendo de arena para gatos.",
                        "Final": "El giro (por fin llaman, pero por otra razón) y una pregunta abierta: ¿y en la isla de los millonarios?",
                        "Experiencia": "Un experimento real y cronometrado, con escalada, humor negro y giro."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None

def thumbnail(c):
    """Portada 9:16: la mujer pasando junto al cuerpo (fotograma 4K real) y la promesa del Short."""
    import skia
    from gfx import draw_text, rect
    from videos import dc_render as D
    Wt, Ht = 1080, 1920
    D._bg(c, os.path.join(_ROOT, FOLDER, "trabajo", "portada_fondo.png"), 0, 0, Wt, Ht, crop=(0.3, 0.0, 0.66, 1.0))
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 760)], [skia.Color(22, 24, 27, 250), skia.Color(22, 24, 27, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 760, Wt, 760), g)
    rect(c, 60, 140, 420, 92, "#FFC72C", 1, r=14); draw_text(c, "GTA 6", 270, 212, "anton", 72, "#16181B", 1, align="center", tracking=5)
    draw_text(c, "1 HORA…", 70, Ht - 520, "anton", 150, "#F3F0E9", 1, tracking=2)
    draw_text(c, "Y NADIE", 70, Ht - 335, "anton", 170, "#FFC72C", 1, tracking=2)
    draw_text(c, "LLAMÓ", 70, Ht - 100, "anton", 170, "#FFC72C", 1, tracking=2)
