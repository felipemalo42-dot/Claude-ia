"""SHORT_05 — «El puente de GTA 6 que se parte en dos… y lo controlas tú» (9:16). Función: sorpresa visual inmediata.

Concepto: el puente levadizo abierto en el primer fotograma (Lucía en el borde, el agua debajo) → cómo se hace (la caseta y
el panel: subir, bajar o partir en dos) → para qué sirve (quitarte de encima a la policía) → para qué lo usan otros (una
rampa: un superdeportivo lo salta… y acaba en el fondo del canal). Cierre-puente: «es la curiosidad 12 de 50» y un avance de
la nº 32 del vídeo largo (dejamos a Lucía una hora en medio de un tiroteo con la policía) que se congela antes del desenlace:
«¿cuánto crees que aguantó?» (IGN, I7mNZv36mrQ, 438–452 s).

Partidas: IGN, «11 Things You Didn't Know You Could Do» (I7mNZv36mrQ, 4K; transcrito: «force your way inside the control
room… lift, drop, or completely split the drawbridge open… avoid a police shootout during a multi-starred wanted level»),
en recortes verticales; Tomo (Vice City Clips), «Tomo jumps a drawbridge in GTA 6» (Internet Archive), en franja 16:9
limpia (sin su cámara, el título ni los subtítulos) sobre su fondo. Créditos en la descripción.
"""
from videos import ds_render as R
from videos.s50 import S, EX, I, CTA, CIERRE, music, video, portada, frame_png, ROOT, BASE
import os

T = "vcTomoDb"
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("Este puente de GTA 6 se parte en dos… y lo controlas tú.", id="e1", pre=0.05, tono="sorpresa", hold=0.2,
     shots=[S(None, f"v:{I}@101.5@0.45", z=(1.0, 1.08), step="SE PARTE EN DOS", w=5.08)], sfx=[(0.0, "impact", 0.35)],
     sb=dict(accion="Lucía sube corriendo por el tablero inclinado, salta al borde y cruza el hueco sobre el agua hasta la otra mitad", plano="Recorte vertical 4K, una sola toma", camara="Acercamiento lento",
             sonido="Golpe + voz + juego", objetivo="Gancho: el puente partido en el primer fotograma"))
beat("Llegas a la caseta de control…", id="e2", tono="animada", hold=0.0,
     shots=[S(None, f"v:{I}@78.55@0.47", w=1.86)],
     sb=dict(accion="Lucía llega en moto por el puente hasta la caseta de control", objetivo="Cómo se hace"))
beat("y desde este panel decides: subirlo, bajarlo o partirlo en dos.", id="e3", tono="animada", hold=0.15,
     shots=[S(None, f"v:{I}@83.95@0.4", z=(1.0, 1.06), w=5.65)], sfx=[("w:partirlo en dos", "pop", 0.3)],
     sb=dict(accion="Lucía ante el panel de control del puente", objetivo="Las tres opciones"))
beat("Sirve, por ejemplo, para quitarte de encima a la policía: abres el puente… y que te sigan si pueden.", id="e4", tono="animada", hold=0.15,
     shots=[S(None, f"v:{I}@75.2@0.5", w=1.6), S("quitarte", f"v:{I}@95.55@0.5", w=5.4)],
     sb=dict(accion="Lucía cruza el puente en moto; las patrullas llegan a la barrera y el tablero se levanta con una de ellas encima", objetivo="Para qué sirve"))
beat("Otros lo usan de rampa.", id="e5", tono="intriga", hold=0.05,
     shots=[S(None, f"c:{T}@4.0")], sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="Un superdeportivo verde acelera hacia el puente", plano="Clip de Tomo (franja 16:9)", objetivo="Giro: otro uso"))
beat("Lo probamos con un superdeportivo: despegó, voló entre los edificios…", id="e6", tono="sorpresa", hold=0.0,
     shots=[S("voló", f"c:{T}@10.05", dt=-0.45)],
     sb=dict(accion="Sigue la misma toma: el auto sube por la mitad levantada del puente (despega con «despegó») y vuela entre las torres", objetivo="El salto"))
beat("y terminó en el fondo del canal.", id="e7", tono="sorpresa", hold=0.5,
     shots=[S(None, f"c:{T}@14.52"), S("fondo del canal", f"c:{T}@15.95")], sfx=[("w:fondo del canal", "impact", 0.3)],
     sb=dict(accion="El auto cae al agua y se hunde", objetivo="Remate"))
beat("Y esta es la curiosidad doce de cincuenta. Si te gusta provocar a la policía: en la número treinta y dos, dejamos a Lucía una hora "
     "entera en medio de un tiroteo.", id="e8", tono="intriga", hold=0.15,
     shots=[S(None, f"c:{I}@438.45", step="Nº 32 DE 50", step_cue=True, cues=["en la número"]),
            # fuera de la tienda desde «…entera» (el plano de dentro acaba en el corte del original, 446,1); se congela al decir
            # «tiroteo», justo en el destello rojo del impacto (447,7), y la pregunta sale al decir «¿Cuánto?»
            S("entera", f"c:{I}@446.25", dt=-0.16, step="Nº 32 DE 50", step_in=False, freeze_on="tiroteo", freeze_dt=0.25, fz_sat=1.0,
              q="¿CUÁNTO AGUANTÓ?", q_on="¿Cuánto", **CTA)],
     sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="Tarjeta con el nº 32 del vídeo largo: dentro de la tienda, la pelea; fuera, Lucía camina entre disparos (la pantalla "
                    "se tiñe de rojo) y la imagen se congela",
             plano="Avance 16:9 en tarjeta", objetivo="Puente: es una de 50 y la nº 32 sigue con la policía"))
beat("¿Cuánto crees que aguantó? " + CIERRE, id="e9", tono="intriga", hold=1.2,
     sfx=[("w:¿Cuánto", "impact", 0.3), ("w:video completo", "ding", 0.3)],
     sb=dict(accion="Sobre la imagen congelada, «¿CUÁNTO AGUANTÓ?» y «MÍRALO EN EL VÍDEO COMPLETO» con una flecha hacia el vídeo relacionado",
             plano="Avance congelado + rótulos propios", objetivo="Bucle abierto que solo cierra el vídeo largo"))

FOLDER = f"{BASE}/SHORT_05"
VIDEO = video("s50e", FOLDER, "El puente de GTA 6 que se parte en dos… y lo controlas tú", "GTA 6 · Nº 12 DE 50", B,
              music("synthpop", 5051, marks=[(None, 2), ("e5", 1), ("e6", 3), ("e8", 2), ("e9", 1)]),
              [I, T], 1,
              {"Primeros 3 s": "El puente levadizo partido en dos, con Lucía en el borde, y la frase: lo controlas tú.",
               "Mitad": "La caseta y el panel; la huida de la policía por el tablero inclinado.",
               "Final": "De rampa… y al fondo del canal; «es la 12 de 50» y el avance de la 32 (Lucía, una hora en un tiroteo con la policía) se congela: «¿cuánto aguantó?», solo en el vídeo completo.",
               "Experiencia": "Sorpresa visual, truco útil y un salto absurdo."})

def thumbnail(c):
    bg = frame_png(f"v:{I}@102.75@0.45", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=0.1)
    portada(c, bg, ["EL PUENTE", "LO ABRES", "TÚ"], 1, sizes=[150, 150, 210], hl=(2,))
