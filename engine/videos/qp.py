"""VIDEO_LARGO_11 — «¿Qué pasa si…? Puse a prueba GTA 6 con 4 experimentos» (16:9). Solo GTA 6, partidas reales.

Por qué este formato: es lo que más se ha visto en español desde el lanzamiento. En Shorts, los «ESTO PASA SI…» rondan
7–9 millones de vistas cada uno; en largos, «¿QUÉ PASA SI TIENES 6 ESTRELLAS?» (3,3 M). Aquí no inventamos nada: son
cuatro experimentos reales, grabados y cronometrados por cuatro jugadores distintos, contados como una escalera.

Experiencia: cuatro preguntas «tontas», de la más inocente a la que rompe el juego. Cada una cambia de tono:
1. La gasolina (curiosidad y un castigo inesperado: el rastreador).
2. Seis estrellas con una bala (comedia: Jason escondido detrás de un refrigerador).
3. El cuerpo (humor negro y escándalo: una hora sin que nadie llame… y el giro de por qué llaman).
4. Salir del mapa (épica de fracasos: lancha, avión, glitch, helicóptero… y el paracaídas).
Primero se ve, luego se explica. El mapa del viaje (las 4 preguntas) va en el primer minuto.

Partidas (créditos en la descripción y en el comentario fijado, nunca en pantalla). Todas llevan comentarista: bajo la
narración suena la pista sin voces (Demucs), y el original solo donde el comentarista calla (comprobado).
- MotiveGTA, gasolina (jFHpHTjyQ8o, 20/11/2026): sus tarjetas de resultados no salen; los números van en gráficos propios.
- IGN, seis estrellas con una bala (JZmmq3CS5Jo, 27/11/2026): sin el tramo de pantalla partida (montaje de IGN).
- jmwFILMS, cuerpos y policía (KBJzcFvhkBo, 26/11/2026): su cronómetro en pantalla es la prueba de los tiempos.
- Frosher, salir del mapa (GlngSbUrT9c, 29/11/2026): la cámara del jugador queda fuera con un recorte desde 4K
  (qp_windows.json: arriba a la izquierda hasta 330 s; a la derecha después).
"""
import os
import numpy as np
import audio
from videos import dc_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
MG, IG, JM, FR = "jFHpHTjyQ8o", "JZmmq3CS5Jo", "KBJzcFvhkBo", "GlngSbUrT9c"
def N(v, t, dt=0.0, **k):
    """Plano exacto: ese segundo del original, al empezar el beat (+dt). Sin ajuste automático."""
    return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, "dt": dt, **k})
def NA(anchor, v, t, **k):
    """Plano exacto anclado a una palabra de la narración."""
    return S(anchor, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, **k})
def Gx(anchor, kind, **k): return S(anchor, f"g:{kind}", **k)
SAL = "#F3F0E9"; ROJO = "#E5484D"; AMA = "#FFC72C"; MAR = "#13A8A0"

# ================================================================ GANCHO
beat("Esto es GTA 6… cuando le haces las preguntas equivocadas.", id="o1", pre=0.1, mus=("none", 0), tono="intriga", hold=0.4,
     shots=[N(JM, 543.3, z=(1.0, 1.08)), NA("las preguntas", FR, 236.0, z=(1.0, 1.04))],
     sfx=[("w:las preguntas", "impact", 0.35)],
     sb=dict(accion="Una mujer pasa caminando junto a un cadáver; un helicóptero quieto en medio del cielo", plano="General",
             sonido="Solo el juego", transicion="Corte seco", objetivo="Dos imágenes absurdas antes de explicar nada"))
