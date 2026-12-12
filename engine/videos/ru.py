"""VIDEO_LARGO_12 — «¿Quién mató al presidente de GTA 6? El caso Russo» (16:9, 1920×1080, 30 fps).

Experiencia (no lineal): una investigación que el espectador resuelve a la vez que la narradora. Cada capítulo deja una
pieza sin explicar que se cosecha más tarde, y la historia del juego se corta tres veces con la historia real que la
inspira (la Antorcha de la Amistad de Miami, el búnker de Kennedy en Peanut Island, la Operación Northwoods y MKUltra),
siempre con su rótulo: «HISTORIA REAL», «PARALELO · ROCKSTAR NO LO HA CONFIRMADO» o «ESQUEMA · RECREACIÓN GRÁFICA».

Siembra y cosecha:
- El hueco del muro (cap. 1) → el escudo de Cuba en Miami (cap. 2) → el cierre.
- «Tocar rumba de forma inaceptable» (cap. 3) → la banda de rumba del memorando (cap. 6) → el Proyecto Rumba (cap. 9).
- La piscina del recorte en español (cap. 3) → «pool» (cap. 9).
- La llamada del martini (apertura) → la grabadora (cap. 5).
- «Candidatos» (cap. 9) → la espiral (cap. 10) → MKUltra y la película de 1962 (cap. 11).

Partida: una guía en vídeo de IGN (GN3y7scpMYw, 4K) — créditos solo en la descripción y en el comentario fijado. Lleva
locutor: el sonido del juego sale de la pista sin voces (Demucs) con el «ducking» compensado (deduck.py, +20 dB donde habla
el locutor), y el original solo suena en los huecos sin locutor (comprobados palabra a palabra con Parakeet). Los rótulos
de la guía (preguntas, flechas, cifras y tarjeta final) quedan fuera con las ventanas de ru_windows.json, y los subtítulos
del juego en inglés, con botband. La traducción de lo que dicen los personajes aparece abajo, con el nombre de quien habla.
Fotos reales: Wikimedia Commons (dominio público / CC BY-SA; autores y licencias en trabajo/fotos/licencias.json).
"""
import bisect, json, os
import numpy as np
import audio
from gfx import draw_text, rect, text_w, font
from videos import dc_render as R
from videos import gl_render as G
from videos import ru_gfx as X
import mezzanine as MZ

R.GFX.update(X.GFX)
ASF, SAL, AMA, MAR, ROJO = X.ASF, X.SAL, X.AMA, X.MAR, X.ROJO
R.TAGS["RECREACION"] = (AMA, "ESQUEMA · RECREACIÓN GRÁFICA")
R.TAGS["REAL"] = (MAR, "HISTORIA REAL · FUERA DEL JUEGO")
R.TAGS["PARALELO"] = ("#FF8A1F", "PARALELO · ROCKSTAR NO LO HA CONFIRMADO")
R.TAGS["SPOILER"] = ("#FFC72C", "CONTIENE SPOILERS DEL FINAL DE LA MISIÓN")

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
GN = "GN3y7scpMYw"
def N(v, t, dt=0.0, **k): return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, "dt": dt, **k})
def NA(anchor, v, t, **k): return S(anchor, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, **k})
def Gx(anchor, kind, **k): return S(anchor, f"g:{kind}", **k)
def P(img, **k): return Gx(None, "photo", img=img, **k)
def PA(anchor, img, **k): return Gx(anchor, "photo", img=img, **k)
TORCH = "The_Torch_of_Friendship.JPG"; JFK = "John_Fitzgerald_Kennedy_official_White_House_portrait_July_1963_.jpg"
NW = "NorthwoodsMemorandum.jpg"; MK = "Mkultra-lsd-doc.jpg"
TAB = "juego_tablero.jpg"; MURO = "juego_muro.jpg"; PLACA = "juego_placa.jpg"

# ================================================================ APERTURA (ver antes de explicar)
beat("", id="o1", dur=7.6, mus=("none", 0),
     shots=[N(GN, 178.4, ga="orig", z=(1.06, 1.10), dlg=[(179.7, 185.4, "LUCÍA", "Sí, habla el presidente. Necesito un martini sucio, ya.")])],
     sb=dict(accion="Lucía, con los pies sobre un escritorio presidencial, levanta el teléfono", plano="Plano medio", camara="Acercamiento lento",
             sonido="Sin música ni voz: solo la partida y su frase", transicion="Corte seco", objetivo="Entrar por la imagen más rara, sin contexto"))
beat("Esto es una Oficina Oval escondida bajo tierra, en una isla de GTA 6.", id="o2", mus=("storm", 1), tono="intriga", hold=0.3,
     shots=[N(GN, 17.05, z=(1.0, 1.07)), NA("en una isla", GN, 59.4)], sfx=[(0.0, "impact", 0.35)],
     sb=dict(accion="El despacho del búnker; después, el mapa de la isla", sonido="Entra un pulso grave", objetivo="La premisa en una frase"))
beat("Y el presidente que la usaba murió asesinado en 1965.", id="o3", mus=("storm", 1), tono="intriga", hold=0.4,
     shots=[P(TAB, kb=((0.05, 0.0, 0.65, 0.5), (0.13, 0.02, 0.33, 0.22)), kb_t=(0.0, 2.6), rings=[(0.15, 0.03, 0.30, 0.20, 1.4)], cap="EN EL JUEGO")],
     sfx=[("w:asesinado", "impact", 0.35)],
     sb=dict(accion="Recorte de periódico del juego: «RUSSO DEAD!»", plano="Inserto 4K con acercamiento", objetivo="El crimen"))
beat("El caso se cerró. Pero en el centro de Vice City hay un hombre que asegura saber la verdad.", id="o4", mus=("storm", 1), tono="intriga", hold=0.3,
     shots=[P(TAB, kb=((0.30, 0.07, 0.63, 0.43), (0.45, 0.24, 0.62, 0.42)), kb_t=(0.0, 1.6), rings=[(0.52, 0.30, 0.575, 0.37, 0.5)]),
            NA("hay un hombre", GN, 85.85, z=(1.0, 1.05))],
     sfx=[(0.3, "stamp", 0.35)],
     sb=dict(accion="«CASE CLOSED» en el tablero; José, dormitando contra un muro", objetivo="El testigo"))
beat("Para comprobar si tiene razón, hay que descifrar tres códigos, abrir dos búnkeres secretos… y llegar a un final que no es el que parece.",
     id="o5", mus=("storm", 2), tono="intriga", hold=0.4,
     shots=[N(GN, 63.2), NA("abrir dos búnkeres", GN, 301.6), NA("y llegar", GN, 378.0)],
     sfx=[("w:tres códigos", "hit", 0.3), ("w:abrir dos búnkeres", "hit", 0.3), ("w:y llegar", "impact", 0.35)],
     sb=dict(accion="Un teclado en un árbol; pasillos de un búnker; un tanque en plena persecución", plano="Tres destellos",
             transicion="Cortes a golpe", objetivo="Promesa concreta: tres códigos, dos búnkeres, un final engañoso"))
beat("", id="o6", dur=3.6, mus=("storm", 2),
     shots=[Gx(None, "cover", kicker="UNA MISIÓN SECRETA DE GTA 6", lines=["EL CASO", "RUSSO"], sub="tres códigos · dos búnkeres · un presidente muerto")],
     sfx=[(0.05, "impact", 0.4)], sb=dict(plano="Portada", objetivo="El mapa del viaje"))

