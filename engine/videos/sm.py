"""SHORT_19 — «Le arreglas el fregadero a tu vecina en GTA 6… y sale esto» (9:16). Solo GTA 6. Mini historia en segunda persona.

Partidas reales: GTA Series, misión «Pipework» (sin comentarista; sonido del juego) e IGN, «Is Mandy Harboring a Dark Secret?»
(solo imagen). Los datos (el objeto que parece un dedo, el ácido, las sierras, la tumba y el mensaje de los dedos) son los mismos
que el vídeo largo «El caso Mandy», contados como una historia vivida por el espectador. Es una teoría: el juego no lo confirma.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
P, I = "gyGEkYIcpYY", "nMZowx_HKzM"
LOW = dict(z=(1.12, 1.16), fy=0.0)

beat("Vas a arreglarle el fregadero a tu vecina en GTA 6… y del desagüe sale esto.", id="s1", pre=0.1, tono="intriga", hold=0.8,
     shots=[S(None, f"v:{P}@266.4@0.42", top="LA VECINA: MANDY", **LOW), S("y del desagüe", f"v:{P}@275.0@0.40", **LOW)],
     sfx=[(0.0, "riser", 0.35)],
     sb=dict(objetivo="Gancho: algo sale del desagüe en los primeros 3 segundos"))
beat("Ella te lo arranca de la mano: «Uy, se me olvidó».", id="s2", tono="sorpresa",
     shots=[S(None, f"v:{P}@278.0@0.40", **LOW)], sfx=[("w:olvidó", "pop", 0.4)])
beat("Pero si te acercas… parece un dedo humano.", id="s3", pre=0.4, tono="intriga", hold=0.5,
     shots=[S(None, f"v:{I}@84.8@0.50", top="¿UN DEDO?", z=(1.0, 1.25))], sfx=[("w:dedo", "impact", 0.5)])
beat("Así que das la vuelta a su casa. Ácido. Sierras. Y algo que parece una tumba recién cavada.", id="s4",
     shots=[S(None, f"v:{I}@96.0@0.45"), S("Ácido", f"v:{I}@100.2@0.50", top="ÁCIDO"), S("Sierras", f"v:{I}@103.6@0.55", top="SIERRAS"),
            S("Y algo", f"v:{I}@107.6@0.50", top="¿UNA TUMBA?")],
     sfx=[("w:tumba", "impact", 0.4)])
beat("Días después, te escribe: «Si no fueras tan guapo, te cortaría todos los dedos».", id="s5", tono="intriga",
     shots=[S(None, f"v:{I}@153.0@0.50", top="SU MENSAJE"), S("«Si no fueras", f"v:{I}@160.6@0.50", z=(1.15, 1.35))],
     sfx=[("w:dedos", "stamp", 0.45)])
beat("Los dedos. Otra vez.", id="s6", pre=0.4, tono="sorpresa", hold=0.5,
     shots=[S(None, f"v:{I}@88.4@0.50", z=(1.05, 1.2)), S("Otra vez", f"v:{I}@164.8@0.50", z=(1.35, 1.5), fy=0.72)], sfx=[])
beat("¿Mandy es inocente o culpable? El caso completo, en el canal. Suscríbete para más secretos de GTA 6.", id="s7", hold=1.6, tono="animada",
     shots=[S(None, f"v:{P}@300.0@0.55", top="¿INOCENTE O CULPABLE?", **LOW), S("Suscríbete", "g:sub", lines=["El caso Mandy", "completo en el canal"])],
     sfx=[(0.0, "pop", 0.45)])

def music_fn(total, beats_tl):
    y = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (beats_tl[2]["start"], 2), (beats_tl[3]["start"], 3), (beats_tl[6]["start"], 1)], seed=9190)
    n = int(total * audio.SR); y = y[:n]; fo = int(1.0 * audio.SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "sm", "SHORT_19_GTA6_LA_VECINA_DEL_FREGADERO", "mystery", "terror", "GTA 6 · EL CASO MANDY"
TITLE = "Le arreglas el fregadero a tu vecina en GTA 6… y sale esto"

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={P: -3.0}, game_duck_db=-17.0, src_names={P: "GTA Series · «Pipework»", I: "IGN · pistas de Mandy"},
             retencion={"Primeros 3 s": "Bajo el fregadero, algo sale del desagüe.", "Mitad": "El zoom al «dedo» y el patio con ácido, sierras y la tumba.",
                        "Final": "El mensaje de los dedos cierra el círculo y lleva al caso completo.", "Experiencia": "Una mini historia vivida por el espectador."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None
