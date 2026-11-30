"""SHORT_17 — «La misión secreta de GTA 6 que empieza en un váter (#NoFlushers)» (9:16). Solo GTA 6. Con el final.

Partida real: IGN, «7 Optional Missions in GTA 6 You Won't Want to Miss» (19/11/2026, 4K). Lo que se ve: el aviso que hay que
escanear en un tablón de anuncios (al autor de IGN le costó llegar hasta la hora 80), el mensaje que cita en Frank's Waffles
(en pantalla: «I'll be at the Frank's Waffles in Vice City»), el doctor Merle, lo que pide para comer, el rastreador que tira
por el váter y el van que sigue la pista de noche. Se evitan los rótulos de capítulo de IGN.
El final (la partida de IGN no lo enseña y no hay grabación archivada; va en tarjetas): la misión se llama The Final Flush; el
rastreador lleva a una depuradora de aguas residuales cerca de Hamlet; una escalera secreta lleva a una cámara; Merle se mete y te
pide que lo «tires por el váter»; luego entras tú, te despiertas en casa y ganas resistencia máxima para siempre (GamesRadar,
Windows Central, Game8, Hold To Reset). En un búnker de las islas Frampton (código 3612) hay tres cuerpos: Merle, el
protagonista con el que jugaste y un hombre calvo (Hold To Reset, GTA Scoop). Lo de los clones es una teoría de los jugadores.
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
beat("El mensaje te cita en Frank's Waffles, en Vice City, con el doctor Merle.", id="s4",
     shots=[S(None, f"v:{M}@219.0@0.42", top="EL MENSAJE"), S("Frank's Waffles", f"v:{M}@225.7@0.44", top="FRANK'S WAFFLES", dt=0.25),
            S("con el doctor Merle", f"v:{M}@233.8@0.55", top="EL DOCTOR MERLE")],
     sfx=[("w:Merle", "ding", 0.4)])
beat("Pide lo más asqueroso de la carta…", id="s6",
     shots=[S(None, f"v:{M}@239.7@0.45", top="EL PEDIDO")],
     sfx=[])
beat("…y, por una vez, tira de la cadena. Con un rastreador dentro.", id="s7", pause_mul=0.4,
     shots=[S(None, f"v:{M}@242.1@0.50", top="AL BAÑO", dt=-0.12), S("tira de la cadena", f"v:{M}@245.1@0.50", top="TIRA DE LA CADENA"),
            S("Con un rastreador", "g:sq", lines=["UN RASTREADOR", "POR EL VÁTER"], hl=[0], y=760)],
     sfx=[("w:cadena", "whoosh", 0.45)])
beat("Tu misión: seguir la pista de ese rastreador… de noche.", id="s8",
     shots=[S(None, f"v:{M}@248.0@0.50", top="LA PERSECUCIÓN")],
     sfx=[])
beat("¿Adónde lleva? A una depuradora de aguas residuales, cerca de Hamlet.", id="s9",
     shots=[S(None, "g:sq", lines=["¿ADÓNDE LLEVA?", "A UNA DEPURADORA"], sub="cerca de Hamlet", y=740)],
     sfx=[("w:depuradora", "impact", 0.4)])
beat("Dentro, tras una escalera secreta, hay una cámara enorme… y Merle se mete en ella.", id="s10",
     shots=[S(None, "g:sq", lines=["UNA ESCALERA", "SECRETA"], y=760), S("hay una cámara", "g:sq", lines=["UNA CÁMARA", "ENORME"], y=760),
            S("y Merle se mete", "g:sq", lines=["MERLE", "SE METE DENTRO"], y=760)],
     sfx=[("w:secreta", "ding", 0.4)])
beat("Y te pide que tires de la cadena… con él dentro.", id="s11",
     shots=[S(None, "g:sq", lines=["TIRA DE LA CADENA…", "CON ÉL DENTRO"], y=760)],
     sfx=[("w:cadena", "whoosh", 0.45)])
beat("Luego entras tú… y te despiertas en casa, con más resistencia para siempre.", id="s12",
     shots=[S(None, "g:sq", lines=["LUEGO", "ENTRAS TÚ"], y=760), S("y te despiertas", "g:sq", lines=["TE DESPIERTAS EN CASA", "+ RESISTENCIA"], sub="para siempre", y=740)],
     sfx=[("w:resistencia", "ding", 0.4)])
beat("Y lo más raro: en un búnker de las islas Frampton hay tres cuerpos. El de Merle… y el tuyo. ¿Clones?", id="s13",
     shots=[S(None, "g:sq", lines=["UN BÚNKER", "TRES CUERPOS"], sub="islas Frampton", y=740), S("El de Merle", "g:sq", lines=["EL DE MERLE…", "Y EL TUYO"], y=760),
            S("¿Clones?", "g:sq", lines=["¿CLONES?"], sub="la teoría de los jugadores", y=800)],
     sfx=[("w:cuerpos", "impact", 0.45), ("w:tuyo", "stamp", 0.45)])
beat("Suscríbete para más secretos de GTA 6.", id="s14", hold=1.6,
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