# ================================================================ 1 · EL TESTIGO
beat("Todo empieza aquí: en el Monumento a los Amigos de la Libertad, en el centro de Vice City.", id="t1", chapter=(1, "EL TESTIGO"),
     mus=("seventies", 1), tono="calma",
     shots=[N(GN, 70.4), PA("en el centro", MURO, lim=(0.06, 0.845), kb=((0.0, 0.06, 1.0, 0.84), (0.0, 0.08, 0.8, 0.8)))],
     sb=dict(accion="Lucía llega en moto a una plaza con banderas", sonido="Música setentera, suave", objetivo="Lugar del crimen... de la memoria"))
beat("Un muro con escudos de países de América, una placa… y, sentado al pie del muro, José Bermúdez.", id="t2", mus=("seventies", 1), tono="calma", hold=0.3,
     shots=[PA("Un muro", MURO, lim=(0.06, 0.845), kb=((0.0, 0.08, 0.8, 0.8), (0.30, 0.10, 1.0, 0.70))),
            PA("una placa", PLACA, kb=((0.0, 0.05, 1.0, 0.95), (0.08, 0.15, 0.50, 0.60))),
            PA("y, sentado", MURO, lim=(0.06, 0.845), kb=((0.0, 0.10, 0.60, 0.84), (0.05, 0.28, 0.40, 0.84)))],
     sb=dict(accion="El muro de medallones, la placa y José", plano="Fotogramas 4K con movimiento lento", objetivo="Presentar al testigo"))
beat("José le cuenta a Lucía que guarda secretos del gobierno. Y le da una dirección.", id="t3", mus=("seventies", 1), tono="intriga", hold=0.4,
     shots=[P(MURO, lim=(0.06, 0.845), kb=((0.05, 0.28, 0.40, 0.84), (0.0, 0.10, 0.75, 0.84))), NA("Y le da", GN, 79.3)],
     sb=dict(accion="José y Lucía junto al muro; el mapa del juego", objetivo="El encargo"))
beat("Pero antes de ir, lee la placa. Está dedicada a la memoria del presidente {Russo|Ruso}: trigésimo quinto presidente de los Estados Unidos, de enero de 1963 a noviembre de 1965.",
     id="t4", mus=("seventies", 1), tono="calma", hold=0.3,
     shots=[P(PLACA, kb=((0.05, 0.10, 0.60, 0.70), (0.10, 0.20, 0.50, 0.60)), cues=["Está dedicada"],
              trans=dict(at=2.2, lines=["Dedicada a la memoria de", "JOE S. RUSSO", "35.º presidente de los Estados Unidos de América", "Enero de 1963 – noviembre de 1965"],
                         hl=[1, 3], side="right", w=760, y=200, size=40))],
     sb=dict(accion="La placa del juego, traducida", plano="Inserto 4K + tarjeta de traducción", objetivo="Primer dato que no cuadra"))
beat("Un presidente que nunca existió… con su propia placa. Y en el muro, cada círculo lleva un escudo. Todos… menos uno.", id="t5",
     mus=("seventies", 1), tono="intriga", hold=0.8,
     shots=[P(PLACA, kb=((0.10, 0.20, 0.50, 0.60), (0.14, 0.24, 0.40, 0.52))),
            PA("Y en el muro", MURO, lim=(0.06, 0.845), kb=((0.0, 0.06, 1.0, 0.84), (0.0, 0.14, 0.45, 0.60)), cues=["menos uno"],
               rings=[(0.193, 0.232, 0.280, 0.402, "c0")])],
     sfx=[("w:menos uno", "tick", 0.4)],
     sb=dict(accion="Medallón de Costa Rica y, al lado, un círculo vacío", objetivo="Siembra: el hueco"))

# ================================================================ 2 · MIAMI, 1964
beat("Ese hueco tiene una historia real. En {Bayfront Park|Béifront Park}, en el centro de Miami, hay un monumento casi idéntico: la Antorcha de la Amistad.",
     id="m1", chapter=(2, "MIAMI, 1964"), mus=("noir", 1), tono="calma",
     shots=[P(TORCH, kb=((0.0, 0.0, 1.0, 1.0), (0.0, 0.40, 1.0, 1.0)), kb_t=(0.5, 7.0), cap="MIAMI · FOTO REAL", cert="REAL")],
     sb=dict(accion="La Antorcha de la Amistad, en Miami", plano="Foto real con movimiento lento", sonido="Noir suave", objetivo="Salir del juego"))
beat("Se construyó en 1960, como símbolo de la amistad de Miami con América Latina. Y en 1964, tras el asesinato de {Kennedy|Kénedi}, se le dedicó a él.",
     id="m2", mus=("noir", 1), tono="calma",
     shots=[P(TORCH, kb=((0.0, 0.40, 1.0, 1.0), (0.02, 0.62, 0.32, 0.86)), kb_t=(2.0, 6.0), cues=["se le dedicó"],
              rings=[(0.062, 0.72, 0.150, 0.80, "c0")], cap="MIAMI · FOTO REAL", cert="REAL")],
     sb=dict(accion="La placa real: «Dedicated in memory of John F. Kennedy»", objetivo="La placa gemela"))
beat("Alrededor están los escudos de los países de América, en orden alfabético. Entre Costa Rica y República Dominicana… hay un hueco. Ahí estaba el escudo de Cuba.",
     id="m3", mus=("noir", 1), tono="intriga", hold=0.6,
     shots=[P(TORCH, kb=((0.0, 0.62, 1.0, 0.88), (0.24, 0.68, 0.58, 0.88)), kb_t=(0.3, 5.0), cues=["hay un hueco"],
              rings=[(0.373, 0.752, 0.440, 0.822, "c0")], cap="MIAMI · FOTO REAL", cert="REAL")],
     sfx=[("w:hay un hueco", "tick", 0.4)],
     sb=dict(accion="El hueco real entre los medallones", objetivo="Cosecha del hueco"))
beat("Ahora, compara. {Kennedy|Kénedi} fue el trigésimo quinto presidente de Estados Unidos. {Russo|Ruso}, también. {Kennedy|Kénedi} gobernó de enero de 1961 a noviembre de 1963. {Russo|Ruso}, exactamente los mismos meses… dos años después. Y los dos terminaron asesinados.",
     id="m4", mus=("noir", 2), tono="intriga", hold=0.6,
     shots=[Gx(None, "versus", imgL=JFK, cropL=(0.22, 0.12, 0.80, 0.55), imgR=TAB, cropR=(0.42, 0.43, 0.52, 0.82),
               rows=[("PRESIDENTE", "Nº 35", "Nº 35"), ("MANDATO", "ENE 1961 – NOV 1963", "ENE 1963 – NOV 1965"), ("FINAL", "ASESINADO", "ASESINADO")],
               ev=[(0, "L"), (0, "R"), (1, "L"), (1, "R"), (9, "badge"), (2, "LR")],
               cues=["Kennedy fue", "también", "Kennedy gobernó", "exactamente", "dos años después", "asesinados"])],
     sfx=[("w:también", "tick", 0.3), ("w:dos años después", "hit", 0.3), ("w:asesinados", "impact", 0.3)],
     sb=dict(accion="Kennedy frente a Russo, fila a fila", plano="Gráfico comparativo", objetivo="El paralelo, con datos"))
