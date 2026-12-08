"""SHORT_03 — «La casa de GTA 6 donde alguien sabe que está en un videojuego» (9:16). Función: microhistoria / hallazgo.

Concepto: una microhistoria con origen (una foto aparecida en 2021), confirmación (la casa existe en Belleville y se puede
entrar) y descubrimiento (el tablero conspiranoico del garaje, nota a nota, traducido en pantalla con rótulos propios).
Gancho: el tablero «IT'S A SIMULATION» y la frase. Remate: el crimen ha subido hace poco… ¿será porque tú empezaste a jugar?
Cierre-puente: «es la curiosidad 42 de 50» (nivel 4, «la letra pequeña») y un avance de la nº 38 del vídeo largo (el libro
sobre un pistolero de Red Dead Redemption 2; su autor encontró el cadáver en la nieve) que se congela antes de decir quién lo
dejó ahí. Ese avance sale de otro Short de IGN (ZCYBVSVEgo0), en la misma franja recortada, sin su logo.

Partida: Short de IGN (AtEFWFI5VmQ; transcrito): «the same house… seen in a photo that was found in the San Andreas remaster
back in 2021… fans theorized that it was a GTA 6 teaser. Not only was that confirmed, but you can actually go inside…
Shout out to Jared from the GTA mapping community for discovering this… in Belleville… break in through the garage…
conspiracy board… same character models… obsession with the number six, cars disappearing… non-existence of children…
unable to leave Leonida… crime has recently spiked». En el tablero se lee además «Why can't I leave Leonida?» y «There is
nothing behind closed doors». Franja 16:9 limpia (sin el título ni los subtítulos de IGN) en tarjeta sobre su fondo.
Crédito del hallazgo (Jared, comunidad GTA mapping) en la descripción. Tres planos de apoyo de partidas reales del vídeo de IGN
«11 Things You Didn't Know You Could Do» (I7mNZv36mrQ): un autobús lleno de adultos («no hay niños»), un tren sobre un puente
(«no puede salir de Leonida») y un atraco con tiroteo («¿será porque tú empezaste a jugar?»).
"""
from videos import ds_render as R
from videos.s50 import S, EX, CTA, CIERRE, music, video, portada, frame_png, ROOT, BASE, I
import os

H = "igHouseS"
RD = "igRdrS"   # avance del nº 38: el libro del pistolero de Red Dead Redemption 2
CR = dict(crop=(0.12, 0.0, 0.88, 1.0), cy=800)   # tarjeta más alta (recorte 4:3 del centro de la franja)
# avance del libro (Short de IGN): sin el 14 % de arriba (ahí está el logo, x 0,82-0,92 · y 0-0,125) y algo más arriba,
# para que la pregunta, el botón «MÍRALO EN EL VÍDEO COMPLETO» y la flecha quepan sobre el subtítulo
CRB = dict(crop=(0.10, 0.14, 0.90, 1.0), cy=700)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("En esta casa de GTA 6 vive alguien convencido de que está dentro de un videojuego.", id="c1", pre=0.05, tono="intriga", hold=0.2,
     shots=[S(None, f"c:{H}@26.05", step="«ES UNA SIMULACIÓN»", **CR), S("alguien", f"c:{H}@28.8", **CR),
            S("que está", f"c:{H}@50.85", **CR)], sfx=[(0.0, "impact", 0.3)],
     sb=dict(accion="Tablero de corcho lleno de notas: «IT'S A SIMULATION»; la cámara se acerca a «IT'S A…»; Jason en el garaje bajo la pintada «SIMULANTS RISE»",
             plano="Franja 16:9 en tarjeta", camara="Acercamiento", sonido="Golpe + voz", objetivo="Gancho: la idea más rara en la primera frase"))
beat("Y la casa tiene historia. En dos mil veintiuno, su foto apareció dentro del remaster de San Andreas.", id="c2", tono="intriga", hold=0.15,
     shots=[S(None, f"c:{H}@0.0", dt=0.16, **CR), S("En dos", f"c:{H}@1.85", step="2021", **CR)],
     sb=dict(accion="Jason baja del auto frente a la casa; la foto enmarcada de la misma casa", objetivo="Origen del misterio"))
beat("Los fans dijeron que era una pista de GTA 6. Acertaron: está en {Belleville|Bélvil}.", id="c3", tono="animada", hold=0.15,
     shots=[S(None, f"c:{H}@6.92", dt=-0.45, **CR), S("Acertaron", f"c:{H}@10.9", dt=-0.27, **CR),
            S("en Belleville", f"c:{H}@20.75", dt=0.06, step="BELLEVILLE")], sfx=[("w:Acertaron", "ding", 0.3)],
     sb=dict(accion="Jason cruza el jardín; ya dentro de la casa; el mapa marca Belleville", objetivo="Confirmación"))
beat("Hay que entrar forzando el garaje. Y adentro, entre trastos…", id="c4", tono="intriga", hold=0.0,
     shots=[S(None, f"c:{H}@22.85", dt=-0.5, **CR), S("Y adentro", f"c:{H}@15.5", **CR)],
     sb=dict(accion="Jason levanta la puerta del garaje y entra entre trastos hasta el tablero (un solo plano continuo)", objetivo="Entrada al hallazgo"))