beat("¿Cuánto dura un tanque de gasolina? ¿Se pueden conseguir seis estrellas con una sola bala? Si dejas un cuerpo tirado, ¿cuánto tardan en llamar a la policía? ¿Y qué hay más allá del borde del mapa?",
     id="o2", mus=("tension", 1), tono="animada", hold=0.4,
     shots=[N(MG, 120.0), NA("seis estrellas", IG, 46.0), NA("Si dejas", JM, 1008.5), NA("más allá", FR, 312.0, z=(1.0, 1.06))],
     sfx=[(0.0, "tick", 0.3), ("w:seis estrellas", "tick", 0.3), ("w:Si dejas", "tick", 0.3), ("w:más allá", "tick", 0.3)],
     sb=dict(accion="El auto rojo en la carretera; Jason frente a un Taco Bomb; un cuerpo bajo un puente; Jason nadando en mar abierto",
             plano="Uno por pregunta", camara="Acercamiento lento", objetivo="El mapa del viaje: cuatro preguntas, cuatro imágenes"))
beat("", id="o3", dur=3.6, mus=("tension", 2),
     shots=[Gx(None, "cover", kicker="GTA 6 · 4 EXPERIMENTOS", lines=["¿QUÉ PASA", "SI…?"], sub="del más tonto al que rompe el mapa")],
     sfx=[(0.05, "impact", 0.4)], sb=dict(plano="Portada", objetivo="Promesa: una escalera"))

# ================================================================ 1 · LA GASOLINA
beat("En GTA 6, por primera vez, los autos se quedan sin gasolina.", id="g1", chapter=(1, "LA GASOLINA"), mus=("electro", 1), tono="calma", hold=0.2,
     shots=[N(MG, 222.0, z=(1.0, 1.06))],
     sb=dict(accion="El sedán rojo con el indicador de gasolina en rojo", objetivo="La regla nueva"))
beat("Un jugador quiso saber cuánto dura un tanque. Llenó el de un sedán común… por veinticuatro dólares.", id="g2", mus=("electro", 1), tono="calma",
     shots=[N(MG, 46.0), NA("por veinticuatro", MG, 52.0, zoom=(0.5, 0.5, 1.3, 1.3), zoom_at=0.4)],
     sb=dict(accion="La gasolinera: «REFUEL ($24) / REPAIR ($79)»", plano="Medio + menú", objetivo="El experimento, con un dato concreto"))
beat("Y le dio la vuelta completa a Leonida.", id="g3", mus=("electro", 2), tono="animada", hold=0.2,
     shots=[N(MG, 69.8, z=(1.0, 1.0))], sb=dict(accion="El mapa con la ruta en bucle", objetivo="La escala del viaje"))
beat("El indicador pasa de verde… a naranja… a rojo.", id="g4", mus=("electro", 2), tono="intriga", hold=0.3,
     shots=[N(MG, 104.0), NA("a naranja", MG, 178.0), NA("a rojo", MG, 216.0)],
     sfx=[("w:a naranja", "tick", 0.3), ("w:a rojo", "tick", 0.35)],
     sb=dict(accion="Tres tramos de carretera, con el icono de gasolina cambiando de color", objetivo="El tiempo pasa sin aburrir"))
beat("", id="g5", dur=3.4, mus=("electro", 1),
     shots=[N(MG, 232.0, z=(1.0, 1.03))],
     sb=dict(accion="El sedán pierde fuerza en la carretera de la costa", sonido="El motor, sin voz", objetivo="Que se oiga el final"))
beat("Y si te quedas corto, el juego guarda una lista con las gasolineras que ya descubriste.", id="g5b", mus=("electro", 1), tono="calma", hold=0.2,
     shots=[N(MG, 184.1, z=(1.0, 1.0), freeze=2.6)], sb=dict(accion="El menú del juego: «Gas Stations», con la lista y el mapa", objetivo="Dato útil, visible"))
beat("Veintiocho minutos y casi treinta millas: la vuelta entera, y cinco más.", id="g6", mus=("electro", 1), tono="calma", hold=0.3,
     shots=[N(MG, 240.0, z=(1.0, 1.06))],
     sb=dict(accion="El sedán cruza un puente", objetivo="El primer dato"))
beat("¿Y en la práctica, molesta? En Kotaku cuentan que, en más de ciento treinta horas de juego, solo se quedaron sin gasolina una vez.", id="g6b",
     mus=("electro", 1), tono="calma", hold=0.4,
     shots=[Gx(None, "quote", q="En más de 130 horas de GTA 6, solo me quedé sin gasolina una vez.", who="KOTAKU · SIN CONTAR SUS PRUEBAS")],
     sfx=[(0.0, "whoosh", 0.3)], sb=dict(plano="Cita en un gráfico propio", objetivo="Contexto: no es un problema en la práctica"))