beat("Rockstar no lo ha confirmado. Pero parece que construyó su propio {Kennedy|Kénedi}, con su propio muro… y su propio hueco.", id="m5",
     mus=("noir", 1), tono="intriga", hold=0.8,
     shots=[Gx(None, "split", cert="PARALELO", cues=["su propio muro", "su propio hueco"],
               L=dict(img=MURO, box=(0.0, 0.12, 0.42, 0.72), ring=(0.193, 0.232, 0.280, 0.402), tag="GTA 6", col=AMA),
               R=dict(img=TORCH, box=(0.22, 0.66, 0.56, 0.90), ring=(0.373, 0.752, 0.440, 0.822), tag="MIAMI · REAL", col=MAR))],
     sb=dict(accion="El muro del juego y el real, lado a lado, con el hueco marcado", plano="Pantalla partida", objetivo="Cerrar el paralelo con prudencia"))

# ================================================================ 3 · EL APARTAMENTO
beat("La dirección de José lleva a un edificio color salmón, con banderas cubanas.", id="a1", chapter=(3, "EL APARTAMENTO"),
     mus=("mystery", 1), tono="calma", hold=0.2,
     shots=[N(GN, 52.3), NA("salmón", GN, 92.8), NA("cubanas", GN, 96.92)],
     sb=dict(accion="Mapa; edificio salmón; puerta con bandera", sonido="Misterio, bajo", objetivo="Cambio de escenario"))
beat("", id="a2", dur=4.8, mus=("mystery", 1),
     shots=[N(GN, 99.3, z=(1.0, 1.04), dlg=[(99.3, 103.3, "JOSÉ", "Ay, mami. Miéntete a ti misma, no a mí.")])],
     sb=dict(accion="José, ya en su apartamento", sonido="La escena, con la traducción abajo", objetivo="Personaje"))
beat("En las paredes hay planos y mapas. Y encima del escritorio, un tablero lleno de recortes. Los revisamos uno a uno, y los tradujimos.",
     id="a3", mus=("mystery", 1), tono="calma", hold=0.2,
     shots=[N(GN, 104.7), NA("Y encima", GN, 115.1), PA("Los revisamos", TAB, kb=((0.0, 0.0, 1.0, 1.0), (0.03, 0.0, 0.97, 0.9)))],
     sb=dict(accion="Planos en la pared; el tablero de corcho", objetivo="Entramos en la cabeza de José"))
beat("El primero dice: «¡{Russo|Ruso}, muerto! Asesinato en Vice City: matan al presidente a tiros en un hotel».", id="a4", mus=("mystery", 1), tono="intriga", hold=0.3,
     shots=[P(TAB, kb=((0.03, 0.0, 0.97, 0.9), (0.08, 0.0, 0.46, 0.30)), kb_t=(0.0, 1.4), rings=[(0.15, 0.03, 0.30, 0.20, 1.0)],
              trans=dict(at=1.3, lines=["¡RUSSO, MUERTO!", "Asesinato en Vice City:", "matan al presidente a tiros en un hotel"], hl=[0], side="right", w=760, y=230))],
     sb=dict(accion="Recorte «RUSSO DEAD!»", plano="Inserto + traducción"))
beat("Otro, en español, cuenta que el cadáver apareció en una posición comprometida… junto a una piscina.", id="a5", mus=("mystery", 1), tono="intriga", hold=0.4,
     shots=[P(TAB, kb=((0.08, 0.0, 0.46, 0.30), (0.08, 0.22, 0.38, 0.50)), kb_t=(0.0, 1.4), rings=[(0.14, 0.29, 0.31, 0.45, 1.0)], cap="EN ESPAÑOL EN EL JUEGO")],
     sb=dict(accion="Recorte en español", objetivo="Siembra: la piscina"))
beat("Hay un cartel de «Se busca» del {FIB|efe i be}: Manuel Ernesto García. Los cargos: asesinar a un presidente, posesión ilegal de un arma… y tocar rumba de forma inaceptable.",
     id="a6", mus=("mystery", 1), tono="sorpresa", hold=0.3,
     shots=[P(TAB, kb=((0.08, 0.22, 0.38, 0.50), (0.66, 0.06, 0.98, 0.50)), kb_t=(0.0, 1.4), rings=[(0.75, 0.10, 0.91, 0.45, 1.2)],
              cues=["Los cargos", "asesinar", "posesión", "y tocar"],
              trans=dict(at=1.6, lines=["SE BUSCA · FIB", "Manuel Ernesto García", "· Asesinato de un presidente", "· Posesión ilegal de un arma de fuego", "· Tocar rumba de forma inaceptable"],
                         hl=[4], side="left", w=780, y=200, size=38))],
     sb=dict(accion="El cartel de «Se busca»", plano="Inserto + traducción", objetivo="El chiste que va a volver"))
beat("Parece solo un chiste. Guárdalo: va a volver.", id="a7", mus=("mystery", 1), tono="intriga", hold=0.5,
     shots=[P(TAB, kb=((0.66, 0.06, 0.98, 0.50), (0.74, 0.28, 0.92, 0.46)), kb_t=(0.0, 2.0))], sfx=[(0.2, "tick", 0.35)])
beat("Y el último asegura que una inteligencia artificial resolvió el caso: análisis forense de un flamenco inflable, ciencia de la rumba de vanguardia… y caso cerrado.",
     id="a8", mus=("mystery", 1), tono="sorpresa", hold=0.4,
     shots=[P(TAB, kb=((0.74, 0.28, 0.92, 0.46), (0.28, 0.04, 0.66, 0.46)), kb_t=(0.0, 1.4), rings=[(0.31, 0.08, 0.62, 0.42, 1.2)], cues=["análisis", "ciencia", "y caso cerrado"],
              trans=dict(at=1.6, lines=["LA IA RESUELVE EL CASO", "Análisis forense de un flamenco inflable", "Ciencia de la rumba de vanguardia", "CASO CERRADO"],
                         hl=[3], side="right", w=760, y=220))],
     sfx=[("w:y caso cerrado", "stamp", 0.35)],
     sb=dict(accion="La noticia de la IA", objetivo="Humor: el caso «cerrado»"))
beat("Y en el apartamento hay un mensaje grabado del presidente, con una fecha muy concreta.", id="a9", mus=("mystery", 1), tono="intriga", hold=0.2,
     shots=[P("juego_tablero2.jpg", kb=((0.0, 0.0, 1.0, 1.0), (0.05, 0.05, 0.85, 0.85)))])
beat("", id="a10", dur=7.4, mus=("mystery", 1),
     shots=[N(GN, 107.6, z=(1.0, 1.04), dlg=[(108.0, 108.95, "GRABACIÓN DEL PRESIDENTE", "…una esperanza que comparte el dueño de El Rincón Notorio, el señor Matos,"),
                                             (109.0, 113.45, "GRABACIÓN DEL PRESIDENTE", "que ha anunciado que el 3 de enero será, desde ahora, el Día del Sándwich Gratis,"),
                                             (113.5, 115.0, "GRABACIÓN DEL PRESIDENTE", "en honor de mi cumpleaños: ese mismo día, en 1917…")])],
     sb=dict(accion="El teléfono reproduce el mensaje", sonido="La escena, con la traducción abajo", objetivo="La pista del primer código"))
beat("El tres de enero de 1917. El mismo año en que nació {Kennedy|Kénedi}. Apúntalo.", id="a11", mus=("mystery", 1), tono="intriga", hold=0.6,
     shots=[Gx(None, "black", big="3 DE ENERO DE 1917", big_col=AMA)], sfx=[(0.1, "hit", 0.3)])