beat("un tablero lleno de notas. Los desconocidos tienen la misma cara, todo gira alrededor del seis, los autos desaparecen… "
     "y no hay niños por ningún lado.", id="c5", tono="intriga", hold=0.15,
     shots=[S("Los desconocidos", f"c:{H}@29.95", step="MISMA CARA", **CR), S("todo", f"c:{H}@32.35", dt=-0.3, **CR),
            S("del seis", f"c:{H}@34.75", step="6 6 6", **CR), S("los autos", f"c:{H}@36.0", step="AUTOS QUE SE ESFUMAN", **CR),
            S("y no hay", f"c:{H}@38.25", step="¿Y LOS NIÑOS?", **CR), S("lado", f"c:{I}@172.1")],
     sb=dict(accion="El tablero nota a nota: «IDENTICAL PEOPLE», «PEOPLE ARE PRETENDING», una hoja llena de seises, «CARS ARE DISAPPEARING», "
                    "«WHERE ARE ALL THE CHILDREN»; un autobús lleno… solo de adultos",
             plano="Franja 16:9 en tarjeta con rótulo traducido; plano de apoyo de una partida real (autobús)", objetivo="Escalada: cada nota, más rara"))
beat("Tampoco entiende por qué no puede salir de Leonida.", id="c6", tono="intriga", hold=0.05,
     shots=[S(None, f"c:{H}@40.3", step="¿POR QUÉ NO PUEDO IRME?", **CR), S("de Leonida", f"c:{I}@241.0")],
     sb=dict(accion="Nota verde: «WHY CAN'T I LEAVE?» y «Why can't I leave Leonida? Tried to buy tickets to Los Santos»; "
                    "un tren cruza un puente sobre el agua… sin salir del mapa", objetivo="Escalada"))
beat("Y jura que no hay nada detrás de las puertas cerradas.", id="c7", tono="intriga", hold=0.1,
     shots=[S(None, f"c:{H}@43.05", step="NADA TRAS LAS PUERTAS", **CR), S("puertas", f"c:{H}@48.3", **CR)],
     sb=dict(accion="Cartel: «THERE IS NOTHING BEHIND CLOSED DOORS»; la pared de pintadas: «DOORS AREN'T REAL!», «I CAN'T TAKE ANYMORE»", objetivo="Escalada"))
beat("Lo último que anotó: el crimen se disparó hace poco. ¿Será porque tú empezaste a jugar?", id="c8", tono="sorpresa", hold=0.3,
     shots=[S(None, f"c:{H}@45.8", step="EL CRIMEN SUBE", **CR), S("hace poco", f"c:{I}@469.8", dt=-0.4)],
     sfx=[("w:empezaste a jugar", "impact", 0.3)],
     sb=dict(accion="Una gráfica que se dispara; tras un tiroteo, los antidisturbios entran y llegan hasta él (partida real)", objetivo="Remate: el jugador es la prueba"))
beat("Esta es la curiosidad cuarenta y dos de cincuenta. En la número treinta y ocho, encontramos un libro sobre un pistolero de "
     "Red Dead Redemption 2… y su autor dice que encontró el cadáver en la nieve.", id="c9", tono="intriga", hold=0.15,
     shots=[S("curiosidad", f"c:{H}@12.69", dt=-0.08, step="Nº 42 DE 50", **CR),
            S("En la número", f"c:{RD}@0.05", step="Nº 38 DE 50", **CRB),
            S("Redemption", f"c:{RD}@18.6", dt=0.45, step="Nº 38 DE 50", step_in=False, **CRB),
            S("el cadáver", f"c:{RD}@17.5", step="Nº 38 DE 50", step_in=False, freeze=0.35, q="¿QUIÉN LO DEJÓ AHÍ?", q_on="¿Adivinas",
              **CRB, **CTA)],
     sfx=[("w:En la número", "whoosh", 0.3)],
     sb=dict(accion="Al decir «curiosidad cuarenta y dos», el garaje de la casa con «Nº 42 DE 50»; luego la tarjeta del nº 38 del vídeo largo: "
                    "la portada del libro del pistolero y sus páginas, la página roja del autor y, al decir «el cadáver», la imagen de la nieve, "
                    "que se congela antes del fundido", plano="Avance en tarjeta (franja del Short de IGN, sin su logo)",
             objetivo="Puente: es una de 50 y la nº 38 conecta GTA 6 con Red Dead Redemption 2"))
beat("¿Adivinas quién lo dejó ahí? " + CIERRE, id="c10", tono="intriga", hold=1.2,
     sfx=[("w:¿Adivinas", "impact", 0.3), ("w:video completo", "ding", 0.3)],
     sb=dict(accion="Sobre la imagen congelada, «¿QUIÉN LO DEJÓ AHÍ?» y «MÍRALO EN EL VÍDEO COMPLETO» con una flecha hacia el vídeo relacionado",
             plano="Avance congelado + rótulos propios", objetivo="Bucle abierto que solo cierra el vídeo largo"))

FOLDER = f"{BASE}/SHORT_03"
VIDEO = video("s50c", FOLDER, "La casa de GTA 6 donde alguien sabe que está en un videojuego", "GTA 6 · Nº 42 DE 50", B,
              music("mystery", 5031, marks=[(None, 1), ("c5", 2), ("c8", 3), ("c9", 2), ("c10", 1)]),
              [H, I, RD], 4,
              {"Primeros 3 s": "Un tablero que dice «es una simulación» y la frase: alguien en GTA 6 sabe que vive en un videojuego.",
               "Mitad": "El origen (la foto de 2021) y las notas del tablero, una más rara que otra.",
               "Final": "El crimen subió hace poco… ¿por ti? «Es la 42 de 50» y el avance de la 38 (un libro sobre un pistolero de RDR2 cuyo cadáver quedó en la nieve) se congela: «¿quién lo dejó ahí?», solo en el vídeo completo.",
               "Experiencia": "Una microhistoria de misterio con hallazgo real."})

def thumbnail(c):
    bg = frame_png(f"c:{H}@25.75", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=1.2)
    portada(c, bg, ["ÉL SABE", "QUE ESTÁ EN", "UN JUEGO"], 4, card=(0.12, 0.0, 0.88, 1.0), sizes=[170, 130, 170], hl=(2,))
