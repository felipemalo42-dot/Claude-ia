"""SHORT_16 — «5 botones secretos de GTA 6 que el juego no te explica» (9:16). Solo GTA 6.

Partida real: IGN, «The Secret Controls GTA 6 Doesn't Tell You About» (24/11/2026, 4K). Recorte vertical centrado en la
acción: deja fuera los rótulos naranjas que IGN pone arriba a la izquierda. Cada control, tal como lo explica IGN:
- bajar del coche pulsando dos veces triángulo / Y → el motor se queda en marcha (para huir tras un atraco);
- lo mismo en un barco → sigue en línea recta mientras caminas por la cubierta;
- mantener círculo / B al volante → el personaje se agacha para que no lo vean (por ejemplo, la policía);
- cuadrado / X sentado en el coche → golpeas con la puerta a quien esté cerca;
- correr y pulsar cruz / A junto al capó → saltas deslizándote por encima.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
C = "BuoEBQYYVYI"

beat("GTA 6 tiene botones secretos que el juego nunca te explica. Aquí van cinco.", id="s1", pre=0.1,
     shots=[S(None, f"v:{C}@116.4@0.50", top="BOTONES SECRETOS")], sfx=[(0.0, "riser", 0.35)])
beat("Uno: al bajarte del coche, pulsa dos veces triángulo, y el motor se queda en marcha. Ideal para atracar una tienda… y salir corriendo.", id="s2",
     shots=[S(None, f"v:{C}@38.6@0.55", top="1 · MOTOR EN MARCHA", sub="2 × TRIÁNGULO / Y"),
            S("y el motor se queda", f"v:{C}@45.3@0.52", top="EL MOTOR, EN MARCHA"),
            S("Ideal para atracar", f"v:{C}@43.3@0.50", top="EL ATRACO"), S("y salir corriendo", f"v:{C}@47.6@0.52", top="LA HUIDA")],
     sfx=[("w:Uno", "ding", 0.45)])
beat("Dos: en un barco funciona igual. Sigue navegando en línea recta… mientras tú te paseas por la cubierta.", id="s3",
     shots=[S(None, f"v:{C}@51.0@0.45", top="2 · PILOTO AUTOMÁTICO", sub="2 × TRIÁNGULO / Y")],
     sfx=[("w:Dos", "ding", 0.45)])
beat("Tres: si te busca la policía, mantén círculo al volante, y te agachas para que no te vean.", id="s4",
     shots=[S(None, f"v:{C}@144.2@0.42", top="3 · ESCONDERTE", sub="MANTÉN CÍRCULO / B")],
     sfx=[("w:Tres", "ding", 0.45)])
beat("Cuatro: dentro del coche, pulsa cuadrado… y le das un portazo al que esté cerca.", id="s5",
     shots=[S(None, f"v:{C}@127.7@0.62", top="4 · EL PORTAZO", sub="CUADRADO / X")],
     sfx=[("w:Cuatro", "ding", 0.45), ("w:portazo", "hit", 0.4)])
beat("Y cinco: corre hacia un coche, pulsa la cruz… y saltas por encima del capó, como en las películas.", id="s6",
     shots=[S(None, f"v:{C}@222.9@0.47", top="5 · POR ENCIMA DEL CAPÓ", sub="CORRE + CRUZ / A")],
     sfx=[("w:cinco", "ding", 0.45), ("w:capó", "whoosh", 0.4)])
beat("¿Cuál no conocías? Suscríbete para más secretos de GTA 6.", id="s7", hold=1.6,
     shots=[S(None, "g:sub", lines=["Más secretos de GTA 6", "con partidas reales"])],
     sfx=[(0.0, "pop", 0.45)])

def music_fn(total, beats_tl):
    y = audio.compose("tension", total + 1.0, energy=[(0.0, 2), (beats_tl[1]["start"], 3), (beats_tl[-1]["start"], 1)], seed=9160)
    n = int(total * audio.SR); y = y[:n]; fo = int(1.0 * audio.SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "bs", "SHORT_16_GTA6_BOTONES_SECRETOS", "tension", "racing", "GTA 6 · TRUCOS"
TITLE = "5 botones secretos de GTA 6 que el juego no te explica"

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
