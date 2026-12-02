"""SHORT_20 — «¿Y si huyes en moto de agua en el prólogo de GTA 6?» (9:16). Solo GTA 6. Experimento: pregunta y resultado.

Partidas reales: Testing Games («First 40 Minutes», atrapada; sonido del juego), GTA Series (prólogo, escapa: «So you're saying you ran?»;
sonido del juego) e IGN (franja de partida limpia de sus vídeos verticales: moto de agua, coche y la escena alternativa).
Datos: IGN (si escapas en moto de agua hay diálogo alternativo; en coche sigues al volante hasta que explota la tinta).
Sin spoilers del final del prólogo.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
Z, N, G, J = "Zh6VrJuW_i8", "Noj01-ScLv8", "OgHePn5Kfls", "Iy1N9vfQlOM"
LOW = dict(z=(1.22, 1.26), fy=0.0)      # recorte vertical que deja fuera los subtítulos quemados del original

beat("¿Qué pasa si en el prólogo de GTA 6 escapas de la policía… en moto de agua?", id="s1", pre=0.1, tono="sorpresa",
     shots=[S(None, f"c:{J}@5.6", top="EL PRÓLOGO DE GTA 6"), S("en moto de agua", f"c:{J}@10.2", top="EN MOTO DE AGUA")],
     sfx=[(0.0, "riser", 0.35), ("w:moto de agua", "whoosh", 0.4)])
beat("Normalmente, ni lo intentas: el prólogo está hecho para que te atrapen.", id="s2",
     shots=[S(None, f"v:{N}@344.0@0.50", top="LO NORMAL", **LOW), S("para que te atrapen", f"v:{N}@361.0@0.50", **LOW)], sfx=[("w:atrapen", "stamp", 0.4)])
beat("Pero si consigues escapar, el juego vuelve a la entrevista de Lucía en la cárcel… y la consejera lo sabe.", id="s3", tono="intriga",
     shots=[S(None, f"v:{Z}@752.0@0.48", top="SI ESCAPAS", **LOW), S("y la consejera", f"v:{Z}@776.0@0.42", top="LA CONSEJERA", **LOW)], sfx=[])
beat("«¿Ibas en una qué?». «En una moto de agua». «Es Vice City: todo el mundo tiene una».", id="s4", tono="sorpresa",
     shots=[S(None, f"c:{J}@25.4", top="DIÁLOGO ESPECIAL"), S("«Es Vice City", f"c:{J}@30.2")], sfx=[("w:todo el mundo", "ding", 0.4)])
beat("Y si huyes en coche, al volver sigues al volante… hasta que explota la tinta del dinero.", id="s5",
     shots=[S(None, f"c:{G}@30.3", top="EN COCHE"), S("al volver", f"c:{G}@32.3"), S("hasta que explota", f"c:{G}@34.4", top="LA TINTA")], sfx=[("w:explota", "impact", 0.45)])
beat("Rockstar pensó en cada huida. Y tú, ¿escapaste? El experimento completo, en el canal. Suscríbete.", id="s6", hold=1.6, tono="animada",
     shots=[S(None, f"v:{Z}@758.0@0.50", **LOW), S("Suscríbete", "g:sub", lines=["El prólogo, a prueba", "completo en el canal"])], sfx=[(0.0, "pop", 0.45)])

def music_fn(total, beats_tl):
    y = audio.compose("electro", total + 1.0, energy=[(0.0, 2), (beats_tl[2]["start"], 2), (beats_tl[3]["start"], 3), (beats_tl[-1]["start"], 1)], seed=9200)
    n = int(total * audio.SR); y = y[:n]; fo = int(1.0 * audio.SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "sj", "SHORT_20_GTA6_HUIR_EN_MOTO_DE_AGUA", "electro", "arcade", "GTA 6 · EXPERIMENTO"
TITLE = "¿Y si huyes en moto de agua en el prólogo de GTA 6?"

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={Z: -3.0, N: -3.0}, game_duck_db=-17.0,
             src_names={Z: "GTA Series · prólogo", N: "Testing Games · primeros 40 minutos", G: "IGN · versiones del prólogo", J: "IGN · moto de agua"},
             retencion={"Primeros 3 s": "Pregunta directa con la moto de agua en pantalla.", "Mitad": "La escena que solo existe si escapas.",
                        "Final": "El diálogo de la moto de agua y la variante del coche; lleva al experimento completo.",
                        "Experiencia": "Un experimento con respuesta, no una explicación."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None