beat("Después repitió todo con un superauto: un Infernus del noventa y seis. Si va más rápido… ¿llega más lejos o menos?", id="g7",
     mus=("synthwave", 2), tono="intriga",
     shots=[N(MG, 296.0), NA("un Infernus", MG, 324.0, zoom=(0.27, 0.4, 1.6, 1.6), zoom_at=0.3), NA("Si va más rápido", MG, 304.0)],
     sb=dict(accion="El Infernus amarillo en la autopista; su nombre en pantalla", objetivo="La pregunta del duelo"))
beat("Llenarle el tanque costó veintisiete dólares. Solo tres más que al sedán.", id="g7b", mus=("synthwave", 1), tono="calma", hold=0.2,
     shots=[N(MG, 271.0), NA("Solo tres", MG, 276.0)], sb=dict(accion="El Infernus en la gasolinera; la manguera", objetivo="Dato y respiro antes de la respuesta"))
beat("Dieciocho minutos. Se vació diez minutos antes… pero recorrió casi lo mismo, porque iba mucho más rápido.", id="g8",
     mus=("synthwave", 2), tono="sorpresa", hold=0.3,
     shots=[N(MG, 336.0), Gx("pero recorrió", "marcador", title="UN TANQUE LLENO", names=("SEDÁN", "INFERNUS"), colors=(MAR, AMA),
                               acu=["28 minutos", "29,8 millas"], **{"def": ["18 minutos", "26,5 millas"]}, st=[0.3, 0.7, 0.5, 0.9])],
     sfx=[("w:pero recorrió", "whoosh", 0.35)],
     sb=dict(accion="El indicador naranja enorme; el marcador sedán contra Infernus", plano="Gráfico propio", objetivo="La respuesta, clara"))
beat("Pero había un detalle: ese Infernus era robado… y tenía un rastreador.", id="g9", mus=("tension", 1), tono="intriga", hold=0.2,
     shots=[N(MG, 404.0, z=(1.0, 1.06), freeze=1.8)],
     sb=dict(accion="El icono del rastreador", objetivo="El giro"))
beat("", id="g10", dur=3.6, mus=("none", 0), shots=[N(MG, 406.0, z=(1.0, 1.0))],
     sb=dict(accion="La imagen se vuelve blanco y negro: el auto se apaga", sonido="El motor muere"))
beat("Sin gasolina, a media carretera… y la policía, directo al auto.", id="g11", mus=("tension", 2), tono="animada", hold=0.3,
     shots=[N(MG, 414.0), NA("y la policía", MG, 422.0, z=(1.0, 1.08))],
     sb=dict(accion="Las patrullas rodean el Infernus abandonado", objetivo="Castigo cómico"))
beat("Moraleja: antes de robar un superauto, mira el tanque.", id="g12", mus=("tension", 1), tono="sorpresa", hold=0.6,
     shots=[N(MG, 428.0, z=(1.0, 1.06))], sfx=[("w:mira el tanque", "pop", 0.35)])

# ================================================================ 2 · SEIS ESTRELLAS, UNA BALA
beat("Segunda pregunta. Seis estrellas es el máximo nivel de búsqueda. ¿Se puede llegar ahí… disparando una sola bala?", id="i1",
     chapter=(2, "SEIS ESTRELLAS, UNA BALA"), mus=("mystery", 1), tono="intriga",
     shots=[N(IG, 8.0, z=(1.0, 1.08)), NA("disparando", IG, 41.8)],
     sb=dict(accion="Jason camina hacia el Taco Bomb", objetivo="La pregunta"))
beat("La teoría es de IGN: tu pareja, cuando la maneja el juego, pelea sola. Y, según ellos, no muere ni se queda sin balas.", id="i2",
     mus=("mystery", 1), tono="calma",
     shots=[N(IG, 66.0), NA("Y, según ellos", IG, 76.0)],
     sb=dict(accion="Lucía dispara dentro del restaurante", objetivo="La regla que se va a explotar"))
