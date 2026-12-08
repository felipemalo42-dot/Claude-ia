"""SHORT_04 — «Esta agua de GTA 6 esconde un detalle que casi nadie ve» (9:16). Función: detalle visual difícil de ver (reto).

Concepto: un reto con bucle abierto. Gancho: agua clara junto a un muelle y la pregunta («¿lo encuentras?»); la respuesta se
promete para el final. Mientras, «dos fáciles» del agua (la ola en círculos al empujar a alguien y la estela al volver
nadando; el chapuzón mayor desde más alto). Vuelta al agua: «vuelve a mirar el agua» repite, a propósito y con el rótulo «OTRA VEZ», el plano del gancho,
con una cuenta atrás de 3 s (sobre la partida en movimiento, no es una imagen congelada); la respuesta, con acercamiento y en
agua que aún no se ha visto: los peces proyectan su sombra en el fondo. Cierre-puente: «es la 49» (nivel 5, «solo lo ve
un obsesivo») y un avance de la nº 50 del vídeo largo, con el sello «SPOILER» y sin desvelarlo: el mapa con la zona vigilada,
Jason que vuelve a escondidas y la imagen congelada antes de ver qué seguía ahí (IGN, I7mNZv36mrQ, 316,4–328 s; el
incendio de la casa que hay justo antes en el original, spoiler fuerte, queda fuera).

Partida: IGN, «99 Incredible Little Details» (QV9A1GYQ4Sc, 4K): agua clara con peces y sombras (799,5–811 s), el empujón al
mar y las ondas (777–790 s), el lanzamiento desde un muelle alto (790,5–795,5 s). Recortes verticales del 4K; la ayuda del
modo foto («ZOOM / EXIT», abajo a la derecha) queda fuera de cuadro.
"""
from videos import ds_render as R
from videos.s50 import S, EX, Q, I, CTA, CIERRE, music, video, portada, frame_png, ROOT, BASE
import os

B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("Esta agua de GTA 6 esconde un detalle que casi nadie ve. ¿Lo encuentras?", id="d1", pre=0.05, tono="intriga", hold=0.2,
     shots=[S(None, f"v:{Q}@799.6@0.45", z=(1.0, 1.06), step="¿LO VES?", w=6.6)], sfx=[(0.0, "whoosh", 0.3)],
     sb=dict(accion="Agua clara y verde junto a un muelle de madera, con piedras en el fondo", plano="Recorte vertical 4K",
             camara="Acercamiento lento", sonido="Agua + voz", objetivo="Gancho: el reto"))
beat("Te lo digo al final. Antes, dos fáciles.", id="d2", tono="animada", hold=0.05,
     shots=[S(None, f"v:{Q}@776.9@0.58", w=8.9)],   # un solo plano continuo hasta el final de d3 (el empujón y las ondas)
     sb=dict(accion="Al atardecer, Jason y un desconocido al borde de un malecón", objetivo="Bucle abierto"))
beat("Uno: empuja a alguien al mar y la ola se abre en círculos…", id="d3", tono="animada", hold=0.0,
     sfx=[("w:círculos", "pop", 0.25)],
     sb=dict(accion="Jason empuja al hombre, que cae al agua; las ondas se abren", objetivo="Detalle fácil 1"))
beat("y al volver nadando, deja su estela.", id="d4", tono="animada", hold=0.1,
     shots=[S(None, f"v:{Q}@785.72@0.5", dt=-0.11, w=4.5)],
     sb=dict(accion="Desde arriba: el hombre nada de vuelta al malecón dejando estela", objetivo="Detalle fácil 1 (remate)"))
beat("Dos: desde más alto, el chapuzón es mucho más grande.", id="d5", tono="sorpresa", hold=0.15,
     shots=[S(None, f"v:{Q}@790.4@0.5", w=1.6), S("el chapuzón", f"v:{Q}@792.05@0.56", w=3.0)], sfx=[("w:el chapuzón", "impact", 0.25)],
     sb=dict(accion="Jason lanza a alguien desde un muelle alto; desde arriba, la gran salpicadura", objetivo="Detalle fácil 2"))
beat("¿Y el difícil? Vuelve a mirar el agua.", id="d6", tono="intriga", hold=0.0,
     shots=[S(None, f"v:{Q}@796.0@0.42", w=1.9), S("Vuelve", f"v:{Q}@799.3@0.45", replay=True, step="OTRA VEZ", w=3.5)],
     sb=dict(accion="Una moto acuática sobre agua turquesa; después, la repetición del plano del principio (rótulo «OTRA VEZ»)", objetivo="Vuelta al reto"))