# ================================================================ 4 · EL BÚNKER DEL PRESIDENTE
beat("El tablero marca una cruz en una islita, frente a la costa de {Leonard|Léonard}.", id="c1", chapter=(4, "EL BÚNKER DEL PRESIDENTE"),
     mus=("tension", 1), tono="calma", hold=0.2, shots=[N(GN, 127.6)],
     sb=dict(accion="Mapa: la isla", objetivo="Siguiente destino"))
beat("Allí hay una puerta con un teclado que pide seis cifras. Y ya tienes todo lo necesario para sacarlas. Si quieres intentarlo, pausa ahora. Tres, dos, uno… Mes, día y año, como en Estados Unidos: cero uno, cero tres, uno siete.",
     id="c2", mus=("tension", 2), tono="intriga", hold=0.6,
     shots=[Gx(None, "code", title="CÓDIGO 1 · LA PUERTA", clue="Una fecha · seis cifras", digits="010317", groups=[2, 2, 2], labels=["MES", "DÍA", "AÑO"],
               cues=["pausa ahora", "Tres, dos", "uno…", "cero uno", "cero tres", "uno siete"])],
     sfx=[("w:pausa ahora", "pop", 0.3), ("w:cero uno", "tick", 0.35), ("w:cero tres", "tick", 0.35), ("w:uno siete", "ding", 0.35)],
     sb=dict(accion="Casillas del código que se rellenan", plano="Gráfico", sonido="Tensión", objetivo="El espectador juega"))
beat("En la isla hay una puerta cubierta de grafitis. Y al lado, el teclado.", id="b1", mus=("tension", 1), tono="calma", hold=1.2,
     shots=[N(GN, 0.0, end_at=139.4), NA("el teclado", GN, 139.4, code="010317", code_at=0.5)],
     sb=dict(accion="Puerta con grafitis; teclado", objetivo="El código funciona"))
beat("Dentro, un túnel de chapa corrugada.", id="b2", mus=("tension", 1), tono="calma", hold=0.3, shots=[N(GN, 149.1)])
beat("", id="b3", dur=5.4, mus=("none", 0), shots=[N(GN, 154.6, ga="orig")],
     sb=dict(accion="Lucía busca el interruptor a oscuras", sonido="Solo la partida", objetivo="Suspense"))
beat("Esto también tiene un paralelo real. En diciembre de 1960, la Marina de Estados Unidos construyó un refugio nuclear para {Kennedy|Kénedi} en {Peanut Island|Pínat Áiland}, frente a {Palm Beach|Palm Bich}, donde pasaba los inviernos. Estaba pensado para treinta personas durante treinta días. Y su entrada… es un túnel de chapa corrugada.",
     id="b4", mus=("mystery", 1), tono="calma", hold=0.4,
     shots=[Gx(None, "facts", cert="REAL", kicker="HISTORIA REAL · PEANUT ISLAND, FLORIDA", title="EL BÚNKER DE KENNEDY", img=JFK, crop=(0.0, 0.3, 1.0, 0.8),
               facts=[("1960", "Lo construye la Marina, en diciembre"), ("DÓNDE", "Una isla frente a Palm Beach"), ("PARA", "30 personas durante 30 días")],
               cues=["En diciembre", "frente a", "treinta personas"]),
            NA("Y su entrada", GN, 160.05, cert="PARALELO")],
     sb=dict(accion="Ficha de datos reales; vuelve el túnel del juego", objetivo="Interrupción no lineal: la historia real"))
beat("Y al encender la luz, aparece esto.", id="b5", mus=("storm", 2), tono="sorpresa", hold=0.6,
     shots=[N(GN, 164.8, z=(1.0, 1.06))], sfx=[(0.0, "riser", 0.3), ("w:aparece", "impact", 0.4)])
beat("Una Oficina Oval de imitación, con su escritorio presidencial.", id="b6", mus=("storm", 1), tono="calma", hold=0.2, shots=[S(None, f"x:{GN}@0", cont=True, z=(1.06, 1.09))])
beat("", id="b7", dur=3.6, mus=("storm", 1),
     shots=[S(None, f"x:{GN}@0", cont=True, z=(1.0, 1.04), dlg=[(173.0, 175.4, "LUCÍA", "Vaya. ¿Habrá códigos nucleares por aquí?")])])
beat("Lucía se sienta, se pone cómoda… y juega a ser presidenta. La llamada del principio, la del martini, es suya.", id="b8",
     mus=("storm", 1), tono="calma", hold=0.4, shots=[N(GN, 186.7, z=(1.0, 1.05))],
     sb=dict(accion="Lucía con gafas de sol y los brazos abiertos", objetivo="Cosecha de la apertura"))

# ================================================================ 5 · LA CINTA
beat("Al fondo del búnker hay un cuarto con una grabadora. Y la grabadora… lo ha grabado todo.", id="r1", chapter=(5, "LA CINTA"),
     mus=("mystery", 1), tono="intriga", hold=0.3, shots=[N(GN, 0.0, end_at=207.9)],
     sb=dict(accion="El cuarto de la grabadora", objetivo="Giro: la cinta"))
beat("", id="r2", dur=4.2, mus=("none", 0),
     shots=[N(GN, 207.9, ga="orig", z=(1.04, 1.06), dlg=[(208.1, 211.8, "LUCÍA, EN LA CINTA", "Sí, habla el presidente. Necesito un martini sucio, ya.")])],
     sb=dict(accion="La grabadora reproduce la frase de Lucía", sonido="La cinta, sola", objetivo="Cosecha"))
beat("Pero la cinta sigue. Y la siguiente voz… ya no es la de Lucía.", id="r3", mus=("mystery", 1), tono="intriga", hold=0.4,
     shots=[N(GN, 0.0, end_at=218.3)])
beat("", id="r4", dur=10.6, mus=("mystery", 1),
     shots=[N(GN, 218.3, z=(1.0, 1.03), dlg=[(218.9, 220.6, "GRABACIÓN", "¿Por qué nos han mandado al Lampedusa?"),
                                            (220.7, 221.9, "GRABACIÓN", "¿Y desde cuándo decide la IAA dónde me alojo?"),
                                            (222.0, 223.0, "GRABACIÓN", "Este maldito trasto… ¿cuáles eran los números?"),
                                            (223.1, 225.9, "GRABACIÓN", "Cinco, dos, nueve, siete. ¿Te dijeron el protocolo?"),
                                            (226.0, 228.8, "GRABACIÓN", "Sí, sí: protocolo dos. Los números. El protocolo. La orden.")])],
     sb=dict(accion="La cinta: voces del pasado", sonido="Música muy baja; la traducción abajo", objetivo="La pista del segundo código"))
beat("Es el presidente, quejándose porque lo cambiaron de hotel… por orden de la {IAA|i a a}, la versión de la {CIA|sía} en el universo de GTA. Y alguien le recuerda cuatro números y un protocolo.",
     id="r5", mus=("mystery", 1), tono="calma", hold=0.4,
     shots=[Gx(None, "quote2", q="¿Y desde cuándo decide la IAA dónde me alojo?", who="LA CINTA · EL PRESIDENTE", img="juego_memo1.jpg", crop=(0.3, 0.2, 1.0, 0.9),
               sub="IAA: la agencia de inteligencia de GTA", sub_at=3.0)],
     sb=dict(accion="La frase clave, destacada", objetivo="Presentar a la IAA"))

# ================================================================ 6 · EL MEMORANDO
beat("En un cajón del escritorio hay una carta de {Roger|Róyer} {McLaren|Mac Láren}, director de la {IAA|i a a}.", id="d1", chapter=(6, "EL MEMORANDO"),
     mus=("noir", 1), tono="calma", hold=0.2, shots=[N(GN, 229.0)],
     sb=dict(accion="La carta en pantalla", objetivo="Entra el villano"))