beat("Así que Jason dispara una vez. Una.", id="i3", mus=("mystery", 1), tono="animada", hold=0.4,
     shots=[N(IG, 50.0)], sfx=[("w:Una.", "pop", 0.3)])
beat("Y se esconde detrás de un refrigerador.", id="i4", mus=("none", 0), tono="sorpresa", hold=0.6,
     shots=[N(IG, 100.0, z=(1.0, 1.08))],
     sb=dict(accion="Jason agachado tras un refrigerador industrial, mientras Lucía pelea", sonido="Silencio cómico", objetivo="Comedia"))
beat("", id="i5", dur=4.0, mus=("tension", 2), shots=[N(IG, 92.0, z=(1.0, 1.04))],
     sb=dict(accion="Policías caídos en la entrada", sonido="El tiroteo"))
beat("Cuarenta y cinco minutos así. Lucía contra todo el que entra.", id="i6", mus=("tension", 2), tono="animada",
     shots=[N(IG, 112.0), NA("Lucía contra", IG, 130.0)],
     sb=dict(accion="Planos fijos del restaurante: la pelea sigue", objetivo="El absurdo de la espera"))
beat("Cinco estrellas. La sexta… nunca llegó.", id="i7", mus=("tension", 1), tono="intriga", hold=0.5,
     shots=[N(IG, 149.3, z=(1.0, 1.0))],
     sb=dict(accion="El nivel de búsqueda, de cerca", camara="Fijo", objetivo="El tropiezo"))
beat("Así que Jason sacó una granada.", id="i8", mus=("tension", 3), tono="sorpresa", hold=0.2,
     shots=[N(IG, 156.0), NA("una granada", IG, 160.0)],
     sb=dict(accion="La rueda de armas; la granada vuela", objetivo="La trampa"))
beat("Seis estrellas… con una sola bala. Y una granada.", id="i9", mus=("tension", 2), tono="sorpresa", hold=0.8,
     shots=[N(IG, 166.4, z=(1.0, 1.0))],
     sfx=[("w:Y una granada", "pop", 0.4)],
     sb=dict(accion="Las seis estrellas encendidas", objetivo="Remate"))

# ================================================================ 3 · EL CUERPO
beat("Tercera pregunta, la más oscura. En GTA 6, la policía no lo ve todo: solo llega si alguien la llama.", id="c1",
     chapter=(3, "EL CUERPO"), mus=("mystery", 1), tono="intriga",
     shots=[N(JM, 79.0), NA("solo llega", JM, 138.0)],
     sb=dict(accion="Jason baja un cuerpo de una camioneta junto a la carretera", objetivo="La regla"))
beat("Un jugador dejó cuerpos en cuatro lugares del mapa… y cronometró cuánto tardaban en llamar.", id="c2", mus=("mystery", 1), tono="calma", hold=0.2,
     shots=[Gx(None, "list", title="LOS 4 LUGARES", subt="Un cuerpo en cada uno",
               items=["Grayson, un pueblo", "Vice City", "Starfish Island", "Un pantano"], st=[0.4, 1.0, 1.6, 2.2])],
     sfx=[(0.0, "whoosh", 0.35)])
beat("Primero, un pueblo. Deja el cuerpo junto a la carretera… y vigila desde lejos, con binoculares.", id="c2b", mus=("mystery", 2), tono="intriga", hold=0.2,
     shots=[N(JM, 92.0), NA("y vigila", JM, 107.5)], sb=dict(accion="El cuerpo junto al asfalto; la vista de binoculares con el cronómetro", objetivo="El método"))
beat("Al minuto ya habían llamado. Y en menos de dos, llegó el sheriff.", id="c3",
     mus=("mystery", 2), tono="animada", hold=0.2,
     shots=[N(JM, 150.0), NA("Y en menos", JM, 187.0)],
     sb=dict(accion="El cuerpo junto al asfalto; por los binoculares, la camioneta del sheriff", objetivo="La referencia"))
