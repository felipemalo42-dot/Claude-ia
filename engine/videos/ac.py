"""SHORT_18 — «Robó un coche en GTA 6… y el coche la secuestró» (9:16). Solo GTA 6. Humor: situación normal que se vuelve absurda.

Partida real sin comentarista: Sirloin, «Don't steal a Tesla in GTA 6, you will regret it…» (24/11/2026, 4K). Lucía roba un
coche eléctrico en un aparcamiento; el sistema antirrobo cierra puertas y ventanillas, el coche se conduce solo y, mientras llega
la policía, su asistente le recomienda respirar hondo, le niega la música («considera comprarte un vehículo propio»), le ofrece
llamar a su abogado «por una pequeña tarifa», le lee la reseña de un preso feliz («cinco estrellas»), le recuerda los 15 años de
cárcel («5.479 días para considerar una compra de nuestra nueva gama») y desactiva el volante («el uso de la fuerza podría rayar la
tapicería de microfibra»). Cuando el coche se detiene, Lucía sale y lo hace explotar.
El sonido de la partida (la voz del coche en inglés, el motor, la explosión) suena bajo la narración y respira en las pausas.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
T = "c702ZjW9ESw"
LOW = dict(z=(1.24, 1.28), fy=0.0)      # recorte vertical sin los subtítulos en inglés ni el logo de abajo

beat("Lucía acaba de robar este coche… y el coche acaba de secuestrarla.", id="s1", pre=0.1, tono="sorpresa",
     shots=[S(None, f"v:{T}@206.4@0.58", top="LUCÍA, AL VOLANTE", **LOW), S("y el coche", f"v:{T}@121.0@0.45", top="SIN CONDUCTOR", **LOW)],
     sfx=[(0.0, "riser", 0.35), ("w:secuestrarla", "impact", 0.45)],
     sb=dict(accion="Lucía dentro, el coche gira solo por el aparcamiento", plano="Primer plano en el asiento y plano general del coche",
             sonido="Motor eléctrico y el golpe en «secuestrarla»", objetivo="Gancho: algo no cuadra en los 3 primeros segundos"))
beat("En cuanto detecta el robo, cierra las puertas, se conduce solo… y la pasea por el aparcamiento hasta que llegue la policía.", id="s2",
     shots=[S(None, f"v:{T}@2.0@0.50", top="EL APARCAMIENTO", **LOW), S("se conduce solo", f"v:{T}@166.0@0.45", **LOW),
            S("hasta que llegue", f"v:{T}@196.0@0.50", **LOW)],
     sfx=[("w:cierra", "pop", 0.35)],
     sb=dict(accion="El coche baja rampas y da vueltas sin control", camara="Seguimiento por detrás", transicion="Corte en movimiento"))
beat("Y mientras tanto, le habla. «Ante tu inminente arresto, te sugiero meditar. Toma aire contando hasta seis… y suéltalo contando hasta seis».", id="s3",
     pre=1.6, tono="calma",
     shots=[S(None, f"v:{T}@24.6@0.50", top="EL ASISTENTE DEL COCHE", **LOW), S("«Ante tu", f"v:{T}@90.0@0.60", **LOW)],
     sfx=[],
     sb=dict(sonido="Antes de la frase se oye al coche en inglés, solo (1,6 s); después, la narradora lo traduce en calma",
             objetivo="Primer chiste: el coche te calma para que te detengan"))
beat("¿Música? «Lo siento, no tienes permiso. Considera comprarte un coche propio».", id="s4", tono="sorpresa",
     shots=[S(None, f"v:{T}@50.0@0.50", **LOW), S("«Lo siento", f"v:{T}@74.0@0.58", **LOW)], sfx=[("w:propio", "ding", 0.4)])
beat("Le ofrece llamar a su abogado… por una pequeña tarifa. Y le lee la reseña de un preso feliz: «La cárcel de Hamlet me cambió la vida. Cinco estrellas».",
     id="s5", shots=[S(None, f"v:{T}@100.0@0.55", **LOW), S("Y le lee", f"v:{T}@126.0@0.45", top="RESEÑAS DE LA CÁRCEL", **LOW)],
     sfx=[("w:Cinco estrellas", "ding", 0.4)],
     sb=dict(objetivo="Escalada: cada frase del coche es más absurda que la anterior"))
beat("Y remata: «Te esperan quince años de cárcel. Son cinco mil cuatrocientos setenta y nueve días para considerar una compra de nuestra nueva gama».",
     id="s6", tono="sorpresa",
     shots=[S(None, f"v:{T}@176.0@0.50", **LOW), S("Son cinco mil", f"v:{T}@186.0@0.58", **LOW)], sfx=[("w:nueva gama", "stamp", 0.45)])
beat("Lucía intenta tomar el volante. «Control manual desactivado por tu seguridad. Y no uses la fuerza: podrías rayar la tapicería».",
     id="s7", pre=0.4,
     shots=[S(None, f"v:{T}@238.8@0.60", top="EL VOLANTE", **LOW), S("«Control manual", f"v:{T}@241.8@0.62", **LOW)],
     sfx=[("w:tapicería", "pop", 0.4)],
     sb=dict(accion="Lucía forcejea con el volante", plano="Primer plano dentro del coche", objetivo="Clímax de la tensión"))
beat("Así que, en cuanto el coche se para y consigue salir… le deja su propia reseña.", id="s8", hold=1.4, tono="intriga",
     shots=[S(None, f"v:{T}@261.6@0.40", **LOW), S("y consigue salir", f"v:{T}@264.6@0.40", **LOW), S("le deja", f"v:{T}@283.8@0.42", **LOW)],
     sfx=[],
     sb=dict(accion="Sale a trompicones y lanza un explosivo; el coche estalla", sonido="Silencio breve antes de la explosión del juego",
             transicion="Corte seco a la explosión", objetivo="Resolución: la venganza"))
beat("Una estrella.", id="s9", tono="sorpresa",
     shots=[S(None, f"v:{T}@289.6@0.48", **LOW)], sfx=[("w:estrella", "stamp", 0.5)])
beat("Suscríbete para más locuras de GTA 6.", id="s10", hold=1.6,
     shots=[S(None, "g:sub", lines=["Más locuras de GTA 6", "con partidas reales"])], sfx=[(0.0, "pop", 0.45)])

def music_fn(total, beats_tl):
    y = audio.compose("synthwave", total + 1.0, energy=[(0.0, 1), (beats_tl[2]["start"], 1), (beats_tl[4]["start"], 2), (beats_tl[6]["start"], 3),
                                                         (beats_tl[7]["start"], 1), (beats_tl[-1]["start"], 2)], seed=9180)
    n = int(total * audio.SR); y = y[:n]; fo = int(1.0 * audio.SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "ac", "SHORT_18_GTA6_EL_COCHE_QUE_SECUESTRA", "synthwave", "arcade", "GTA 6 · LOCURAS"
TITLE = "Robó un coche en GTA 6… y el coche la secuestró"

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={T: -3.0}, game_duck_db=-17.0, src_names={T: "Sirloin · coche antirrobo"},
             retencion={"Primeros 3 s": "Lucía dentro de un coche que se conduce solo: «y el coche acaba de secuestrarla».",
                        "A los 15 s": "Primer chiste del asistente (respirar hondo para que te detengan).",
                        "Mitad": "Escalada: música denegada, abogado de pago, reseña de la cárcel, 5.479 días para comprar.",
                        "Final": "Pausa, explosión del juego y remate: «una estrella».",
                        "Experiencia": "Una historia con giro y humor, no una explicación del sistema antirrobo."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None