beat("Le pide al presidente mano dura con Cuba. Y le advierte: cada abuela que abrace en una foto, cada pastelito que se coma en público, cada bebé latino que bese… nos acerca a la guerra nuclear.",
     id="d2", mus=("noir", 1), tono="sorpresa", hold=0.4,
     shots=[Gx(None, "doc", img="juego_memo1.jpg", crop=(0.0, 0.06, 0.27, 0.35), tag="LA CARTA · EN EL JUEGO", size=34,
               lines=["Necesitamos a la opinión pública de nuestro lado.", "Cada abuela que abraza en una foto es un agitador menos que podemos permitirnos vaporizar.",
                      "Cada pastelito que le ven comer debilita nuestra seguridad nacional.", "Cada bebé latino que le ven besar nos acerca un paso a la guerra nuclear."],
               hl=[3], cues=["Le pide", "cada abuela", "cada pastelito", "cada bebé"])],
     sb=dict(accion="La carta y su traducción, línea a línea", plano="Documento + papel", objetivo="Humor negro con contenido"))
beat("Y como al presidente no le gusta su nuevo hotel, le promete que el Lampedusa es igual de bueno. Hasta tiene su propia banda de rumba junto a la piscina.",
     id="d3", mus=("noir", 1), tono="calma", hold=0.3,
     shots=[Gx(None, "doc", img="juego_memo2.jpg", crop=(0.0, 0.18, 0.27, 0.465), tag="LA CARTA · EN EL JUEGO", size=36,
               lines=["Sé cuánto le gustan los sándwiches club de La Villette…", "…pero le aseguro que la comida del Lampedusa es igual de buena.",
                      "Hasta tienen su propia banda de rumba junto a la piscina.", "¿Qué más se puede pedir?"],
               hl=[2], cues=["Y como", "le promete", "Hasta tiene", "piscina"])])
beat("Otra vez, la rumba. Y otra vez, una piscina.", id="d4", mus=("noir", 1), tono="intriga", hold=0.6,
     shots=[P("juego_memo2.jpg", kb=((0.0, 0.40, 0.30, 0.75), (0.0, 0.46, 0.25, 0.66)), kb_t=(0.0, 1.5), rings=[(0.012, 0.538, 0.225, 0.580, 1.0)], spot=(0.005, 0.533, 0.235, 0.585), spot_t=0.2)],
     sfx=[(1.0, "tick", 0.35)], sb=dict(objetivo="Segunda pieza de la rumba"))
beat("La carta termina con una lista de protocolos. Los números de la cinta eran cinco, dos, nueve, siete. Y el protocolo dos marca el orden: segundo, tercero, cuarto y primero. Si quieres sacarlo tú, pausa ahora… Dos, nueve, siete, cinco.",
     id="d5", mus=("tension", 2), tono="intriga", hold=0.6,
     shots=[Gx(None, "proto", digits="5297", order=[2, 3, 4, 1], cues=["el protocolo dos", "pausa ahora", "Dos, nueve", "siete, cinco."])],
     sfx=[("w:pausa ahora", "pop", 0.3), ("w:Dos, nueve", "whoosh", 0.3), ("w:siete, cinco.", "ding", 0.35)],
     sb=dict(accion="Las cuatro cifras se reordenan", plano="Gráfico", objetivo="Segundo código, jugable"))
beat("La caja fuerte se abre. Dentro: la pistola del presidente… y una foto aérea.", id="d6", mus=("tension", 1), tono="calma", hold=0.2,
     shots=[N(GN, 247.0, code="2975", code_at=0.3), NA("la pistola", GN, 252.6), NA("y una foto", GN, 256.5)],
     sb=dict(accion="Caja fuerte, pistola, foto", objetivo="Recompensa y pista"))
beat("Y detrás de la foto, una sola palabra en inglés: {OBSESS|obsés}.", id="d7", mus=("tension", 1), tono="intriga", hold=0.5,
     shots=[N(GN, 258.4), PA("una sola palabra", "juego_obsess.jpg", kb=((0.15, 0.15, 0.85, 0.90), (0.26, 0.28, 0.72, 0.82)), kb_t=(0.0, 2.0))])
beat("No es una palabra. Es un código. Imagina las letras como los números de una calculadora: la O es un cero, la B es un ocho, la S es un cinco y la E es un tres. Cero, ocho, cinco, tres, cinco, cinco.",
     id="d8", mus=("tension", 2), tono="sorpresa", hold=0.6,
     shots=[Gx(None, "obsess", cues=["la O es", "la B es", "la S es", "la E es"])],
     sfx=[("w:la O es", "tick", 0.3), ("w:la B es", "tick", 0.3), ("w:la S es", "tick", 0.3), ("w:la E es", "ding", 0.35)],
     sb=dict(accion="OBSESS se convierte en 085355", plano="Gráfico de siete segmentos", objetivo="Tercer código"))
beat("Si te está gustando resolver esto con nosotros, suscríbete: nos ayuda a seguir investigando casos como este.", id="cta", cta=True,
     mus=("tension", 1), tono="animada", hold=0.4, shots=[N(GN, 55.4), NA("suscríbete", GN, 195.75)],
     sb=dict(accion="Mapa del juego", objetivo="Llamada única, a mitad de vídeo"))

# ================================================================ 7 · EL SITIO NEGRO
beat("El tercer código abre la última marca del mapa: un teclado atornillado a un árbol, en un bosque del suroeste.", id="s1", chapter=(7, "EL SITIO NEGRO"),
     mus=("storm", 2), tono="intriga", hold=0.3,
     shots=[N(GN, 261.5), NA("un teclado", GN, 271.6, code="085355", code_at=0.8)],
     sb=dict(accion="Bosque; teclado en el árbol", objetivo="Segundo búnker"))
beat("Debajo hay una escotilla. Y al bajar la escalera, un cartel: sitio negro de la {IAA|i a a}. Esto es la casa de la agencia.", id="s2", seed_off=1,
     mus=("storm", 2), tono="intriga", hold=0.3, shots=[N(GN, 278.9)])
beat("", id="s3", dur=8.0, mus=("none", 0), shots=[N(GN, 292.4, ga="orig")],
     sb=dict(accion="Pasillos a oscuras, linterna", sonido="Solo la partida", objetivo="Respirar; inmersión"))
beat("Al fondo, una sala de control. Un botón… y se abre la puerta del hangar.", id="s4", mus=("storm", 2), tono="intriga", hold=0.4,
     shots=[N(GN, 305.0), NA("y se abre", GN, 339.0)], sfx=[("w:y se abre", "impact", 0.35)])

# ================================================================ 8 · EL PREMIO
beat("Dentro: cajas de explosivos, un fusil nuevo… y el premio gordo: un tanque.", id="p1", chapter=(8, "EL PREMIO"),
     mus=("trap26", 2), tono="animada", hold=0.3,
     shots=[N(GN, 344.9), NA("y el premio gordo", GN, 353.5)], sfx=[("w:un tanque", "impact", 0.4)])
beat("", id="p2", dur=6.7, mus=("trap26", 3), shots=[N(GN, 361.0)],
     sb=dict(accion="El tanque arrasa la ciudad", sonido="Trap a tope", objetivo="Recompensa de acción"))