beat("Así que lo llevó a un estacionamiento junto al lago. Los primeros en verlo… fueron los pájaros.", id="c4", mus=("storm", 1), tono="intriga", hold=0.3,
     shots=[N(JM, 255.0), NA("junto al lago", JM, 289.0), NA("Los primeros", JM, 291.2, z=(1.0, 1.1))],
     sb=dict(accion="El cuerpo en la tierra; un ave a su lado", objetivo="Humor negro"))
beat("Pasó gente. Y la policía estaba ahí mismo… arrestando a otro.", id="c5", mus=("storm", 1), tono="animada", hold=0.1,
     shots=[N(JM, 363.6), NA("Y la policía", JM, 431.0, z=(1.25, 1.27), f=(0.5, 0.0))])
beat("", id="c6", dur=3.9, mus=("none", 0),
     shots=[N(JM, 452.9, ga="orig", z=(1.12, 1.14), f=(0.5, 0.0),
              dlg=[(453.0, 456.7, "EL DETENIDO", "Es una vela aromática. También hago… ¿arena para gatos?")])],
     sb=dict(sonido="Solo el juego, traducido abajo", objetivo="Risa"))
beat("A los trece minutos, alguien por fin lo encuentra. Y no llama.", id="c7", mus=("storm", 1), tono="intriga", hold=0.3,
     shots=[N(JM, 478.0)], sb=dict(accion="El cronómetro del jugador: 13:44", objetivo="Escalada"))
beat("Casi veinte minutos: esta mujer pasa a su lado… y sigue caminando.", id="c8", mus=("storm", 1), tono="sorpresa", hold=0.3,
     shots=[N(JM, 532.0), NA("esta mujer", JM, 536.6)])
beat("Lo absurdo: la gente sí notaba que Jason la miraba desde lejos. El cuerpo, no.", id="c8b", mus=("storm", 1), tono="sorpresa", hold=0.3,
     shots=[N(JM, 586.0, z=(1.0, 1.05))], sb=dict(accion="Jason agachado en un porche, escondiéndose", objetivo="Humor"))
beat("Se hizo de noche. Le apuntó los faros de un auto, directo al cuerpo. Nada.", id="c8c", mus=("storm", 2), tono="intriga", hold=0.3,
     shots=[N(JM, 624.0), NA("Le apuntó", JM, 664.0), NA("Nada", JM, 672.0, z=(1.0, 1.06))],
     sb=dict(accion="El cronómetro a 34:01 y a 39:16; los faros sobre el cuerpo", objetivo="Escalada"))
beat("A los cuarenta y cinco minutos, tuvo que provocar a un vecino para que se acercara. Lo vio… y tampoco llamó.", id="c9",
     mus=("storm", 2), tono="intriga", hold=0.3,
     shots=[N(JM, 688.0), NA("tuvo que provocar", JM, 706.0), NA("Lo vio", JM, 726.0, z=(1.0, 1.06))],
     sb=dict(accion="El cronómetro a 42:27; un vecino discute con Jason; de pie junto al cuerpo, bajo los faros", objetivo="Escalada absurda"))
beat("Una hora. Nada.", id="c9b", mus=("storm", 1), tono="intriga", hold=0.4, shots=[N(JM, 784.0)], sfx=[("w:Nada", "heartbeat", 0.4)])
beat("Así que lo arrastró hasta la carretera.", id="c10", mus=("storm", 1), tono="intriga", hold=0.1, shots=[N(JM, 796.5)])
beat("", id="c11", dur=6.4, mus=("none", 0),
     shots=[N(JM, 815.6, ga="orig", dlg=[(816.0, 822.0, "RADIO DE LA POLICÍA", "Atención: reportan una agresión a un cadáver en Grayson.")])],
     sb=dict(sonido="Solo el juego: la radio", objetivo="Pago"))
beat("Una hora y cincuenta y dos segundos. Y ojo: no llamaron por el muerto. Llamaron porque alguien lo estaba moviendo.", id="c12",
     mus=("tension", 1), tono="sorpresa", hold=0.4,
     shots=[N(JM, 826.0, z=(1.0, 1.0)), NA("Y ojo", JM, 801.1)], sfx=[("w:moviendo", "impact", 0.35)],
     sb=dict(accion="El rótulo del jugador «1hr 52s – Police (FINALLY) Called»; Jason con el cuerpo al hombro", objetivo="El giro"))
