"""SHORT_21 — «Esto se sube a tu cofre en GTA 6… y es lo que menos miedo da» (9:16). Promocional del vídeo especial
«GTA 6 esconde a La Llorona… y algo mucho peor» (VIDEO_LARGO_10).

Idea: la misma escalera del vídeo largo, en 40 segundos. Se abre con lo más visual (el fantasma gateando sobre el cofre) y se
dice enseguida que es lo que MENOS miedo da; cada escalón sube: un fantasma que solo asusta → un juego con reglas y una bomba
en el cuello → un señor muy amable que atiende la línea de personas desaparecidas. El Short no cuenta el final: deja una
pregunta abierta y verdadera (se le escapa una palabra que no debería saber) que solo se contesta en el vídeo completo.

Experiencia: susto → risa nerviosa («es la que menos miedo da»… y el susto dentro del auto) → tensión (la cuenta atrás, que
suena sola) → inquietud (un saludo amable) → curiosidad (¿cuál es la palabra?).

Partidas (créditos en la descripción y en el comentario fijado, nunca en pantalla): IGN, La Llorona (x2jygdevpBQ) y la trampa
de Saw (nVkw6F1jPeg): llevan locutor; bajo la narración suena la pista del juego sin voces (Demucs) y el original solo en los
tramos sin locutor ya comprobados en el vídeo largo (el cofre, el susto en el auto y la cuenta atrás). IGN, los turistas
desaparecidos (9ghxq2sC1f0): sonido del juego limpio; el recorte vertical deja fuera la franja inferior de subtítulos de IGN.
Datos: los del vídeo largo (ver VIDEO_LARGO_10…/trabajo/IDEA_Y_STORYBOARD.md, sección 8): la carretera del norte, sin compañía,
entre la una y las cuatro; el apodo lo pusieron los jugadores; dardo → contenedor → collar con bomba; «Live or die, make your
choice»; Alvan atiende la línea («La manejo desde hace años»); dice «encadenada así» aunque Lucía nunca dijo esa palabra.
"""
import os
import numpy as np
import audio
from videos import ds_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
LL, SW, AK = "x2jygdevpBQ", "nVkw6F1jPeg", "9ghxq2sC1f0"
_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
CAP = dict(z=(1.18, 1.21), fy=0.0)      # turistas (IGN): el recorte deja fuera la franja inferior de subtítulos

beat("Esto se sube a tu cofre en GTA 6… si manejas sin compañía, de madrugada, por una carretera del norte.", id="s1", pre=0.1,
     tono="intriga", hold=0.4,
     # 66.2 → 72.4 con el sonido original (sin locutor); desde 72.4 la pista sin voces. Termina en el destello en el que se esfuma.
     shots=[S(None, f"v:{LL}@66.55@0.5", ga="orig", z=(1.0, 1.045)), S(None, f"v:{LL}@72.4@0.5", dt=5.85, z=(1.045, 1.06))],
     sb=dict(accion="Subjetiva desde el asiento: algo gatea sobre el cofre hasta el parabrisas", plano="Subjetivo", camara="Acercamiento lento",
             sonido="El juego tal cual (sin locutor): niebla, motor y la criatura", transicion="El destello blanco del juego cuando se esfuma",
             objetivo="Gancho: se ve antes de explicarse"))
beat("Los jugadores la llaman La Llorona. Y es la que menos miedo da.", id="s2", tono="calma", hold=0.1,
     shots=[S(None, f"v:{LL}@91.75@0.45", step="1 · LA LLORONA"), S("Y es la que", f"v:{LL}@94.15@0.47")],
     sb=dict(accion="Lucía sola en la carretera, llamándola; después, el auto quieto en la niebla verde", sonido="Viento; la música casi desaparece", objetivo="Promesa: esto es lo más suave"))
beat("", id="s2b", dur=2.35 + 1.55,
     shots=[S(None, f"v:{LL}@98.25@0.64", ga="orig"), S(None, f"v:{LL}@102.55@0.64", ga="orig", dt=2.35)],
     sb=dict(accion="Dentro del auto: la mujer aparece en el asiento de al lado y se lanza", plano="Interior", sonido="Solo el juego: llanto y alarido",
             transicion="Corte en el salto", objetivo="Risa nerviosa: «la que menos miedo da»"))
beat("Más miedo da esto: un dardo en el cuello… y Jason despierta encerrado, con un collar bomba.", id="s3", tono="intriga",
     shots=[S(None, f"v:{SW}@41.6@0.55", step="2 · EL JUEGO"), S("y Jason despierta", f"v:{SW}@56.95@0.5"),
            S("con un collar", f"v:{SW}@65.9@0.4", z=(1.15, 1.4), fy=0.4)],
     sfx=[("w:dardo", "whoosh", 0.3), ("w:collar bomba", "impact", 0.4)],
     sb=dict(accion="Jason se toca el cuello; la cámara de vigilancia del contenedor; primer plano bajo la luz roja", camara="Acercamiento al collar",
             objetivo="Segundo escalón: el miedo tiene reglas"))
beat("", id="s4", dur=1.4 + 2.35,
     shots=[S(None, f"v:{SW}@72.1@0.45", ga="orig", z=(1.1, 1.12), fy=0.0, say="Diez… nueve…"),
            S(None, f"v:{SW}@73.5@0.45", ga="orig", dt=1.4, z=(1.12, 1.15), fy=0.0, say="Vive o muere. Tú eliges.")],
     sb=dict(accion="Cuenta atrás; Jason sale del contenedor al campo", sonido="Solo el juego: la voz del contenedor (traducida en pantalla)",
             objetivo="Reconocimiento: la frase de «Saw»"))
