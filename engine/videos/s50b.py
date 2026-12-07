"""SHORT_02 — «¿Sobrevive un scooter a la montaña más alta de GTA 6?» (9:16). Función: mini experimento.

Concepto: un mito puesto a prueba, con hipótesis, preparación, cuenta atrás, caída en silencio (solo suena el juego) y
veredicto. Gancho: el scooter al borde de la cima, con el valle debajo, y la pregunta. Cierre: el veredicto de LazarBeam y su
nivel en el Obsesiómetro (nivel 1, la nº 4 de las 50): el vídeo relacionado sube hasta el 5.

Partida: LazarBeam, «Testing Everything In GTA 6» (NwQKirh2dxE, 1080p60 → 30 fps; transcrito): «GTA 6 myth. Can you jump
off the tallest mountain in the game in a mobility scooter and survive?», «Stupid realistic cloud systems!», «parachutes
are for cowards», «I'm alive», «mobility scooters are the best cars in the game», «I'm on Instagram… going down the
mountain». Recortes verticales centrados: su cámara (arriba a la izquierda) y el minimapa quedan fuera. Bajo la voz, el
juego sin su voz (Demucs); en la caída, solo el juego.
"""
from videos import ds_render as R
from videos.s50 import S, EX, L, music, video, portada, frame_png, ROOT, BASE
import os

B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("Mito de GTA 6: ¿puedes tirarte de la montaña más alta del mapa en un {scooter|escúter} de movilidad… y sobrevivir?", id="b1",
     pre=0.05, tono="intriga", hold=0.25, shots=[S(None, f"v:{L}@51.15@0.5", z=(1.0, 1.05), step="EL MITO", w=2.2), S("puedes", f"v:{L}@22.1@0.47", w=2.3),
            S("del", f"v:{L}@25.42@0.5", w=1.0), S("scooter", f"v:{L}@52.65@0.5", z=(1.0, 1.06), w=3.0)],
     sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="El scooter de movilidad en la cima, con el valle debajo; la camioneta rumbo a la montaña; la montaña de lejos; otra vez el scooter, ya cerca del borde", plano="Recorte vertical",
             camara="Acercamiento lento", sonido="Viento del juego + voz", objetivo="Gancho: la pregunta del experimento"))
beat("{LazarBeam|Lázar Bim} subió a comprobarlo. Arriba, nubes de verdad, que no dejan ver nada.", id="b2", tono="animada", hold=0.1,
     shots=[S(None, f"v:{L}@26.65@0.45", w=2.7), S("Arriba", f"v:{L}@29.6@0.42", z=(1.0, 1.04), w=2.9),
            S("ver nada", f"v:{L}@35.1@0.42", w=2.3)],
     sb=dict(accion="Llega a la cima en una cuatrimoto; de pie en la cumbre, las nubes tapan el valle", objetivo="Preparación del experimento"))
beat("Pero no venía por la vista. Venía por esto.", id="b3", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{L}@32.4@0.42", w=2.5), S("Venía", f"v:{L}@39.7@0.41", w=1.2), S("esto", f"v:{L}@41.3@0.47", w=3.0)],
     sb=dict(accion="Mira el valle entre las nubes; camina hacia el scooter aparcado en la roca; en «esto», ya va montado en él",
             objetivo="Mini suspense"))
beat("¿Y el paracaídas? Según él, los paracaídas son para cobardes.", id="b4", tono="animada", hold=0.15,
     shots=[S(None, f"v:{L}@49.7@0.5", w=0.9), S("Según", f"v:{L}@44.17@0.47", dt=-0.34, w=2.1),
            S("son", f"v:{L}@46.37@0.42", w=1.8)], sfx=[("w:cobardes", "pop", 0.3)],
     sb=dict(accion="Junto a los conos del borde, una mochila verde en el suelo; él sube en el scooter por la ladera de la cima", objetivo="Humor: la regla del experimento"))