beat("En Vice City lo dejó a plena vista: bajo un puente lleno de murales, junto a un camión.", id="c12b", mus=("electro", 1), tono="calma", hold=0.2,
     shots=[N(JM, 916.0), NA("junto a un camión", JM, 950.0)], sb=dict(accion="Calle bajo un puente con murales; un camión blanco", objetivo="Situar el contraste"))
beat("En Vice City, la historia cambia. Dos minutos y cincuenta segundos: alguien lo ve.", id="c13", mus=("electro", 1), tono="animada",
     shots=[N(JM, 1004.0), NA("Dos minutos", JM, 1018.5)])
beat("Y antes de los cinco minutos, la policía ya está ahí.", id="c14", mus=("electro", 1), tono="calma", hold=0.2, shots=[N(JM, 1055.0)])
beat("Después, la isla de los millonarios: Starfish Island. Un cuerpo en la reja de una mansión… y otro en plena calle.", id="c15",
     mus=("mystery", 1), tono="intriga",
     shots=[N(JM, 1256.4), NA("Un cuerpo", JM, 1261.0), NA("y otro", JM, 1290.5)])
beat("Quince minutos. Nadie.", id="c16", mus=("mystery", 1), tono="intriga", hold=0.5, shots=[N(JM, 1336.0)])
beat("La única llamada fue… por una explosión.", id="c17", mus=("none", 0), tono="sorpresa", hold=0.3,
     shots=[N(JM, 1359.0)], sb=dict(accion="Una explosión en la calle", objetivo="Ironía"))
beat("Y por último, un pantano, lejos de todo. A los treinta segundos, alguien ya estaba llamando.", id="c18", mus=("storm", 1), tono="animada",
     shots=[N(JM, 1445.0), NA("A los treinta", JM, 1476.0)])
beat("Y la policía llegó en unos dos minutos.", id="c19", mus=("storm", 1), tono="calma", hold=0.2, shots=[N(JM, 1499.0)])
beat("Resultado: el lugar más apartado fue de los más rápidos. Y en la isla de los millonarios… nadie se enteró.", id="c20",
     mus=("tension", 1), tono="sorpresa", hold=0.6,
     shots=[Gx(None, "list", title="¿CUÁNTO TARDÓ LA POLICÍA?", subt="Según el cronómetro del jugador",
               items=["Pueblo, junto a la carretera: menos de 2 min", "Pantano: unos 2 min", "Vice City: menos de 5 min",
                      ("Pueblo, junto al lago: 1 hora (y por otra razón)", ROJO), ("Starfish Island: más de 15 min, nadie", ROJO)],
               st=[0.3, 0.7, 1.1, 1.5, 1.9])],
     sfx=[(0.0, "whoosh", 0.35)])

# ================================================================ 4 · SALIR DEL MAPA
beat("Última pregunta: ¿qué pasa si intentas salir del mapa? Primer intento: en lancha, hacia el horizonte.", id="f1",
     chapter=(4, "SALIR DEL MAPA"), mus=("synthwave", 1), tono="intriga",
     shots=[N(FR, 6.0), NA("Primer intento", FR, 12.0)],
     sb=dict(accion="Una lancha en mar abierto", objetivo="La pregunta más grande"))
beat("Hasta se cruzó con una ballena.", id="f1b", mus=("synthwave", 1), tono="sorpresa", hold=0.1, shots=[N(FR, 21.0, z=(1.0, 1.0))])
beat("Hasta que el motor se dañó.", id="f2", mus=("synthwave", 1), tono="sorpresa", hold=0.2, shots=[N(FR, 36.4)])
beat("", id="f3", dur=4.0, mus=("none", 0), shots=[N(FR, 40.0)], sb=dict(accion="La lancha se hunde", sonido="El juego"))
beat("Nadó. Y no llegó muy lejos.", id="f4", mus=("none", 0), tono="calma", hold=0.4, shots=[N(FR, 48.5, freeze=3.3)])
beat("Segundo intento: un hidroavión. Esta vez, con paracaídas… o eso creía.", id="f5", mus=("synthwave", 2), tono="animada",
     shots=[N(FR, 58.0), NA("Esta vez", FR, 63.5, z=(1.0, 1.0))])
