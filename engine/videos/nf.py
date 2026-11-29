"""SHORT_17 — «La misión secreta de GTA 6 que empieza en un váter (#NoFlushers)» (9:16). Solo GTA 6. Sin destripar el final.

Partida real: IGN, «7 Optional Missions in GTA 6 You Won't Want to Miss» (19/11/2026, 4K). Lo que se cuenta es lo que
explica IGN y lo que se ve: el movimiento No Flushers (una conspiración sobre las aguas residuales de Leonida), el aviso en
un tablón de anuncios que hay que escanear (al autor de IGN le costó llegar hasta la hora 80), la cita en Hank's Waffles con
el doctor Merle, lo que pide para comer y el rastreador que tira por el váter. Se evitan los rótulos de capítulo de IGN.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
M = "xnNu7YybiCM"

beat("Hay quien tardó ochenta horas en encontrar esta misión secreta de GTA 6.", id="s1", pre=0.1,
     shots=[S(None, f"v:{M}@193.0@0.55", top="UNA MISIÓN SECRETA")], sfx=[(0.0, "riser", 0.35)])
beat("Todo empieza con un rumor: un grupo, los No Flushers, cree que en Leonida pasa algo muy raro… con las cloacas.", id="s2",
     shots=[S(None, "g:sq", lines=["#NOFLUSHERS", "NO TIRES DE LA CADENA"], hl=[0], y=760),
            S("con las cloacas", f"v:{M}@199.2@0.50", top="LEONIDA")],
     sfx=[("w:No Flushers", "stamp", 0.45)])
beat("Para dar con ellos, hay que escanear un aviso en un tablón de anuncios.", id="s3",
     shots=[S(None, f"v:{M}@214.5@0.42", top="EL TABLÓN DE ANUNCIOS")],
     sfx=[("w:escanear", "ding", 0.4)])
beat("El mensaje te manda a un restaurante de gofres de Vice City: Hank's Waffles.", id="s4",
     shots=[S(None, f"v:{M}@219.0@0.42", top="EL MENSAJE"), S("Hank's Waffles", f"c:{M}@223.9", top="LA CITA")],
     sfx=[])
beat("Allí te espera el doctor Merle, con un plan.", id="s5",
     shots=[S(None, f"v:{M}@227.7@0.45", top="HANK'S WAFFLES"), S("el doctor Merle", f"v:{M}@233.8@0.55", top="EL DOCTOR MERLE")],
     sfx=[("w:plan", "ding", 0.4)])
beat("Pide lo más asqueroso de la carta…", id="s6",
     shots=[S(None, f"v:{M}@239.7@0.45", top="EL PEDIDO")],
     sfx=[])
beat("…y, por una vez, tira de la cadena. Con un rastreador dentro.", id="s7", pause_mul=0.4,
     shots=[S(None, f"v:{M}@242.1@0.50", top="AL BAÑO"), S("tira de la cadena", f"v:{M}@245.1@0.50", top="TIRA DE LA CADENA"),
            S("Con un rastreador", "g:sq", lines=["UN RASTREADOR", "POR EL VÁTER"], hl=[0], y=760)],
     sfx=[("w:cadena", "whoosh", 0.45)])
beat("Tu misión: seguir la pista de ese rastreador… de noche.", id="s8",
     shots=[S(None, f"v:{M}@248.0@0.50", top="LA PERSECUCIÓN")],
     sfx=[])
beat("¿Adónde lleva? Eso no te lo voy a destripar. Solo te digo que la cosa se vuelve una auténtica locura.", id="s9",
     shots=[S(None, f"v:{M}@205.4@0.55", top="¿ADÓNDE LLEVA?")],
     sfx=[("w:locura", "impact", 0.4)])
beat("Suscríbete para más secretos de GTA 6.", id="s10", hold=1.6,
     shots=[S(None, "g:sub", lines=["Más secretos de GTA 6", "con partidas reales"])],
     sfx=[(0.0, "pop", 0.45)])

def music_fn(total, beats_tl):
    y = audio.compose("mystery", total + 1.0, energy=[(0.0, 1), (beats_tl[2]["start"], 2), (beats_tl[7]["start"], 3), (beats_tl[-1]["start"], 1)], seed=9170)
    n = int(total * audio.SR); y = y[:n]; fo = int(1.0 * audio.SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "nf", "SHORT_17_GTA6_NO_FLUSHERS", "mystery", "terror", "GTA 6 · MISIÓN SECRETA"
TITLE = "La misión secreta de GTA 6 que empieza en un váter"

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.34, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)]),
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None
