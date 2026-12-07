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
     pre=0.05, tono="intriga", hold=0.25, shots=[S(None, f"v:{L}@51.2@0.5", z=(1.0, 1.08), step="EL MITO", w=4.4)],
     sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="Un scooter de movilidad al borde de la cima, entre conos, con el valle debajo", plano="Recorte vertical",
             camara="Acercamiento lento", sonido="Viento del juego + voz", objetivo="Gancho: la pregunta del experimento"))
beat("{LazarBeam|Lázar Bim} subió a comprobarlo. Arriba, nubes de verdad, que no dejan ver nada.", id="b2", tono="animada", hold=0.1,
     shots=[S(None, f"v:{L}@27.1@0.45", w=3.8), S("Arriba", f"v:{L}@31.1@0.42", z=(1.0, 1.05), w=7.8)],
     sb=dict(accion="Un buggy llega a la cima; LazarBeam de pie entre las nubes", objetivo="Preparación del experimento"))
beat("Pero no venía por la vista. Venía por esto.", id="b3", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{L}@39.05@0.41", w=3.9)],
     sb=dict(accion="Camina hacia el scooter aparcado en la roca", objetivo="Mini suspense"))
beat("¿Y el paracaídas? Según él, los paracaídas son para cobardes.", id="b4", tono="animada", hold=0.15,
     shots=[S(None, f"v:{L}@43.05@0.42", w=5.3)], sfx=[("w:cobardes", "pop", 0.3)],
     sb=dict(accion="Ya sentado en el scooter, rumbo al borde", objetivo="Humor: la regla del experimento"))
beat("Al borde. Tres… dos… uno…", id="b5", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{L}@55.4@0.5", z=(1.0, 1.1), w=3.5)], sfx=[("w:Tres", "tick", 0.3), ("w:dos", "tick", 0.3), ("w:uno", "tick", 0.35)],
     sb=dict(accion="El scooter en el filo; abajo, el valle", objetivo="Cuenta atrás"))
beat("", id="b6", dur=7.4, shots=[S(None, f"v:{L}@58.95@0.5", w=7.6)],
     sb=dict(accion="El scooter cae por la ladera, rebota en las rocas y da vueltas", plano="Recorte vertical", sonido="Solo el juego",
             objetivo="El experimento, sin voz"))
beat("Aguantó. Y el {scooter|escúter} siguió rodando montaña abajo, como si nada.", id="b7", tono="sorpresa", hold=0.2,
     shots=[S(None, f"v:{L}@68.85@0.5", z=(1.0, 1.06), step="SOBREVIVIÓ", w=4.0)], sfx=[(0.0, "ding", 0.35)],
     sb=dict(accion="El scooter sigue por un camino de tierra entre los árboles", objetivo="Resultado"))
beat("Su veredicto: los {scooters|escúters} de movilidad son los mejores vehículos del juego. Y bajó… mirando el celular.", id="b8",
     tono="animada", hold=0.3, shots=[S(None, f"v:{L}@73.05@0.5", w=6.9)],
     sb=dict(accion="En primera persona: baja en el scooter con el móvil en la mano", objetivo="Remate cómico"))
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