beat("Saltó.", id="f6", mus=("synthwave", 2), tono="animada", hold=0.0, min=2.6, shots=[N(FR, 86.0)])
beat("", id="f7", dur=3.2, mus=("none", 0), shots=[N(FR, 91.0, z=(1.0, 1.0))], sb=dict(accion="Cae sin paracaídas: WASTED"))
beat("Tercer intento: romper el juego. Pegado a una reja, sacas el teléfono… y la atraviesas.", id="f8", mus=("mystery", 1), tono="intriga",
     shots=[N(FR, 106.0), NA("y la atraviesas", FR, 120.0)])
beat("Hasta que, por fin, cayó por debajo del mundo.", id="f9", mus=("mystery", 2), tono="sorpresa", hold=0.6,
     shots=[N(FR, 139.0), NA("debajo del mundo", FR, 160.0)])
beat("Y el juego lo devolvió a la calle, como si nada.", id="f9b", mus=("mystery", 1), tono="calma", hold=0.3, shots=[N(FR, 172.0, freeze=3.3)])
beat("Último intento: un helicóptero, lo más alto posible. Esa línea roja es el techo del juego.", id="f10", mus=("tension", 1), tono="intriga",
     shots=[N(FR, 204.0), NA("Esa línea roja", FR, 221.0, z=(1.0, 1.0))])
beat("Y aquí, en medio del aire, el helicóptero se queda quieto. Hay una pared invisible.", id="f11", mus=("tension", 1), tono="intriga", hold=0.3,
     shots=[N(FR, 244.0, z=(1.0, 1.06))])
beat("Entonces saltó. Y el paracaídas… sí pasó la pared.", id="f12", mus=("tension", 2), tono="animada", hold=0.3,
     shots=[N(FR, 252.0), NA("Y el paracaídas", FR, 262.0)])
beat("Cayó al agua y siguió nadando.", id="f13", mus=("synthwave", 1), tono="calma", hold=0.2, shots=[N(FR, 297.0), NA("siguió", FR, 302.0)])
beat("Y en pleno récord… a Jason le da hambre.", id="f13b", mus=("synthwave", 1), tono="sorpresa", hold=0.3, shots=[N(FR, 340.6)])
beat("Mira el mapa: ya casi no queda azul.", id="f14", mus=("synthwave", 1), tono="intriga", hold=0.3,
     shots=[N(FR, 318.0, z=(1.0, 1.0)), NA("ya casi", FR, 346.5, z=(1.0, 1.0))])
beat("Y de pronto, su marcador ya no aparece. Está fuera del mapa.", id="f15", mus=("synthwave", 2), tono="sorpresa", hold=0.4,
     shots=[N(FR, 358.0, z=(1.0, 1.0)), NA("Está fuera", FR, 366.0)], sfx=[("w:fuera del mapa", "impact", 0.35)])
beat("", id="f16", dur=4.0, mus=("none", 0), shots=[N(FR, 396.5, z=(1.0, 1.0))], sb=dict(accion="La pantalla se pone roja; muere"))
beat("Escapar, sí se puede. Sobrevivir afuera… todavía no.", id="f17", mus=("none", 0), tono="calma", hold=0.8,
     shots=[Gx(None, "black", big="FUERA DEL MAPA", big_col=SAL)])

# ================================================================ CIERRE
beat("Cuatro preguntas tontas. Y cuatro respuestas que dicen mucho de cómo está hecho GTA 6.", id="e1", mus=("tropical", 1), tono="calma",
     shots=[N(MG, 340.0), NA("Y cuatro", IG, 121.0)])
beat("¿Qué experimento harías tú? Te leo en los comentarios.", id="e2", mus=("tropical", 1), tono="animada", hold=0.8,
     shots=[Gx(None, "subscribe")], sfx=[(0.1, "pop", 0.35)])