beat("Al borde. Tres… dos… uno…", id="b5", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{L}@55.45@0.5", z=(1.0, 1.06), w=3.3)], sfx=[("w:Tres", "tick", 0.3), ("w:dos", "tick", 0.3), ("w:uno", "tick", 0.35)],
     sb=dict(accion="El scooter en el filo; abajo, el valle", objetivo="Cuenta atrás"))
beat("", id="b6", dur=7.4, shots=[S(None, f"v:{L}@58.6@0.5", w=7.6)],
     sb=dict(accion="Se lanza por el borde: el scooter cae por la ladera, rebota en las rocas y da vueltas", plano="Recorte vertical", sonido="Solo el juego",
             objetivo="El experimento, sin voz"))
beat("Aguantó. Y el {scooter|escúter} siguió rodando montaña abajo, como si nada.", id="b7", tono="sorpresa", hold=0.2,
     shots=[S(None, f"v:{L}@66.02@0.5", step="SOBREVIVIÓ", w=2.5), S("rodando", f"v:{L}@69.0@0.5", z=(1.0, 1.04), w=2.8),
            S("nada", f"v:{L}@82.3@0.5", dt=0.75, w=1.6)], sfx=[(0.0, "ding", 0.35)],
     sb=dict(accion="Tirado junto al scooter al pie de la ladera; vuelve a montarse y sigue por un camino de tierra y luego por la carretera", objetivo="Resultado"))
beat("Su veredicto: los {scooters|escúters} de movilidad son los mejores vehículos del juego. Y bajó… mirando el celular.", id="b8",
     tono="animada", hold=0.3, shots=[S(None, f"v:{L}@84.15@0.62", w=3.6), S("vehículos", f"v:{L}@87.95@0.5", w=1.4),
            S("Y bajó", f"v:{L}@72.2@0.41", w=2.6)],
     sb=dict(accion="En primera persona por la carretera, con el velocímetro casi a cero; de espaldas en el scooter; baja por el camino con el móvil en la mano", objetivo="Remate cómico"))
beat("Esto es el nivel uno. En el video relacionado hay cincuenta cosas de GTA 6… y llegan hasta lo que solo ve un obsesivo.", id="b9",
     tono="intriga", hold=1.6,
     shots=[S(None, "g:rel", num=4, nivel=1, lines=["Del más obvio al más obsesivo"], cues=["video relacionado"])],
     sfx=[(0.0, "pop", 0.45), ("w:video relacionado", "ding", 0.4)],
     sb=dict(accion="Miniatura del vídeo largo, «Nº 4 de 50», Obsesiómetro en el nivel 1, flecha al vídeo relacionado",
             plano="Gráfico propio", objetivo="Expectativa: la escalera de 50 que promete el vídeo largo en sus primeros segundos"))

FOLDER = f"{BASE}/SHORT_02"
VIDEO = video("s50b", FOLDER, "¿Sobrevive un scooter a la montaña más alta de GTA 6?", "GTA 6 · MITO", B,
              music("tension", 5021, marks=[(None, 1), ("b4", 2), ("b5", 3), ("b7", 1), ("b8", 2), ("b9", 1)], quiet=("b6",)),
              [L], 1,
              {"Primeros 3 s": "Un scooter de movilidad al borde de la montaña más alta y la pregunta: ¿sobrevive?",
               "Mitad": "Cuenta atrás y la caída en silencio, solo con el sonido del juego.",
               "Final": "Sobrevive, y el veredicto: «los mejores vehículos del juego»; el vídeo relacionado sube del nivel 1 al 5.",
               "Experiencia": "Un mini experimento real con hipótesis, prueba y veredicto."})

def thumbnail(c):
    bg = frame_png(f"v:{L}@55.4@0.5", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=1.0)
    portada(c, bg, ["¿SOBREVIVE", "A LA", "MONTAÑA?"], 1, sizes=[150, 150, 170], hl=(2,))