beat("Seis estrellas. Media ciudad persiguiendo a un tanque.", id="p3", mus=("trap26", 3), tono="animada", hold=0.6, shots=[N(GN, 368.1)])
beat("", id="p4", dur=2.6, mus=("none", 0), shots=[N(GN, 357.1, ga="orig")], sb=dict(accion="WASTED", sonido="Silencio musical"))
beat("", id="p5", dur=0.9, mus=("none", 0), shots=[Gx(None, "black")])
beat("Aquí es donde mucha gente da el caso por cerrado. Pero en la sala de control quedó una carpeta sin leer.", id="p6", mus=("mystery", 1),
     tono="intriga", hold=0.3, shots=[N(GN, 308.25), NA("una carpeta", GN, 313.1)],
     sb=dict(accion="Vuelta a la sala de control", objetivo="Falso final → giro"))

# ================================================================ 9 · PROYECTO RUMBA
beat("", id="u1", dur=6.6, chapter=(9, "PROYECTO RUMBA"), mus=("mystery", 1),
     shots=[S(None, f"x:{GN}@0", cont=True, z=(1.0, 1.04), dlg=[(315.0, 316.0, "UNA VOZ", "Yo no juego al «pool»."), (316.1, 318.6, "OTRA VOZ", "Eh… ya lo sé. Era una bro… olvídalo."),
                              (319.0, 320.6, "UNA VOZ", "¿Tienen suficientes candidatos?"), (320.7, 321.8, "OTRA VOZ", "Por los pelos. Sería mucho más fácil…")])],
     sb=dict(accion="La carpeta; voces en el búnker", sonido="Misterio bajo; traducción abajo", objetivo="Dos palabras: «pool» y «candidatos»"))
beat("Leímos la carpeta entera. Parte del texto queda en sombra, así que solo traducimos lo que se lee. Es un memorando secreto para {McLaren|Mac Láren}, del Comité de la {IAA|i a a} para la Contención de Cuba. Asunto: Proyecto Rumba. Dice que la campaña para cambiar la postura del presidente sobre Cuba ha sido un fracaso. Que le propusieron la Operación {Longhorn|Lóng jorn}… y que el presidente la rechazó de plano y destituyó al Estado Mayor.",
     id="u2", mus=("mystery", 1), tono="calma", hold=0.4,
     shots=[Gx(None, "doc", dt=-0.66, img="juego_rumba_doc.jpg", crop=(0.0, 0.0, 1.0, 0.47), tag="LA CARPETA · EN EL JUEGO", size=32, font="courier",
               lines=["ALTO SECRETO", "Para: Roger McLaren, director de Asuntos Internacionales", "De: Comité de la IAA para la Contención de Cuba",
                      "Asunto: PROYECTO RUMBA", "Nuestra campaña para influir en la postura del presidente Russo sobre Cuba ha sido un fracaso.",
                      "Se le propuso la OPERACIÓN LONGHORN.", "El presidente rechazó el plan de forma categórica y destituyó al Estado Mayor Conjunto."],
               hl=[3, 6], cues=["Es un memorando", "para McLaren", "del Comité", "Asunto", "Dice que", "Que le propusieron", "y que el presidente"])],
     sb=dict(accion="El documento y su traducción", plano="Documento + papel", objetivo="El móvil"))
beat("Y una cosa más. En inglés, {pool|pul} significa billar… pero también piscina.", id="u3", mus=("mystery", 1), tono="intriga", hold=0.5,
     shots=[Gx(None, "pool", cues=["billar", "piscina"])], sfx=[("w:piscina", "tick", 0.35)])
beat("Ahora junta las piezas. La banda de rumba junto a la piscina del hotel. El Proyecto Rumba. El sospechoso, buscado por tocar rumba. Y el cadáver… junto a una piscina. Demasiada rumba. No puede ser casualidad.",
     id="u4", mus=("tension", 2), tono="intriga", hold=0.6,
     shots=[Gx(None, "rumba", cues=["La banda", "El Proyecto", "El sospechoso", "Y el cadáver", "Demasiada"])],
     sfx=[("w:La banda", "tick", 0.3), ("w:El Proyecto", "tick", 0.3), ("w:El sospechoso", "tick", 0.3), ("w:Y el cadáver", "tick", 0.3), ("w:Demasiada", "impact", 0.4)],
     sb=dict(accion="Cuatro pruebas que se juntan en una palabra", plano="Gráfico", objetivo="El clic"))
beat("Nadie en el juego lo dice con todas las letras. Pero todo apunta a la agencia. Y aquí vuelve la historia real.", id="u5", mus=("tension", 1),
     tono="calma", hold=0.3, shots=[P("juego_rumba1.jpg", kb=((0.0, 0.0, 0.86, 0.86), (0.12, 0.05, 0.80, 0.71)))])
beat("En marzo de 1962, el Estado Mayor Conjunto de Estados Unidos propuso la Operación {Northwoods|Nórth Wúds}: ataques falsos, atribuidos a Cuba, para justificar una invasión. El gobierno de {Kennedy|Kénedi} la rechazó. Y el documento fue secreto hasta 1997.",
     id="u6", mus=("mystery", 1), tono="calma", hold=0.4,
     shots=[P(NW, kb=((0.0, 0.0, 1.0, 0.75), (0.15, 0.0, 0.95, 0.30)), kb_t=(0.5, 6.0), cap="DOCUMENTO REAL · 13 DE MARZO DE 1962", cert="REAL")],
     sb=dict(accion="El memorando real de Northwoods", objetivo="Historia real"))
beat("En el juego, la operación se llama {Longhorn|Lóng jorn}. En la realidad, {Northwoods|Nórth Wúds}. Y en los dos casos, la respuesta fue no.", id="u7",
     mus=("mystery", 1), tono="intriga", hold=0.8,
     shots=[Gx(None, "split", cert="PARALELO", cues=["se llama", "En la realidad"],
               L=dict(img="juego_rumba_doc.jpg", box=(0.05, 0.25, 0.85, 0.47), ring=(0.08, 0.375, 0.43, 0.405), tag="GTA 6 · LONGHORN", col=AMA),
               R=dict(img=NW, box=(0.0, 0.0, 1.0, 0.35), ring=(0.33, 0.11, 0.80, 0.16), tag="REAL · NORTHWOODS", col=MAR))])

# ================================================================ 10 · LA ESPIRAL (spoiler)
beat("", id="e1", dur=4.4, chapter=(10, "LA ESPIRAL"), mus=("none", 0), shots=[Gx(None, "spoiler")], sfx=[(0.2, "buzz", 0.3)],
     sb=dict(accion="Aviso de spoiler y a qué capítulo saltar", objetivo="Cumplir: spoilers solo tras aviso"))
beat("Si vuelves a la sala de control y pulsas el botón otra vez… se abre otra puerta.", id="e2", cert="SPOILER", mus=("storm", 1), tono="intriga", hold=0.2,
     shots=[N(GN, 328.2)])
beat("", id="e3", dur=2.6, cert="SPOILER", mus=("storm", 1),
     shots=[S(None, f"x:{GN}@0", cont=True, z=(1.04, 1.06), dlg=[(332.0, 333.6, "LUCÍA", "Uau… Vale…")])])
beat("Detrás hay una tele con una espiral. Y unas gafas amarillas.", id="e4", cert="SPOILER", mus=("storm", 1), tono="intriga", hold=0.3,
     shots=[N(GN, 321.84, z=(1.0, 1.05))])
