"""SHORT_15 — «GTA 6 se burla de Hideo Kojima… y del meme “antes que GTA 6”» (9:16). Solo GTA 6.

Partidas reales (créditos en la descripción, no en pantalla):
- IGN, «GTA 6: Playing Every Arcade and Console Game» (21/11/2026, 4K, Xbox Series X): los créditos de Tenebrae Lux,
  en los que el nombre de Johannes Zuch aparece en casi todos los cargos.
- IGN, «GTA 6: 99 Incredible Little Details» (21/11/2026, 4K): la publicación «Barnyard Blue video game before Race and
  Chase 7 is crazy» y la camiseta «I got this t-shirt before we got the latest Righteous Slaughter».
Lo de Kojima es una lectura (la de IGN y la nuestra), no algo que Rockstar haya dicho: se cuenta como guiño, no como dato.
Datos reales: en Metal Gear Solid V cada episodio empieza y termina con créditos; GTA (1997) se llamó al principio
Race'n'Chase (documento de diseño publicado por Mike Dailly en 2011).
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
T, Q = "P-BbiYUPD-o", "QV9A1GYQ4Sc"     # Tenebrae Lux (IGN, todos los juegos) · 99 detalles (IGN)

beat("En GTA 6 hay un videojuego que no para de repetir el nombre de su creador.", id="s1", pre=0.1,
     shots=[S(None, f"c:{T}@1897.3", top="TENEBRAE LUX")], sfx=[(0.0, "riser", 0.35)])
beat("Se llama Tenebrae Lux. Y mira los créditos: «Una producción de Johannes Zuch».", id="s2",
     shots=[S(None, f"c:{T}@1903.5", top="UN JUEGO DENTRO DE GTA 6"),
            S("«Una producción", f"c:{T}@1914.8", top="«A JOHANNES ZUCH PRODUCTION»")],
     sfx=[("w:Johannes", "stamp", 0.45)])
beat("«Basada en una idea original de Johannes Zuch». «Protagonizada por Johannes Zuch… como el Hombre».", id="s3",
     shots=[S(None, f"c:{T}@1925.4", top="IDEA ORIGINAL: JOHANNES ZUCH"),
            S("«Protagonizada", f"c:{T}@1930.0", top="PROTAGONISTA: JOHANNES ZUCH")],
     sfx=[("w:«Protagonizada", "ding", 0.4)])
beat("«Escrita por Johannes Zuch». Y la música… también es suya.", id="s4",
     shots=[S(None, f"c:{T}@1942.0", top="GUION: JOHANNES ZUCH"), S("Y la música", f"c:{T}@1946.6", top="MÚSICA: JOHANNES ZUCH")],
     sfx=[("w:también", "ding", 0.4)])
beat("¿Te suena? Es la broma de siempre con Hideo Kojima, el creador de Metal Gear: su nombre, por todas partes.", id="s5",
     shots=[S(None, "g:sq", lines=["HIDEO KOJIMA", "SU NOMBRE, POR TODAS PARTES"], hl=[0], y=760)],
     sfx=[("w:Kojima", "impact", 0.45)])
beat("En Metal Gear Solid 5, cada episodio empezaba y terminaba con créditos.", id="s6",
     shots=[S(None, "g:sq", lines=["METAL GEAR SOLID V", "CRÉDITOS EN CADA EPISODIO"], hl=[1], y=760)],
     sfx=[])
beat("Y GTA 6 también se ríe de sí mismo. En una red social del juego, alguien se queja: «¿Barnyard Blue antes que Race and Chase 7? Es una locura».", id="s7",
     shots=[S(None, "g:sq", lines=["GTA 6 SE RÍE", "DE SÍ MISMO"], hl=[0], y=760), S("En una red social", f"v:{Q}@955.9@0.58", top="EN LA RED SOCIAL DEL JUEGO")],
     sfx=[("w:locura", "pop", 0.4)])
beat("Race and Chase era el nombre de GTA antes de salir, en 1997. Es el famoso «antes que GTA 6»… dentro de GTA 6.", id="s8",
     shots=[S(None, "g:sq", lines=["RACE'N'CHASE", "EL NOMBRE ORIGINAL DE GTA"], hl=[0], y=760),
            S("Es el famoso", "g:sq", lines=["«ANTES QUE GTA 6»", "LA BROMA, DENTRO DEL JUEGO"], hl=[0], y=760)],
     sfx=[("w:1997", "stamp", 0.45)])
beat("Y hasta hay una camiseta: «Me la compré antes del último Righteous Slaughter», su Call of Duty.", id="s9",
     shots=[S(None, f"v:{Q}@965.8@0.62", top="LA CAMISETA"), S("su Call of Duty", "g:sq", lines=["RIGHTEOUS SLAUGHTER", "EL «CALL OF DUTY» DE GTA"], hl=[0], y=760)],
     sfx=[("w:Righteous", "ding", 0.4)])
beat("¿Cuál te ha hecho más gracia? Suscríbete para más secretos de GTA 6.", id="s10", hold=1.6,
     shots=[S(None, f"c:{T}@1949.5", top="¿CUÁL TE HA HECHO MÁS GRACIA?"), S("Suscríbete", "g:sub", lines=["Más secretos de GTA 6", "con partidas reales"])],
     sfx=[(0.0, "pop", 0.45)])

def music_fn(total, beats_tl):
    y = audio.compose("synthwave", total + 1.0, energy=[(0.0, 1), (beats_tl[4]["start"], 2), (beats_tl[6]["start"], 3), (beats_tl[-1]["start"], 1)], seed=9150)
    n = int(total * audio.SR); y = y[:n]; fo = int(1.0 * audio.SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "kj", "SHORT_15_GTA6_KOJIMA_Y_EL_MEME", "synthwave", "arcade", "GTA 6 · VIDEOJUEGOS"
TITLE = "GTA 6 se burla de Hideo Kojima… y del meme «antes que GTA 6»"

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.34, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)]),   # 4 tomas por frase: se elige la más animada (voice_expr.py)
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None