beat("", dur=20.0, mus=("tropical", 1), id="end",
     shots=[Gx(None, "end", title="SIGUIENTE EXPERIMENTO", sub="Más GTA 6, contado de otra forma")], trans="fade")

from videos.ll import music_fn as _ll_music   # mismo mezclador por tramos (lee la «mus» de cada beat de B)
def music_fn(total, beats_tl):
    import videos.ll as L
    old = L.B; L.B = B
    try: return _ll_music(total, beats_tl)
    finally: L.B = old

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "VIDEO_LARGO_11_GTA6_QUE_PASA_SI"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)
_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
_ST = lambda v: f"{_SCR}/sep/out/htdemucs/{v}/no_vocals.wav"
VIDEO = dict(id="qp", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="noche", credit=False,
             title="¿Qué pasa si…? Puse a prueba GTA 6 con 4 experimentos",
             format="Largo (16:9, 1920×1080, 30 fps) · partidas reales de GTA 6 con su sonido", music="tension", music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.26, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)],
                                   "animada": [(0.6, 0.4), (0.7, 0.4)]}),
             game_audio={MG: 0.0, IG: 0.0, JM: 0.0, FR: 0.0}, game_duck_db=-15.0, game_level=-16.0,
             game_audio_stems={MG: (_ST(MG), 6.0), IG: (_ST(IG), 6.0), JM: (_ST(JM), 6.0), FR: (_ST(FR), 6.0)},
             src_names={MG: "MotiveGTA · la gasolina", IG: "IGN · seis estrellas con una bala", JM: "jmwFILMS · cuerpos y policía",
                        FR: "Frosher · salir del mapa"},
             retencion={"Primeros 15 s": "Una mujer pasa junto a un cadáver y un helicóptero se queda clavado en el cielo; después, las cuatro preguntas con una imagen cada una.",
                        "Minuto 1": "La gasolina: el dato (24 $), el reloj de colores y la pregunta del duelo sedán contra Infernus.",
                        "Mitad": "Jason escondido detrás de un refrigerador 45 minutos; después, el cadáver que nadie reporta.",
                        "Final": "Cuatro intentos de salir del mapa, cada uno más loco, hasta que lo consigue… y muere.",
                        "Experiencia": "Cuatro experimentos reales, cronometrados, con un giro en cada uno."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

def thumbnail(c):
    """Cuatro experimentos en un mosaico 2×2 (fotogramas reales) y la pregunta en el centro."""
    from gfx import draw_text, rect
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo"); w2, h2 = Wt // 2, Ht // 2
    tiles = [("mini_cuerpo.png", (0.08, 0.05, 0.78, 0.75), "EL CUERPO"), ("mini_estrellas.png", (0.36, 0.0, 1.0, 0.64), "6 ESTRELLAS"),
             ("mini_gasolina.png", (0.12, 0.08, 0.92, 0.88), "SIN GASOLINA"), ("mini_heli.png", (0.36, 0.22, 1.0, 0.86), "FUERA DEL MAPA")]
    for i, (f, crop, lab) in enumerate(tiles):
        x, y = (i % 2) * w2, (i // 2) * h2
        R._bg(c, os.path.join(base, f), x, y, w2, h2, crop=crop)
        lx = x + 22 if i % 2 == 0 else x + w2 - 22 - 300; ly = y + 22 if i < 2 else y + h2 - 22 - 58
        if i == 1: ly = y + 186                        # debajo de las estrellas, para no taparlas
        rect(c, lx, ly, 300, 58, "#FFC72C", 1, r=10); draw_text(c, lab, lx + 150, ly + 45, "anton", 38, "#16181B", 1, align="center", tracking=2)
    rect(c, w2 - 4, 0, 8, Ht, "#16181B", 1); rect(c, 0, h2 - 4, Wt, 8, "#16181B", 1)
    rect(c, 170, h2 - 98, Wt - 340, 196, "#16181B", 0.94, r=22)
    draw_text(c, "¿QUÉ PASA SI…?", Wt / 2, h2 + 56, "anton", 150, "#F3F0E9", 1, align="center", tracking=3)