beat("Esto es todo lo que se ve del final en las imágenes que revisamos. El resto lo contamos con un esquema, a partir de lo que describen las guías, que coinciden entre sí. La espiral mete a Lucía en una oficina blanca que se repite una y otra vez. Para salir hay que resolver acertijos. Hasta que aparece una pistola. Un pasillo. Y al fondo… el presidente.",
     id="e5", cert="SPOILER", mus=("storm", 1), tono="calma", hold=0.6,
     shots=[Gx(None, "loop", dt=-0.35, cues=["La espiral", "una oficina blanca", "acertijos", "una pistola", "el presidente"])],
     sb=dict(accion="Esquema del bucle (recreación gráfica rotulada)", plano="Blueprint animado", objetivo="Contar el final sin inventar imágenes"))
beat("", id="e6", dur=1.4, mus=("none", 0), shots=[Gx(None, "black")], sfx=[(0.35, "impact", 0.6), (0.36, "snap", 0.4)])
beat("Candidatos. Todo apunta a que eso entrenaba la agencia: asesinos que no saben que lo son. Y en este bucle, el candidato… es Lucía.", id="e7",
     cert="SPOILER", mus=("none", 0), tono="calma", hold=1.0,
     shots=[Gx(None, "quote2", q="¿Tienen suficientes candidatos?", who="LA PREGUNTA DEL SITIO NEGRO", img="juego_rumba2.jpg", crop=(0.1, 0.1, 0.9, 0.9),
               sub="Asesinos que no saben que lo son", sub_at=2.5)],
     sb=dict(accion="La pregunta, sobre la carpeta", sonido="Silencio", objetivo="El giro"))

# ================================================================ 11 · CANDIDATOS DE VERDAD
beat("¿Y esto de dónde sale? De un programa real. En 1953, la {CIA|sía} puso en marcha {MKUltra|eme ka ultra}: experimentos secretos de control mental, con drogas como el {LSD|ele ese de}… muchas veces sin el consentimiento de las personas.",
     id="k1", chapter=(11, "CANDIDATOS DE VERDAD"), mus=("mystery", 1), tono="calma", hold=0.3,
     shots=[Gx(None, "doc", img=MK, crop=(0.0, 0.0, 1.0, 0.72), tag="DOCUMENTO REAL · 1953", head="DOCUMENTO REAL · TRADUCCIÓN", size=38, cert="REAL",
               lines=["9 de junio de 1953", "Proyecto MKULTRA, subproyecto 8", "Continuar el trabajo en el campo del LSD…"], cues=["En 1953", "MKUltra", "con drogas"])],
     sb=dict(accion="Documento real de MKUltra", objetivo="La raíz real"))
beat("En 1973, el director de la {CIA|sía} mandó destruir los archivos. En 1975, el Senado lo investigó. Y en 1977 aparecieron unos veinte mil documentos que se habían salvado.",
     id="k2", mus=("mystery", 1), tono="calma", hold=0.3,
     shots=[Gx(None, "timeline", cert="REAL", title="MKULTRA · HISTORIA REAL",
               items=[(1953, "La CIA pone en marcha MKUltra"), (1973, "Se ordena destruir los archivos"), (1975, "Lo investiga el Senado"), (1977, "Aparecen unos 20.000 documentos")],
               hl=3, cues=["En 1973", "En 1975", "en 1977"])])
beat("Lo que nunca se ha probado es que fabricara un solo asesino. Pero la idea ya estaba en el cine: en 1962 se estrenó una película sobre un soldado al que condicionan para matar. Su título original significa «El candidato de Manchuria»… y quizá de ahí venga la palabra «candidatos».",
     id="k3", mus=("mystery", 1), tono="intriga", hold=0.6,
     shots=[Gx(None, "quote2", q="El candidato de Manchuria", who="PELÍCULA DE 1962 · TÍTULO ORIGINAL, TRADUCIDO", col=MAR, cert="REAL")],
     sb=dict(accion="El título, destacado", objetivo="Cerrar la palabra «candidatos»"))

# ================================================================ 12 · EL EXPEDIENTE
beat("Según las guías, la misión termina donde empezó: en el apartamento de José.", id="x1", chapter=(12, "EL EXPEDIENTE"), mus=("seventies", 1),
     tono="calma", hold=0.2,
     shots=[P(TAB, kb=((0.30, 0.30, 1.0, 1.0), (0.52, 0.45, 0.95, 1.0)), cert="GUIAS")])
beat("José está dormido. Así que Lucía le deja el expediente al lado… y se va. Después de años contando su teoría en una plaza, la prueba de que tenía razón le llega… mientras duerme.",
     id="x2", mus=("seventies", 1), tono="calma", hold=0.6,
     shots=[Gx(None, "sofa", cues=["le deja", "Después de años"])],
     sb=dict(accion="Esquema: el expediente junto a José dormido (recreación rotulada)", objetivo="Final agridulce"))
beat("En la historia real, la investigación oficial de 1964 concluyó que el asesino de {Kennedy|Kénedi} actuó solo. Y nunca se ha demostrado que la {CIA|sía} estuviera detrás.",
     id="x3", mus=("seventies", 1), tono="calma", hold=0.4,
     shots=[P(JFK, kb=((0.0, 0.23, 1.0, 0.60), (0.115, 0.257, 0.885, 0.543)), kb_t=(0.0, 7.0), cap="JOHN F. KENNEDY · 1963 · FOTO REAL", cert="REAL")])
beat("En GTA 6, en cambio, el juego deja bastante claro quién estaba detrás.", id="x4", mus=("seventies", 1), tono="intriga", hold=0.6,
     shots=[P(TAB, kb=((0.30, 0.30, 0.65, 0.90), (0.40, 0.42, 0.54, 0.84)), kb_t=(0.0, 3.0))])

# ================================================================ CIERRE
beat("La próxima vez que pases por el centro de Vice City, fíjate en la placa. Y en el hueco del muro.", id="z1", mus=("seventies", 1), tono="calma", hold=0.6,
     shots=[P(MURO, lim=(0.06, 0.845), kb=((0.0, 0.14, 0.45, 0.60), (0.0, 0.06, 1.0, 0.84)), kb_t=(0.5, 5.0), rings=[(0.193, 0.232, 0.280, 0.402, 0.3)])])
beat("Y ahora te pregunto: si fueras Lucía, ¿despertarías a José para contárselo? Te leo en los comentarios.", id="z2", mus=("seventies", 1),
     tono="animada", hold=0.8,
     shots=[Gx(None, "question", img=MURO, crop=(0.0, 0.10, 0.6, 0.84), lines=["SI FUERAS LUCÍA,", "¿DESPERTARÍAS", "A JOSÉ?"])], sfx=[(0.1, "pop", 0.3)])
beat("", dur=20.0, mus=("seventies", 1), id="end", shots=[Gx(None, "end", title="SIGUIENTE CASO", sub="Más GTA 6, contado de otra forma")], trans="fade")

# ================================================================ rótulo del código tecleado (sobre los planos de teclado)
def my_overlay(c, gt, ctx):
    R.overlay(c, gt, ctx)
    T = R.table(ctx); i = max(0, bisect.bisect_right(T["starts"], gt) - 1); sh = T["shots"][i]
    if not sh.get("code") or gt > ctx.total - 20.3: return
    tau = gt - sh["t0"]; code = sh["code"]; t0 = sh.get("code_at", 0.4)
    n = int(max(0.0, tau - t0) / 0.22) + (1 if tau >= t0 else 0); n = min(n, len(code))
    if tau < t0 - 0.3: return
    a = X.ease_out(X.prog(tau, t0 - 0.3, t0))
    f = font("techmono", 54); w = 6 * 52 + 200; x = X.W - w - 50; y = 150
    rect(c, x, y, w, 96, "#0B0C10", 0.86 * a, r=18); rect(c, x, y, w, 96, AMA, a, r=18, stroke=3)
    draw_text(c, "CÓDIGO", x + 26, y + 60, "ovmonomd", 24, SAL, a, tracking=2)
    for k in range(len(code)):
        draw_text(c, code[k] if k < n else "·", x + 170 + k * 52, y + 68, "techmono", 54, AMA if k < n else "#5A606B", a)