beat("Pero lo que más miedo da es este señor. Atiende la línea de personas desaparecidas.", id="s5", tono="intriga",
     shots=[S(None, f"v:{AK}@541.6@0.28", step="3 · LOS DESAPARECIDOS", **CAP), S("Atiende la línea", f"v:{AK}@361.2@0.36", **CAP)],
     sfx=[("w:este señor", "impact", 0.3)],
     sb=dict(accion="Alvan, con un farol, en su escondite; Lucía llama a la línea", objetivo="Tercer escalón: el miedo es una persona normal"))
beat("", id="s5b", dur=2.6,
     shots=[S(None, f"v:{AK}@546.85@0.3", say="Qué gusto conocerte por fin.", say_out=False, **CAP),
            S(None, f"v:{AK}@547.7@0.7", say="Qué gusto conocerte por fin.", say_in=False, dt=0.85, z=(1.21, 1.23), fy=0.0)],
     sb=dict(accion="Lucía lo escucha; Alvan le tiende la mano", sonido="Solo el juego (traducido en pantalla)", objetivo="Inquietud: demasiado amable"))
beat("Muy amable… hasta que se le escapa una palabra que no debería saber.", id="s6", tono="intriga", hold=0.5,
     shots=[S(None, f"v:{AK}@584.25@0.46", ga_db=-10.0, z=(1.18, 1.26), fy=0.0)],
     sfx=[("w:no debería", "heartbeat", 0.45)],
     sb=dict(accion="Primer plano de Alvan hablando", camara="Acercamiento lento a su cara", sonido="Su voz, muy por debajo (no se entiende la palabra)",
             objetivo="La pregunta abierta, sin contar el final"))
beat("¿Te darías cuenta? Las tres historias completas, en el canal.", id="s7", tono="intriga", hold=1.6,
     shots=[S(None, "g:scta", thumb=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "VIDEO_LARGO_10_GTA6_LA_LLORONA_Y_ALGO_PEOR", "MINIATURA.png"),
              sub="La Llorona… y algo mucho peor", cues=["en el canal"])],
     sfx=[(0.0, "pop", 0.45), ("w:en el canal", "ding", 0.45)],
     sb=dict(accion="Miniatura del vídeo completo", objetivo="Llamada al vídeo largo"))

def music_fn(total, beats_tl):
    """Dron oscuro en La Llorona; pulso de tensión desde «Más miedo da esto»; casi silencio cuando el juego suena solo."""
    SR = audio.SR; n = int(total * SR); st = {b["id"]: (b["start"], b["end"]) for b in beats_tl}
    a = audio.compose("storm", total + 1.0, energy=[(0.0, 1)], seed=4101)[:n]
    b = audio.compose("tension", total + 1.0, energy=[(0.0, 1), (st["s5"][0], 2), (st["s7"][0], 1)], seed=4102)[:n]
    t = np.arange(n) / SR
    wa = np.clip((st["s3"][0] + 0.3 - t) / 0.6, 0.0, 1.0)
    y = a * wa[:, None] + b * (1.0 - wa)[:, None]
    env = np.ones(n)
    for k in ("s2b", "s4", "s5b"):
        s0, s1 = st[k]; env[(t >= s0) & (t < s1)] = 0.1
    k_ = int(0.25 * SR); env = np.convolve(env, np.ones(k_) / k_, mode="same")
    y = y * env[:, None]
    fo = int(1.2 * SR); y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 0.8

VID, FOLDER, MOOD, THEME, HEADER = "lp", "SHORT_21_GTA6_LO_QUE_SE_SUBE_A_TU_COFRE", "storm", "terror", "GTA 6 · TERROR"
TITLE = "Esto se sube a tu cofre en GTA 6… y es lo que menos miedo da"

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.makedirs(os.path.join(_ROOT, FOLDER, "trabajo"), exist_ok=True)
VIDEO = dict(id=VID, folder=FOLDER, file="SHORT_FINAL", res_dir="trabajo", theme=THEME, header=HEADER, credit=False,
             title=TITLE, format="Short (9:16, 1080×1920, 30 fps)", music=MOOD, music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.24, duck_release=0.9, sfx_gain=0.6, size=(1080, 1920),
             pause_mul=0.9,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={LL: 0.0, SW: 0.0, AK: 0.0}, game_duck_db=-17.0, game_level=-16.0,
             game_audio_stems={LL: (f"{_SCR}/sep/out/htdemucs/llo/no_vocals.wav", 16.0), SW: (f"{_SCR}/sep/out/htdemucs/saw/no_vocals.wav", 14.0)},
             src_names={LL: "IGN · La Llorona", SW: "IGN · la trampa de Saw", AK: "IGN · los turistas desaparecidos"},
             retencion={"Primeros 3 s": "La criatura ya está sobre el cofre en el primer fotograma, y la voz dice «Esto…» señalándola.",
                        "Mitad": "La cuenta atrás del contenedor suena sola («Vive o muere») y el Short sube un escalón.",
                        "Final": "Una pregunta verdadera y sin contestar (la palabra que no debería saber) que solo resuelve el vídeo completo.",
                        "Experiencia": "Una escalera de miedo en tres escalones; cada uno peor que el anterior, sin contar el final."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", thumb_size=(1080, 1920),
             names=dict(narr_wav="trabajo/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="trabajo/PORTADA.png"))
THUMB_MARK = None
