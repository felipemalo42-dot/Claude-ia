"""SHORT_02 — «¿Sobrevive un scooter a la montaña más alta de GTA 6?» (9:16). Función: mini experimento.

Concepto: un mito puesto a prueba, con hipótesis, preparación, cuenta atrás, caída en silencio (solo suena el juego) y
veredicto. Gancho: el scooter al borde de la cima, con el valle debajo, y la pregunta. Cierre: el veredicto (en primera persona:
la voz no nombra a ningún creador) y el puente al vídeo largo: «es la curiosidad 4 de 50» y un avance de la nº 6 (Jason cruza
el control del aeropuerto con su arsenal; un guardia corre hacia él) que se congela antes del desenlace: «¿qué crees que pasa?».

Partida: LazarBeam, «Testing Everything In GTA 6» (NwQKirh2dxE, 1080p60 → 30 fps; transcrito): «GTA 6 myth. Can you jump
off the tallest mountain in the game in a mobility scooter and survive?», «Stupid realistic cloud systems!», «parachutes
are for cowards», «I'm alive», «mobility scooters are the best cars in the game», «I'm on Instagram… going down the
mountain». Recortes verticales centrados: su cámara (arriba a la izquierda) y el minimapa quedan fuera. Bajo la voz, el
juego sin su voz (Demucs); en la caída, solo el juego.
"""
from videos import ds_render as R
from videos.s50 import S, EX, L, Q, CTA, CIERRE, music, video, portada, frame_png, ROOT, BASE
import os

B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("Mito de GTA 6: ¿puedes tirarte de la montaña más alta del mapa en un {scooter|escúter} de movilidad… y sobrevivir?", id="b1",
     pre=0.05, tono="intriga", hold=0.25, shots=[S(None, f"v:{L}@51.15@0.5", z=(1.0, 1.05), step="EL MITO", w=2.2), S("puedes", f"v:{L}@22.1@0.47", w=3.2),
            S("scooter", f"v:{L}@52.65@0.5", z=(1.0, 1.06), w=3.0)],
     sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="El scooter de movilidad en la cima, con el valle debajo; la camioneta por la autopista, rumbo a las montañas; otra vez el scooter, ya cerca del borde", plano="Recorte vertical",
             camara="Acercamiento lento", sonido="Viento del juego + voz", objetivo="Gancho: la pregunta del experimento"))
beat("Subimos a comprobarlo. Arriba, nubes de verdad, que no dejan ver nada.", id="b2", tono="animada", hold=0.1,
     shots=[S(None, f"v:{L}@26.65@0.45", w=2.7), S("Arriba", f"v:{L}@29.6@0.42", z=(1.0, 1.04), w=2.9),
            S("ver nada", f"v:{L}@35.1@0.42", w=2.3)],
     sb=dict(accion="Llega a la cima en un buggy; de pie en la cumbre, las nubes tapan el valle", objetivo="Preparación del experimento"))
beat("Pero no veníamos por la vista. Veníamos por esto.", id="b3", tono="intriga", hold=0.1,
     shots=[S(None, f"v:{L}@32.4@0.42", w=2.5), S("Veníamos", f"v:{L}@39.7@0.41", w=1.2), S("esto", f"v:{L}@41.3@0.47", w=3.0)],
     sb=dict(accion="Mira el valle entre las nubes; camina hacia el scooter aparcado en la roca; en «esto», ya va montado en él",
             objetivo="Mini suspense"))
beat("¿Y el paracaídas? No: los paracaídas son para cobardes.", id="b4", tono="animada", hold=0.15,
     shots=[S(None, f"v:{L}@49.56@0.5", w=1.0), S("paracaídas", f"v:{L}@42.55@0.47", dt=0.6, w=3.6),
            S("cobardes", f"v:{L}@46.3@0.42", dt=0.2, w=1.8)], sfx=[("w:cobardes", "pop", 0.3)],
     sb=dict(accion="Junto a los conos del borde, una mochila verde en el suelo (el paracaídas); él sigue subiendo en el scooter por la ladera de la cima", objetivo="Humor: la regla del experimento"))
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
beat("Nuestro veredicto: los {scooters|escúters} de movilidad son los mejores vehículos del juego. Y bajamos… mirando el celular.", id="b8",
     tono="animada", hold=0.3, shots=[S(None, f"v:{L}@84.09@0.62", w=3.6), S("vehículos", f"v:{L}@87.83@0.5", w=1.7),
            S("Y bajamos", f"v:{L}@72.12@0.41", dt=0.4, w=2.8)],
     sb=dict(accion="En primera persona por la carretera, con el velocímetro casi a cero; de espaldas en el scooter; baja por el camino con el móvil en la mano", objetivo="Remate cómico"))
beat("Esta es la curiosidad cuatro de cincuenta. En la número seis, Jason intenta pasar el control del aeropuerto… con todo su arsenal encima.",
     id="b9", tono="intriga", hold=0.15,
     shots=[S(None, f"c:{Q}@513.6"),
            S("En la número", f"c:{Q}@519.0", step="Nº 6 DE 50", freeze_on="¿Qué", freeze_src=525.3, q="¿QUÉ CREES QUE PASA?", **CTA)],
     sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="Tarjeta 16:9 con el nº 6 del vídeo largo: Jason entra en el control de seguridad del aeropuerto, cruza el arco "
                    "y el minimapa se pone rojo; un guardia echa a correr hacia él", plano="Avance 16:9 en tarjeta",
             objetivo="Puente: es una de 50 y la nº 6 promete otro experimento"))
beat("¿Qué crees que pasa? " + CIERRE, id="b10", tono="intriga", hold=1.2, sfx=[("w:¿Qué", "impact", 0.3), ("w:video completo", "ding", 0.3)],
     sb=dict(accion="La imagen se congela con el guardia a la carrera, antes de que lo alcance; «¿QUÉ CREES QUE PASA?» y «MÍRALO EN EL "
                    "VÍDEO COMPLETO» con una flecha hacia el vídeo relacionado", plano="Avance congelado + rótulos propios",
             objetivo="Bucle abierto que solo cierra el vídeo largo"))

FOLDER = f"{BASE}/SHORT_02"
VIDEO = video("s50b", FOLDER, "¿Sobrevive un scooter a la montaña más alta de GTA 6?", "GTA 6 · Nº 4 DE 50", B,
              music("tension", 5021, marks=[(None, 1), ("b4", 2), ("b5", 3), ("b7", 1), ("b8", 2), ("b9", 2), ("b10", 1)], quiet=("b6",)),
              [L, Q], 1,
              {"Primeros 3 s": "Un scooter de movilidad al borde de la montaña más alta y la pregunta: ¿sobrevive?",
               "Mitad": "Cuenta atrás y la caída en silencio, solo con el sonido del juego.",
               "Final": "Sobrevive y el veredicto; «es la 4 de 50» y el avance de la 6 (Jason con su arsenal en el control del aeropuerto) se congela con el guardia a la carrera: «¿qué crees que pasa?», solo en el vídeo completo.",
               "Experiencia": "Un mini experimento real con hipótesis, prueba y veredicto."})

def thumbnail(c):
    bg = frame_png(f"v:{L}@55.4@0.5", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=1.0)
    portada(c, bg, ["¿SOBREVIVE", "A LA", "MONTAÑA?"], 1, sizes=[150, 150, 170], hl=(2,))