beat("", id="d7", dur=2.4, shots=[S(None, f"v:{Q}@802.563@0.45", replay=True, timer=3, w=2.7)], sfx=[(0.0, "tick", 0.3), (0.8, "tick", 0.3), (1.6, "tick", 0.35)],
     sb=dict(accion="La repetición sigue, en movimiento, con una cuenta atrás 3-2-1", plano="Recorte vertical + cuenta atrás propia",
             sonido="Agua + tic tac", objetivo="Tiempo para buscar"))
beat("Los peces… proyectan su sombra en el fondo.", id="d8", tono="sorpresa", hold=0.3,
     # la tarjeta del nº 50 entra en la pausa que sigue a la respuesta (el pez y su sombra solo duran 4,3 s antes de un corte del
     # original); el rótulo «Nº 50 DE 50» y el sello salen al decir «La número»
     shots=[S(None, f"v:{Q}@806.42@0.55", z=(1.45, 1.6), fy=0.95, step="SU SOMBRA", w=3.8),
            S("fondo", f"c:{I}@316.45", dt=1.48, step="Nº 50 DE 50", step_cue=True, cues=["La número"], stamp="SPOILER")],
     sfx=[(0.0, "ding", 0.4)],
     sb=dict(accion="Acercamiento a un pez claro y su sombra oscura sobre el fondo de piedras", camara="Acercamiento fuerte",
             objetivo="Respuesta del reto"))
beat("Esta es la cuarenta y nueve. La número cincuenta es un spoiler, así que solo te digo esto: volvimos a donde el juego nos pide no volver…",
     id="d9", tono="intriga", hold=0.1,
     # el tramo del original empieza con la casa en llamas (spoiler del final del capítulo 1): el avance arranca en el mapa (316,45)
     shots=[S("spoiler", f"c:{I}@320.95", dt=-0.2, step="Nº 50 DE 50", step_in=False, freeze_on="y algo", q="¿QUÉ SEGUÍA AHÍ?",
              q_on="¿Qué crees", **CTA)],
     sfx=[("w:La número", "whoosh", 0.3)],
     sb=dict(accion="Tarjeta con el nº 50 del vídeo largo y el sello «SPOILER»: el mapa con la zona vigilada por la policía; Jason se acerca "
                    "a escondidas y la imagen se congela", plano="Avance 16:9 en tarjeta", objetivo="Puente: el último número, con aviso de spoiler"))
beat("y algo seguía ahí. ¿Qué crees que era? " + CIERRE, id="d10", tono="intriga", hold=1.2,
     sfx=[("w:y algo", "impact", 0.3), ("w:video completo", "ding", 0.3)],
     sb=dict(accion="Sobre la imagen congelada, «¿QUÉ SEGUÍA AHÍ?» y «MÍRALO EN EL VÍDEO COMPLETO» con una flecha hacia el vídeo relacionado",
             plano="Avance congelado + rótulos propios", objetivo="Bucle abierto que solo cierra el vídeo largo"))

FOLDER = f"{BASE}/SHORT_04"
VIDEO = video("s50d", FOLDER, "Esta agua de GTA 6 esconde un detalle que casi nadie ve", "GTA 6 · Nº 49 DE 50", B,
              music("nature", 5041, marks=[(None, 1), ("d2", 2), ("d6", 1), ("d8", 2), ("d9", 1), ("d10", 1)], quiet=("d7",)),
              [Q, I], 5,
              {"Primeros 3 s": "Agua clara junto a un muelle y un reto: hay un detalle que casi nadie ve.",
               "Mitad": "Bucle abierto («te lo digo al final») y dos detalles fáciles del agua.",
               "Final": "Cuenta atrás y la respuesta (la sombra de los peces); «es la 49» y el avance de la 50, con sello de spoiler, se congela: «¿qué seguía ahí?», solo en el vídeo completo.",
               "Experiencia": "Un reto visual con recompensa al final."})

def thumbnail(c):
    bg = frame_png(f"v:{Q}@808.5@0.55", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=2.0)
    portada(c, bg, ["¿LO VES?", "CASI NADIE", "LO NOTA"], 5, crop=(0.08, 0.28, 0.92, 1.0), sizes=[180, 130, 130], hl=(0,))