# ================================================================ música por tramos (como ll.py)
def music_fn(total, beats_tl):
    """Crossfade de 1,2 s entre estilos; «none» es silencio, y entrar o salir de él es un corte casi seco (0,25 s)."""
    segs = []
    for b, bd in zip(B, beats_tl):
        st, lv = b.get("mus", ("storm", 1))
        if segs and segs[-1]["style"] == st: segs[-1]["en"].append((bd["start"] - segs[-1]["t0"], lv))
        else: segs.append(dict(style=st, t0=bd["start"], en=[(0.0, lv)]))
    n = int(total * audio.SR); out = np.zeros((n, 2)); xf = 1.2; dry = 0.25
    for i, sg in enumerate(segs):
        if sg["style"] == "none": continue
        prev_mus = i > 0 and segs[i - 1]["style"] != "none"
        next_mus = i + 1 < len(segs) and segs[i + 1]["style"] != "none"
        t1 = segs[i + 1]["t0"] if i + 1 < len(segs) else total
        a0 = max(0.0, sg["t0"] - (xf / 2 if prev_mus else 0.0))
        e0 = min(total, t1 + (xf / 2 if next_mus else 0.0))
        en = [(max(0.0, tt + (sg["t0"] - a0)), lv) for tt, lv in sg["en"]]
        y = audio.compose(sg["style"], e0 - a0, energy=en, seed=8300 + 23 * i, key_shift=0)
        L = len(y); s = int(a0 * audio.SR)
        fi = int((xf if prev_mus else (dry if i else 0.05)) * audio.SR); fi = min(fi, L)
        y[:fi] *= np.linspace(0, 1, fi)[:, None] ** 1.2
        fo = int((xf if next_mus else (dry if i + 1 < len(segs) else 2.5)) * audio.SR); fo = min(fo, L)
        y[L - fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
        e = min(n, s + L); out[s:e] += y[: e - s]
    return out / (np.abs(out).max() + 1e-9) * 0.8

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "VIDEO_LARGO_12_GTA6_EL_CASO_RUSSO"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)
_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
VIDEO = dict(id="ru", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="noche", credit=False,
             title="¿Quién mató al presidente de GTA 6? El caso Russo",
             format="Largo (16:9, 1920×1080, 30 fps) · partida real de GTA 6 con su sonido + historia real rotulada", music="storm", music_fn=music_fn,
             voice="host", beats=B, overlay=my_overlay, grade=None, music_gain=0.26, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={GN: 0.0}, game_duck_db=-15.0, game_level=-16.0,
             # subtítulos del juego en inglés (fila superior del texto en el intermedio 1080p)
             botband={GN: [(20.5, 22.0, 955), (85.7, 92.5, 915), (98.5, 103.6, 955), (107.5, 115.2, 925), (172.5, 175.6, 955), (179.5, 187.5, 955),
                           (207.5, 212.6, 955), (218.5, 228.6, 955), (314.5, 321.9, 955), (331.5, 333.6, 955), (373.5, 375.5, 955)]},
             # pista sin voces con el «ducking» del locutor compensado (+20 dB) y normalizada; +6 dB la deja al nivel del original
             game_audio_stems={GN: (f"{_SCR}/sep/ru/dm/htdemucs/gn/no_vocals_dd.wav", 6.0)},
             src_names={GN: "IGN · guía del búnker y el tanque de GTA 6"},
             retencion={"Primeros 15 s": "Lucía pide un martini haciéndose pasar por el presidente en una Oficina Oval bajo tierra; luego, el crimen y la promesa (tres códigos, dos búnkeres, un final engañoso).",
                        "Minuto 1": "El testigo, la placa de un presidente que no existió y un hueco en el muro, sin explicar.",
                        "Mitad": "El hueco resuelto en Miami; tres códigos que el espectador puede resolver con pausa; el CTA, único.",
                        "Final": "Falso final con el tanque, la carpeta del Proyecto Rumba, el clic de las piezas y el giro de la espiral (con aviso).",
                        "Experiencia": "Una investigación con siembra y cosecha y tres saltos a la historia real, no una guía paso a paso."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

# ================================================================ informe de planos (tras la etapa de audio): ventanas, cortes y rótulos
_TL = os.path.join(_ROOT, FOLDER, "trabajo", "timeline.json")
def montaje_report():
    """Para cada plano x: dice qué tramo del original usa y avisa si se sale de su ventana (se congelaría)."""
    if not os.path.exists(_TL): return None
    tl = json.load(open(_TL)); rep = []
    class C: pass
    ctx = C(); ctx.V = VIDEO; ctx.tl = tl; ctx.total = tl["total"]
    R._T.clear(); T = R.table(ctx)
    for s_ in T["shots"]:
        if not s_["src"].startswith("x:"): continue
        v, t = s_["src"][2:].split("@"); t = float(t); d = s_["t1"] - s_["t0"]
        if s_.get("freeze") is not None: d = min(d, float(s_["freeze"]))
        e = t + d * MZ.rate(v)
        w = [(a, b) for a, b in MZ.windows_for(v) if a <= t + 1e-6 < b]
        b = T["beats"][s_["beat"]]["b"].get("id")
        if not w: rep.append(f"FUERA DE VENTANA {b}: {t:.2f}"); continue
        a_, b_ = max(w, key=lambda x: x[1]); flag = "  ← SE SALE" if e > b_ - 0.05 else ""
        rep.append(f"{b:5s} {s_['t0']:7.2f}–{s_['t1']:7.2f}  GN {t:7.2f}–{e:7.2f}  (ventana {a_}–{b_}){flag}")
    R._T.clear()
    open(os.path.join(_ROOT, FOLDER, "trabajo", "montaje_ru.txt"), "w").write("\n".join(rep) + "\n")
    return rep

def thumbnail(c):
    """La Oficina Oval bajo tierra (fotograma real) + «¿QUIÉN MATÓ AL PRESIDENTE?»: misterio sin revelar el final."""
    import skia
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo")
    R._bg(c, os.path.join(base, "miniatura_fondo.png"), 0, 0, Wt, Ht)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 330)], [skia.Color(8, 9, 11, 245), skia.Color(8, 9, 11, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 330, Wt, 330), g)
    rect(c, 40, 36, 250, 62, "#FFC72C", 1, r=12); draw_text(c, "GTA 6", 165, 84, "anton", 48, "#16181B", 1, align="center", tracking=4)
    draw_text(c, "¿QUIÉN MATÓ", 52, Ht - 160, "anton", 104, "#F3F0E9", 1, tracking=2)
    draw_text(c, "AL PRESIDENTE?", 52, Ht - 46, "anton", 112, "#FFC72C", 1, tracking=2)
    c.save(); c.translate(1010, 150); c.rotate(-8)
    rect(c, -235, -52, 470, 104, "#E5484D", 0.95, r=10, stroke=8); draw_text(c, "¿CASO CERRADO?", 0, 22, "anton", 58, "#E5484D", 1, align="center", tracking=3)
    c.restore()
