"""VIDEO_LARGO_10 — Proyecto especial: «GTA 6 esconde a La Llorona… y algo mucho peor» (16:9). Solo GTA 6, partidas reales.

Experiencia: tres historias de terror escondidas en el juego, de la menos a la más perturbadora. Cada escalón cambia el tipo
de miedo: un fantasma que solo asusta (La Llorona), un juego con reglas y un cazador (la trampa de «Saw») y, al final, el
miedo de verdad: un señor muy amable que contesta el teléfono (los turistas desaparecidos y Alvan West). Primero se ve, luego
se explica. Las escenas suenan con su audio; cuando hablan los personajes, la narradora calla y la traducción aparece abajo.

Siembra y cosecha:
- El consejo del banco (historia 2) → se entiende en el WASTED.
- Las palabras exactas de Lucía por teléfono y las cadenas del tráiler (historia 3) → el desliz de Alvan: «encadenados».
- «¡Aquí adentro!»: la frase con la que Alvan la atrae es la misma con la que Lucía guía a Jason en la mina.

Partidas (créditos en la descripción y en el comentario fijado, nunca en pantalla):
- IGN, La Llorona (x2jygdevpBQ) y la trampa de Saw (nVkw6F1jPeg): llevan locutor; el sonido del juego sale de la pista sin
  voces (Demucs) y el original solo suena en los huecos sin locutor (comprobados con reconocimiento de voz).
- IGN, los turistas desaparecidos (9ghxq2sC1f0): sonido del juego limpio; recuadros, fotos insertadas y subtítulos de IGN
  quedan fuera con un encuadre por tramo (ll_windows.json, recortes a 4K).
- Testing Games (Ple3DDA24Tw) y RajmanGaming HD (q_3FF5FmfXo): Vice City de día y de noche.
Datos: IGN (guías en vídeo y texto), gta6.house y VGTimes (ver trabajo/IDEA_Y_STORYBOARD.md, sección 8).
"""
import os
import numpy as np
import audio
from videos import dc_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
LL, SW, AK, TG, RJ = "x2jygdevpBQ", "nVkw6F1jPeg", "9ghxq2sC1f0", "Ple3DDA24Tw", "q_3FF5FmfXo"
def N(v, t, dt=0.0, **k):
    """Plano exacto: ese segundo del original, al empezar el beat (+dt). Sin ajuste automático."""
    return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, "dt": dt, **k})
def NA(anchor, v, t, **k):
    """Plano exacto anclado a una palabra de la narración."""
    return S(anchor, f"x:{v}@{t}", **{"z": (1.0, 1.04), "nofit": True, **k})
def Gx(anchor, kind, **k): return S(anchor, f"g:{kind}", **k)
SAL = "#F3F0E9"; ROJO = "#E5484D"
PUNCH = dict(z=(1.13, 1.15), f=(0.5, 0.42))      # segundo encuadre en los diálogos: disimula el salto entre frases

# ================================================================ GANCHO (sin explicar nada)
beat("", id="o1", dur=14.2, mus=("none", 0),
     shots=[N(LL, 59.5, z=(1.0, 1.06)), N(LL, 63.0, dt=3.5, ga="orig", z=(1.0, 1.0)), N(LL, 72.4, dt=12.9, z=(1.0, 1.0))],
     sb=dict(accion="Un auto rojo detenido bajo un farol, en una niebla verde. Algo se levanta en la carretera, gatea sobre el cofre y llega al parabrisas",
             plano="General → subjetiva desde el asiento", camara="Fijo; la cámara del juego", sonido="Sin música ni voz: viento, motor, llanto y gritos de la partida",
             transicion="Corte seco a negro", objetivo="Ver antes de explicar: el susto, sin contexto"))
beat("", id="o1b", dur=0.8, mus=("none", 0), shots=[Gx(None, "black")], sfx=[(0.0, "wind", 0.45)])
beat("Los jugadores la llaman La Llorona.", id="o2", mus=("none", 0), tono="intriga", hold=0.7,
     shots=[Gx("La Llorona", "black", big="LA LLORONA", big_col=SAL)],
     sb=dict(plano="Negro y el nombre", sonido="Viento; ni música", objetivo="Nombrar lo que acabamos de ver"))
beat("Y no es, ni de lejos, lo más perturbador que esconde GTA 6.", id="o3", mus=("tension", 1), tono="intriga", hold=0.5,
     shots=[N(SW, 145.25, z=(1.1, 1.14)), NA("lo más perturbador", AK, 29.4, z=(1.0, 1.06)), NA("GTA 6", AK, 689.95, z=(1.0, 1.05))],
     sfx=[(0.0, "impact", 0.3), ("w:lo más perturbador", "impact", 0.3), ("w:GTA 6", "impact", 0.45)],
     sb=dict(accion="Tres destellos: un cazador camuflado con gafas que brillan, carteles de desaparecidos y la cara de un hombre de lentes",
             plano="Primeros planos", camara="Fijo", sonido="Un pulso grave entra; golpe en cada corte", transicion="Cortes secos",
             objetivo="Promesa concreta con imágenes que todavía no se entienden"))
beat("", id="o4", dur=3.4, mus=("tension", 1),
     shots=[Gx(None, "cover", kicker="ESCONDIDAS EN GTA 6", lines=["TRES HISTORIAS", "DE TERROR"], sub="de la menos a la más perturbadora")],
     sfx=[(0.05, "impact", 0.4)],
     sb=dict(plano="Portada", objetivo="El mapa del viaje: tres escalones"))

# ================================================================ PRELUDIO (contraste)
beat("Vice City, de día, es esto.", id="p1", pre=0.2, mus=("tropical", 2), tono="animada", hold=0.4, shots=[N(TG, 80.0)],
     sb=dict(accion="Centro de Vice City con sol", sonido="Música tropical", objetivo="El GTA que todos conocen"))
beat("Y de noche, esto.", id="p2", mus=("synthwave", 2), tono="animada", hold=0.5, shots=[N(RJ, 100.0, z=(1.25, 1.28), f=(0.45, 0.0))],
     sb=dict(accion="Carreras entre neones", sonido="Synthwave", transicion="Corte a ritmo"))
beat("Pero si manejas hacia el norte, lejos de las luces, el juego cambia de género.", id="p3", mus=("none", 0), tono="intriga", hold=0.4,
     shots=[N(LL, 21.45, z=(1.0, 1.08))],
     sb=dict(accion="Un auto solo en una carretera oscura, entre árboles", sonido="La música se corta en seco: solo el motor",
             objetivo="Entrar en el territorio del miedo"))

# ================================================================ 1 · LA LLORONA (fantasma: solo asusta)
beat("La Llorona es una leyenda latinoamericana: una mujer que vaga de noche, llorando por sus hijos. En GTA 6 nadie la nombra; el apodo se lo pusieron los jugadores.",
     id="h1a", chapter=(1, "LA LLORONA"), mus=("storm", 1), tono="calma",
     shots=[N(LL, 11.9, z=(1.0, 1.1)), NA("En GTA 6", LL, 37.3)],
     sb=dict(accion="Lucía de pie bajo un farol, en la niebla verde; después, el auto en la carretera", camara="Acercamiento lento",
             sonido="Música oscura sin batería, viento", objetivo="Contexto cultural sin clase de historia"))
beat("Para verla hay que ir a esta carretera del norte, sin compañía… y entre la una y las cuatro de la madrugada.",
     id="h1b", mus=("storm", 1), tono="calma", hold=0.6,
     shots=[N(LL, 18.45, z=(1.0, 1.0)),
            Gx("sin compañía", "list", title="LAS CONDICIONES", subt="Según las guías", cert="GUIAS",
               items=["Una carretera del norte", "Sin compañía", "Entre la 1 y las 4 de la madrugada"],
               cues=["sin compañía", "sin compañía", "entre la una"], cue_free=True)],
     sfx=[("w:sin compañía", "tick", 0.35), ("w:entre la una", "tick", 0.35)],
     sb=dict(accion="El mapa con la ruta y las tres condiciones", plano="Mapa + gráfico", objetivo="Las reglas, como en una leyenda"))
beat("Niebla verde, un farol… y nada más.", id="h1c", mus=("storm", 1), tono="intriga", hold=0.3,
     shots=[N(LL, 53.5, z=(1.0, 1.06))],
     sb=dict(accion="El auto entra en la niebla verde", objetivo="Tensión por anticipación"))
beat("Lo que viste al principio pasa aquí: algo gatea hacia el auto, sube al cofre… y se esfuma.", id="h1d", mus=("storm", 2), tono="intriga",
     shots=[N(LL, 74.4, z=(1.0, 1.16), freeze=2.85)],
     sb=dict(accion="El auto, solo en la niebla, junto a una señal amarilla", camara="Acercamiento lento que sigue sobre la imagen detenida",
             objetivo="Atar el gancho sin repetirlo"))
beat("Regla número uno de cualquier película de terror: no te bajes del auto.", id="h1e", mus=("storm", 1), tono="intriga", hold=0.2,
     sb=dict(sonido="Viento; la música casi desaparece", objetivo="Preparar el chiste"))
beat("Lucía se baja del auto.", id="h1f", mus=("none", 0), tono="sorpresa", hold=0.0, min=3.85,
     shots=[N(LL, 77.35, z=(1.0, 1.03))],
     sb=dict(accion="Lucía abre la puerta y baja", sonido="Silencio cómico", objetivo="Humor que alivia y a la vez sube la tensión"))
beat("", id="h1f2", dur=1.7, mus=("none", 0),
     shots=[N(LL, 81.2, ga="orig", z=(1.03, 1.04), dlg=[(81.9, 82.9, "LUCÍA", "¿Hola?")])])
beat("El juego hasta te deja llamarla. Y la respuesta llega… desde la radio del auto. Lucía cree que es una broma de mal gusto.",
     id="h1g", mus=("storm", 1), tono="intriga",
     shots=[N(LL, 82.9, card=True, card_zoom=(0.86, 0.86, 1.0, 0.985), zoom_at=0.7), NA("Y la respuesta", LL, 86.0, z=(1.0, 1.08))],
     sb=dict(accion="Lucía en la carretera; lupa sobre la indicación «CALL OUT»", plano="General + inserto", camara="Lupa suave",
             sonido="El llanto en la radio, por debajo de la voz", objetivo="Escalada: el fantasma responde"))
beat("", id="h1h", dur=9.8, mus=("none", 0),
     shots=[N(LL, 94.5, z=(1.0, 1.03)), N(LL, 96.4, dt=1.9, ga="orig", nocut=True, z=(1.0, 1.0))],
     sb=dict(accion="Lucía vuelve al auto… y la mujer aparece dentro", plano="General → primer plano", camara="La del juego",
             sonido="Original: llanto, risa en la radio y el alarido; nada de música", transicion="Negro breve", objetivo="El susto, sin explicación"))
beat("", id="h1h2", dur=0.7, mus=("none", 0), shots=[Gx(None, "black")])
beat("¿Y el premio? Que se sepa, ninguno. El auto queda intacto. Ella no te hace nada. Solo asusta.", id="h1i", mus=("storm", 1), tono="calma",
     shots=[N(LL, 104.9), NA("El auto queda", LL, 107.6)],
     sb=dict(accion="El auto en la niebla, intacto", objetivo="Remate con humor: cierre del escalón 1"))
beat("La siguiente historia no tiene fantasmas. Tiene a una persona. Y esa persona tiene reglas.", id="h1j", mus=("tension", 1), tono="intriga", hold=0.5,
     shots=[N(LL, 112.6, freeze=6.05, z=(1.0, 1.06))],
     sb=dict(accion="El auto arranca y se pierde en la oscuridad", sonido="Entra un pulso de tensión", objetivo="Puente: el miedo se vuelve humano"))

# ================================================================ 2 · EL JUEGO (reglas y un cazador)
beat("La segunda historia empieza con un consejo que parece absurdo: antes de ir, deposita todo tu efectivo en el banco.",
     id="h2a", chapter=(2, "EL JUEGO"), mus=("mystery", 1), tono="calma",
     shots=[N(SW, 49.1), NA("consejo", SW, 51.75, zoom=(0.5, 0.52, 1.3, 2.5), zoom_at=1.4, freeze=2.65)],
     sb=dict(accion="Jason en una tienda, frente al cajero: deposita 19 955 dólares", plano="Medio + pantalla del cajero", camara="Acercamiento al depósito",
             objetivo="Siembra: un consejo sin explicación"))
beat("Basta con pisar esta isla, también en el norte.", id="h2b", mus=("mystery", 1), tono="calma", hold=0.2,
     shots=[N(SW, 35.6), NA("también en el norte", SW, 38.1, freeze=2.5, z=(1.0, 1.0))],
     sb=dict(accion="Jason llega a Hyde Island; el mapa del condado del norte", objetivo="Situar la trampa"))
beat("Un pinchazo en el cuello…", id="h2b2", mus=("tension", 1), tono="intriga", hold=0.0, min=5.9,
     shots=[N(SW, 41.6, z=(1.0, 1.05))],
     sb=dict(accion="Jason se toca el cuello, mira el dardo y se tambalea", sonido="Se oye la partida en la pausa"))
beat("Y todo se apaga.", id="h2b3", mus=("none", 0), tono="intriga", hold=0.0, pause_mul=0.4, shots=[Gx("se apaga", "black")],
     sb=dict(sonido="La música se corta", plano="La imagen se va a negro con la palabra"))
beat("", id="h2c", dur=3.45, mus=("none", 0),
     shots=[N(SW, 56.0, z=(1.0, 1.0)), N(SW, 56.95, dt=0.95, ga="orig", z=(1.0, 1.02), dlg=[(57.0, 59.4, "UNA VOZ", "Arriba, dormilón.")])],
     sb=dict(accion="Una cámara de vigilancia: Jason en el piso de un contenedor rojo", sonido="Original: «Rise and shine»", objetivo="Desconcierto"))
beat("Jason despierta encerrado en un contenedor. Sin armas, sin medicinas… y con un collar con una bomba.", id="h2d", mus=("tension", 1), tono="intriga",
     shots=[N(SW, 59.5), NA("Sin armas", SW, 62.5), NA("y con un collar", SW, 65.9, zoom=(0.36, 0.42, 1.55, 2.2), zoom_at=0.2)],
     sb=dict(accion="Jason se levanta; un televisor al fondo; luz roja", plano="Medio → primer plano", camara="Lupa lenta",
             objetivo="Amenaza concreta"))
beat("", id="h2e", dur=5.65, mus=("none", 0),
     shots=[N(SW, 70.3, ga="orig", freeze=5.45, z=(1.1, 1.1), f=(0.5, 0.2),
              dlg=[(70.4, 72.1, "LA VOZ", "El juego empieza en diez."), (72.1, 73.5, "LA VOZ", "Diez… nueve…"), (73.5, 75.85, "LA VOZ", "Vive o muere. Tú eliges.")])],
     sb=dict(accion="Cuenta atrás; Jason camina hacia la puerta («Survive»)", sonido="Original: la voz del contenedor", objetivo="Reconocimiento cultural"))
beat("Si esa frase te suena, es de «El juego del miedo»: la saga de Saw. Afuera te espera un cazador… y su perro, Caesar.",
     id="h2f", mus=("tension", 2), tono="intriga",
     shots=[N(SW, 76.05, z=(1.1, 1.13), f=(0.5, 0.2))],
     sb=dict(accion="Jason corre por un campo de noche, entre reflectores", objetivo="Reglas del juego dentro del juego"))
beat("Por la isla hay luces que marcan dónde hay munición y adrenalina. Y lo mejor está arriba de unos contenedores: una escopeta.",
     id="h2g", mus=("tension", 2), tono="calma",
     shots=[N(SW, 93.6), NA("Y lo mejor", SW, 116.7)],
     sb=dict(accion="Luces en el bosque; arriba de los contenedores, una caja iluminada", objetivo="Estrategia: el espectador juega"))
beat("Primero hay que sacar del juego al perro. Lo siento, Caesar.", id="h2h", mus=("tension", 2), tono="sorpresa", hold=0.3,
     shots=[N(SW, 126.6), NA("Lo siento", SW, 134.0)],
     sb=dict(accion="Jason con la escopeta; el perro corre hacia él", objetivo="Humor negro breve"))
beat("El cazador va camuflado, y sus gafas brillan en la oscuridad.", id="h2i", mus=("tension", 3), tono="intriga",
     shots=[N(SW, 142.6, z=(1.0, 1.04)), NA("brillan", SW, 148.05, z=(1.3, 1.34), f=(1.0, 0.55))],
     sb=dict(accion="Bajo un reflector aparece el cazador, camuflado, con gafas verdes", plano="General / medio", objetivo="Pico de acción"))
beat("", id="h2j", dur=5.4, mus=("none", 0),
     shots=[N(SW, 151.2, z=(1.0, 1.0))],
     sb=dict(accion="Jason cae; la pantalla se tiñe de rojo: WASTED", sonido="Sin música: disparos y el golpe de la derrota", objetivo="Derrota honesta"))
beat("La primera vez, gana el cazador. Y si mueres aquí, pierdes todo el efectivo que llevabas encima. Para eso era el consejo del banco.",
     id="h2k", mus=("none", 0), tono="calma",
     shots=[N(SW, 156.6, freeze=1.7, z=(1.0, 1.08))],
     sb=dict(accion="WASTED, detenido", sonido="Silencio; solo la voz", objetivo="Cosecha del consejo del banco"))
beat("Segundo intento.", id="h2l", mus=("tension", 3), tono="animada", hold=0.0, min=14.0,
     shots=[N(SW, 158.8, ga="orig", z=(1.0, 1.03), dlg=[(162.6, 165.6, "", "¡Más te vale saber usarla!")])],
     sb=dict(accion="Revancha bajo el reflector: disparos sin parar", sonido="Original del combate", objetivo="Revancha"))
beat("", id="h2m", dur=6.0, mus=("tension", 3), shots=[N(SW, 172.8, z=(1.0, 1.0))],
     sb=dict(accion="El cazador cae; Jason se acerca", sonido="Partida + tensión"))
beat("Y el cazador deja su rifle de francotirador.", id="h2n", mus=("electro", 1), tono="animada", hold=1.6,
     shots=[N(SW, 178.8, freeze=0.5, zoom=(0.58, 0.55, 2.0, 1.2), zoom_at=0.5)],
     sb=dict(accion="Jason recoge el rifle: «Island Poacher FF-50 Sniper», detenido con lupa", plano="Medio + inserto", objetivo="Recompensa visible"))
beat("En el cobertizo de los botes está tu bolsa con tus cosas… y el premio: unos veinte mil dólares, a veces más.",
     id="h2o", mus=("electro", 1), tono="calma", cert="GUIA",
     shots=[N(SW, 190.4), NA("tu bolsa", SW, 193.0)],
     sb=dict(accion="El cobertizo de noche; la bolsa", objetivo="Cierre del escalón 2"))
beat("La salida es por agua. Hasta aquí, el peligro se notaba: un fantasma, un cazador camuflado.", id="h2p", mus=("synthwave", 1), tono="calma",
     shots=[N(SW, 200.3), NA("Hasta aquí", SW, 203.0, z=(1.0, 1.06))],
     sb=dict(accion="Huida en lancha, de noche", objetivo="Puente al escalón 3"))
beat("En la tercera historia, el peligro tiene cara de buena persona.", id="h2q", pre=0.4, mus=("none", 0), tono="intriga", hold=0.9,
     shots=[Gx(None, "black")],
     sb=dict(plano="Negro", sonido="Silencio; solo la voz", objetivo="Promesa del último escalón"))

# ================================================================ 3 · LOS DESAPARECIDOS (el miedo de verdad)
beat("En la oficina de un motel hay tres carteles. Turistas desaparecidos.", id="h3a", chapter=(3, "LOS DESAPARECIDOS"), cert="SPOILER",
     mus=("mystery", 1), tono="intriga",
     shots=[N(AK, 22.3), NA("Turistas", AK, 26.0, z=(1.0, 1.08))],
     sb=dict(accion="Lucía entra en la oficina del Starlet Motel; tres carteles «MISSING»", camara="Paneo leve",
             sonido="Misterio bajo; rótulo de spoilers", objetivo="Abrir el caso"))
beat("Lucía decide investigar. Sí, es Lucía: en esta partida, rubia.", id="h3b", mus=("mystery", 1), tono="sorpresa",
     shots=[N(AK, 14.6)],
     sb=dict(accion="Lucía camina por el motel", objetivo="Guiño para que nadie se confunda"))
beat("La pista la lleva a un almacén abandonado. Para entrar, hay que arrastrarse por debajo.", id="h3c", mus=("mystery", 2), tono="intriga",
     shots=[N(AK, 60.0), NA("Para entrar", AK, 78.75)],
     sb=dict(accion="Almacén cubierto de enredaderas; la entrada a ras del suelo", objetivo="Descenso"))
beat("Adentro hay un cuarto con un sillón, cabezas de maniquí… y fotos enmarcadas. Cada foto es una pista de dónde está uno de los turistas.",
     id="h3d", mus=("storm", 1), tono="intriga",
     shots=[N(AK, 95.0), NA("un cuarto", AK, 111.0), NA("y fotos", AK, 124.0, z=(1.0, 1.1)), NA("Cada foto", AK, 131.4, z=(1.0, 1.08)),
            NA("uno de los turistas", AK, 138.95, freeze=1.8, z=(1.0, 1.06))],
     sb=dict(accion="Luz roja, el cuarto, las fotos enmarcadas", plano="Medio / inserto", objetivo="La mecánica del caso, en una frase"))
beat("Primera foto: un deshuesadero.", id="h3e", pre=0.3, mus=("mystery", 1), tono="calma", hold=0.4,
     shots=[N(AK, 213.0)],
     sb=dict(accion="El deshuesadero de Port Gellhorn, con un auto rosa", objetivo="Primer hallazgo"))
beat("", id="h3f", dur=4.5, mus=("none", 0),
     shots=[N(AK, 225.6, z=(1.25, 1.29), f=(0.0, 0.3)), N(AK, 227.6, dt=1.95, z=(1.0, 1.04))], sfx=[(1.3, "impact", 0.25)],
     sb=dict(accion="Lucía abre la cajuela: un esqueleto", sonido="La partida; golpe grave al abrir"))
beat("Primer turista. Lucía lo reporta a una línea de denuncias.", id="h3g", mus=("mystery", 1), tono="calma",
     shots=[N(AK, 230.15), NA("una línea", AK, 234.6, z=(1.0, 1.02))])
beat("", id="h3h", dur=14.2, mus=("none", 0),
     shots=[N(AK, 237.3, z=(1.04, 1.05), dlg=[(237.5, 241.8, "LA LÍNEA", "Hola, bienvenido a la línea de denuncias de personas desaparecidas.")]),
            N(AK, 251.9, dt=4.6, **PUNCH,
              dlg=[(252.15, 255.85, "LUCÍA", "Sí… creo que encontré a uno de los turistas de los carteles."),
                   (255.95, 261.4, "LUCÍA", "Está en la cajuela de un auto viejo, en el deshuesadero junto al autocine.")])],
     sb=dict(accion="Lucía al teléfono, en el deshuesadero", sonido="Original: la grabación y el mensaje de Lucía", objetivo="Siembra: sus palabras exactas"))
beat("Segunda foto: un parque de tráileres abandonado. El segundo turista está debajo del piso.", id="h3i", mus=("storm", 1), tono="calma",
     shots=[N(AK, 284.0), NA("El segundo turista", AK, 0.0, end_at=311.3, z=(1.0, 1.0))],
     sb=dict(accion="Tráileres; Lucía levanta el piso", objetivo="Segundo hallazgo"))
beat("", id="h3i2", dur=3.3, mus=("none", 0),
     shots=[N(AK, 311.3, z=(1.0, 1.12), f=(0.62, 0.62))],
     sb=dict(accion="Bajo el piso: un esqueleto… y cadenas", camara="Se mantiene sobre las cadenas, sin comentario", sonido="Silencio",
             objetivo="Siembra: las cadenas a la vista"))
beat("", id="h3j", dur=4.4, mus=("none", 0),
     shots=[N(AK, 340.5, freeze=4.4, z=(1.0, 1.0),
              dlg=[(340.6, 343.9, "LUCÍA", "Hola, creo que encontré otra víctima. Esta…"), (343.95, 344.85, "LA LÍNEA", "¿Hola?")])],
     sb=dict(accion="Lucía deja otro mensaje… y alguien contesta", sonido="Original; se detiene en seco"))
beat("Esta vez, alguien contesta.", id="h3k", mus=("none", 0), tono="intriga", hold=0.2, sb=dict(objetivo="El personaje entra por la voz"))
beat("", id="h3l", dur=6.4 + 3.5 + 9.3, mus=("none", 0),
     shots=[N(AK, 344.97, z=(1.0, 1.0),
              dlg=[(345.2, 349.75, "LA LÍNEA", "Eh… hola. ¿Tú eres la que ha estado encontrando los cuerpos de los turistas desaparecidos?"),
                   (349.85, 351.2, "LUCÍA", "Sí.")]),
            N(AK, 355.9, dt=6.4, **PUNCH, dlg=[(356.0, 359.35, "LA LÍNEA", "Nadie había avanzado en este caso en veinte años.")]),
            N(AK, 361.1, dt=6.4 + 3.5, z=(1.0, 1.02),
              dlg=[(361.2, 366.25, "LUCÍA", "Encontré otro en el parque de tráileres abandonado, debajo del piso de un tráiler."),
                   (366.4, 368.0, "LA LÍNEA", "¡Extraordinario!"), (368.05, 370.35, "LA LÍNEA", "¿Cómo los encuentras a todos?")])],
     sb=dict(accion="La llamada, en tres fragmentos con encuadres distintos", sonido="Original, sin música", objetivo="Conocer a la voz"))
beat("Lucía le cuenta lo del almacén y las fotos.", id="h3m", mus=("none", 0), tono="calma", hold=0.2,
     shots=[N(AK, 370.4, z=(1.04, 1.06))])
beat("", id="h3n", dur=7.5, mus=("none", 0),
     shots=[N(AK, 379.5, **PUNCH,
              dlg=[(379.6, 383.2, "LA LÍNEA", "¿En serio? Vaya. Tendremos que investigarlo."),
                   (383.3, 386.9, "LA LÍNEA", "Y otra vez: muchísimas gracias por todo lo que has hecho.")])])
beat("Del otro lado hay un hombre amable. Muy amable.", id="h3o", mus=("storm", 1), tono="intriga", hold=0.4,
     shots=[N(AK, 387.0, freeze=1.75, z=(1.0, 1.1))],
     sb=dict(objetivo="Ironía: la primera sospecha, sin decirla"))
beat("Tercera foto: un árbol torcido junto a un lago. El último turista está en el fondo, dentro de un auto hundido.", id="h3p",
     mus=("mystery", 1), tono="calma",
     shots=[N(AK, 412.0), NA("El último turista", AK, 432.2, z=(1.0, 1.08))],
     sb=dict(accion="Lago, árbol, auto hundido con una calavera", objetivo="Tercer hallazgo"))
beat("Y ahora es él quien llama.", id="h3q", mus=("mystery", 1), tono="intriga", hold=0.0, min=3.3,
     shots=[N(AK, 0.0, end_at=447.3, z=(1.0, 1.0))],
     sb=dict(accion="Lucía sale del agua; suena el teléfono", objetivo="La relación se invierte"))
beat("", id="h3r", dur=10.4 + 4.1 + 3.5, mus=("none", 0),
     shots=[N(AK, 447.3, z=(1.0, 1.02),
              dlg=[(447.5, 448.85, "LUCÍA", "¿Hola?"), (449.4, 451.75, "LA LÍNEA", "Ah, hola. ¿Encontraste el último cuerpo?"),
                   (451.9, 452.6, "LUCÍA", "Sí."), (452.6, 453.5, "LA LÍNEA", "Maravilloso."),
                   (453.7, 457.6, "LA LÍNEA", "¿Puedes verme en el almacén abandonado de Port Gellhorn?")]),
            N(AK, 466.1, dt=10.4, **PUNCH, dlg=[(466.2, 470.2, "LA LÍNEA", "Hay evidencia de víctimas recientes.")]),
            N(AK, 476.4, dt=10.4 + 4.1, z=(1.0, 1.02), dlg=[(476.5, 479.8, "LA LÍNEA", "Gracias. Por favor, ven pronto.")])],
     sb=dict(accion="La tercera llamada, en tres fragmentos", sonido="Original, sin música"))
beat("Lucía vuelve al almacén. Sola. De noche.", id="h3s", pre=0.3, mus=("storm", 2), tono="intriga", hold=0.6,
     shots=[N(AK, 498.0, z=(1.0, 1.06))],
     sb=dict(accion="Regreso nocturno al almacén", objetivo="Peligro anunciado sin decirlo"))
beat("", id="h3t", dur=13.8, mus=("storm", 1),
     shots=[N(AK, 517.7, z=(1.0, 1.04),
              dlg=[(518.0, 523.3, "", "¿Hola? ¿Hay alguien ahí? ¿Eres tú?"), (525.8, 527.4, "", "Eh… sí. ¿Dónde estás?"),
                   (528.0, 531.4, "", "¡Aquí adentro!")])],
     sb=dict(sonido="Original: voces en la oscuridad", objetivo="Siembra: «¡Aquí adentro!»"))
beat("", id="h3u", dur=23.8, mus=("none", 0),
     shots=[N(AK, 536.6, nocut=True, z=(1.0, 1.03),
              dlg=[(537.4, 538.2, "LUCÍA", "¿Hola?"), (539.7, 541.4, "LUCÍA", "¿Tú eres… Alvan?"),
                   (542.5, 545.7, "ALVAN", "Alvan West. Y tú debes de ser… Lucía."), (546.9, 549.4, "ALVAN", "Qué gusto conocerte por fin."),
                   (550.6, 551.4, "LUCÍA", "Igualmente."), (552.3, 554.7, "LUCÍA", "Reconozco tu voz, de la línea."),
                   (554.9, 557.1, "ALVAN", "Ah, sí. La manejo desde hace años."), (557.7, 560.4, "LUCÍA", "Creí que la llevaba la policía.")])],
     sb=dict(accion="Lucía y Alvan se conocen; se dan la mano", plano="Medio / primer plano", sonido="Original", objetivo="Conocerlo"))
beat("Según él, a la policía el caso dejó de importarle hace décadas, desde que se fueron los periodistas.", id="h3v", mus=("none", 0),
     tono="calma", hold=0.0, min=8.5,
     shots=[N(AK, 560.4, ga_db=-14.0, z=(1.0, 1.04))],
     sb=dict(sonido="La voz tapa la frase con tacos del original"))
beat("", id="h3w", dur=26.0, mus=("none", 0),
     shots=[N(AK, 568.9, freeze=26.0, nocut=True, z=(1.0, 1.0),
              dlg=[(568.95, 573.5, "ALVAN", "Todos dicen que fue una tragedia… pero, de algún modo, yo fui el único al que le importó."),
                   (574.7, 575.4, "LUCÍA", "Ya."),
                   (576.4, 582.1, "LUCÍA", "Bueno, solo vine a ayudar. Dijiste que tenías algo… sobre otra víctima."),
                   (582.2, 584.1, "ALVAN", "Sí, hay otra."),
                   (584.2, 591.2, "ALVAN", "En cuanto llamaste para decir que habías encontrado a la última, encadenada así… ahí lo supe."),
                   (591.3, 595.5, "LUCÍA", "¿Cómo sabías que estaban encadenados?")])],
     sb=dict(accion="La conversación; Lucía se da cuenta", plano="Primer plano", camara="Congelado breve sobre su pregunta",
             sonido="Original, y silencio al congelar", objetivo="La revelación, dentro del juego"))
beat("", id="h3w2", dur=1.4, mus=("none", 0), sfx=[(0.0, "impact", 0.4)])
beat("Rebobinemos. Por teléfono, Lucía dijo «en la cajuela de un auto viejo», «debajo del piso de un tráiler»… y en la última llamada, solo «sí». Nunca dijo «encadenados». Y las cadenas estaban ahí. Eso solo podía saberlo quien los encadenó.",
     id="h3x", mus=("tension", 1), tono="intriga", hold=0.6,
     shots=[Gx(None, "list", title="LO QUE LUCÍA DIJO POR TELÉFONO", subt="Sus palabras exactas",
               items=["«En la cajuela de un auto viejo»", "«Debajo del piso de un tráiler»", "«Sí»", ("Nunca dijo «encadenados»", ROJO)],
               cues=["en la cajuela", "debajo del piso", "y en la última", "Nunca dijo"]),
            NA("Y las cadenas", AK, 312.3, replay=True, card=True, card_zoom=(0.38, 0.42, 0.78, 0.92), zoom_at=0.35, freeze=0.3),
            NA("Eso solo podía", AK, 594.85, replay=True, freeze=0.0, z=(1.12, 1.3), f=(0.5, 0.45))],
     sfx=[(0.0, "whoosh", 0.4), ("w:en la cajuela", "tick", 0.3), ("w:debajo del piso", "tick", 0.3), ("w:y en la última", "tick", 0.3),
          ("w:Nunca dijo", "stamp", 0.45), ("w:encadenó", "impact", 0.45)],
     sb=dict(accion="Las frases de Lucía como pruebas; las cadenas del tráiler con lupa; la cara del momento del desliz",
             plano="Gráfico + inserto", camara="Lupa sobre las cadenas", sonido="Tic de reloj, pulso grave",
             objetivo="Cosecha: el espectador comprueba la prueba"))
beat("", id="h3y", dur=3.4 + 3.2 + 6.3, mus=("storm", 1),
     shots=[N(AK, 595.4, nocut=True, z=(1.0, 1.03), dlg=[(595.5, 598.6, "ALVAN", "Mira el candado de allá al fondo.")]),
            N(AK, 600.0, dt=3.4, nocut=True, z=(1.0, 1.05)),
            N(AK, 612.7, dt=3.4 + 3.2, z=(1.0, 1.06), dlg=[(612.75, 615.0, "LUCÍA", "¿Qu… qué demonios es esto?")])],
     sb=dict(accion="Alvan la distrae; Lucía abre un casillero y encuentra una foto enmarcada", sonido="Original; música oscura muy baja",
             objetivo="Calma tensa antes del golpe"))
beat("", id="h3z", dur=3.2 + 10.6 + 4.4, mus=("none", 0),
     shots=[N(AK, 619.0, z=(1.0, 1.0), dlg=[]),
            N(AK, 629.6, dt=3.2, z=(1.0, 1.02), dlg=[(630.4, 633.8, "ALVAN", "No pudiste alejarte de mí."), (636.4, 639.8, "ALVAN", "No pudiste resistirte.")]),
            N(AK, 652.8, dt=3.2 + 10.6, z=(1.0, 1.03), dlg=[(652.9, 655.4, "ALVAN", "¡Arriba!")])],
     sb=dict(accion="El ataque y el arrastre", sonido="Original, sin música", objetivo="Terror puro, sin narradora"))
beat("", id="h3aa", dur=18.7, mus=("none", 0),
     shots=[N(AK, 670.8, z=(1.0, 1.0),
              dlg=[(671.0, 674.6, "ALVAN", "Solo toma un minuto."), (675.0, 679.6, "ALVAN", "¿Sabes? Toda tu vida te he estado esperando."),
                   (679.8, 681.2, "ALVAN", "¡Mírame!"), (681.3, 688.6, "ALVAN", "Desde antes de que nacieras.")])],
     sb=dict(accion="La cara de Alvan, en subjetiva", plano="Primer plano subjetivo", sonido="Original", transicion="Negro con latido",
             objetivo="El momento más perturbador del vídeo"))
beat("", id="h3ab", dur=2.6, mus=("none", 0), shots=[Gx(None, "black")], sfx=[(0.2, "heartbeat", 0.5)])
beat("Mientras tanto, Jason recibe un mensaje desde el teléfono de Lucía.", id="h3ac", mus=("tension", 1), tono="intriga",
     shots=[N(AK, 726.0, nocut=True, z=(1.13, 1.16), f=(0.5, 0.0))],
     sb=dict(accion="Jason mira el teléfono", objetivo="Segunda pista: el espectador ya sabe mirar"))
beat("Fíjate en la firma: el mensaje anterior de Lucía no tiene firma. Este sí. Y Jason contesta: «Eh… ¿okey? Voy para allá».",
     id="h3ad", mus=("tension", 1), tono="intriga",
     shots=[N(AK, 735.6, freeze=0.0, z=(1.0, 1.0), clean=True,
              ring=[(0.405, 0.595, 0.5, 0.675, 0.5), (0.3, 0.0, 0.64, 0.3, 2.0)])],
     sb=dict(accion="El chat: el mensaje nuevo termina en «Lucia.»; el anterior, no", plano="Inserto", camara="Aros sobre la firma y el mensaje anterior"))
beat("El objetivo del mapa cambia: investigar la mina abandonada y encontrar a tu pareja. Ahora, la persona desaparecida es ella.",
     id="h3ae", mus=("tension", 2), tono="intriga",
     shots=[N(AK, 741.2), NA("investigar la mina", AK, 748.6, freeze=4.1, z=(1.0, 1.0))],
     sb=dict(accion="El atardecer; el objetivo en el mapa", objetivo="Se invierten los papeles"))
beat("", id="h3af", dur=5.0 + 4.2 + 9.8, mus=("storm", 2),
     shots=[N(AK, 790.0, z=(1.0, 1.05)),
            N(AK, 814.3, dt=5.0, z=(1.0, 1.02), dlg=[(814.4, 818.4, "JASON", "¡Lou! ¡Lucía!")]),
            N(AK, 846.6, dt=5.0 + 4.2, z=(1.0, 1.03),
              dlg=[(846.9, 849.0, "LUCÍA", "¿Jay? ¡Jay!"), (850.4, 852.6, "LUCÍA", "¡Aquí adentro!"), (853.0, 856.2, "LUCÍA", "¡Jay! ¡Jay, aquí adentro!")])],
     sb=dict(accion="La mina con luz verde; Jason la llama; ella responde", sonido="Original + música oscura",
             objetivo="Cosecha: «¡Aquí adentro!», ahora en boca de Lucía"))
beat("Encadenada. Pero viva.", id="h3ag", pre=0.2, mus=("none", 0), tono="calma", hold=1.0,
     shots=[N(AK, 864.0, z=(1.0, 1.08))],
     sb=dict(accion="Lucía encadenada", sonido="Silencio", objetivo="Cosecha de las cadenas"))
beat("Alvan se esconde en los túneles. Primero, solo se oye su voz.", id="h3ah", mus=("tension", 3), tono="intriga", hold=0.0, min=5.2,
     shots=[N(AK, 0.0, end_at=1012.3, ga_db=-14.0, z=(1.0, 1.04))])
beat("", id="h3ai", dur=18.7, mus=("tension", 2),
     shots=[N(AK, 1012.3, z=(1.0, 1.04),
              dlg=[(1012.4, 1016.6, "ALVAN", "¡No! ¡Tú, de entre todos, lo entiendes!"),
                   (1017.0, 1022.4, "ALVAN", "¡Te diste cuenta! ¡No dejaste que me olvidaran!"),
                   (1022.9, 1026.6, "ALVAN", "¿Esto es lo que quieres? ¿Me quieres a mí?")])],
     sb=dict(accion="Túneles con luces verdes; la voz de Alvan; el disparo", sonido="Original + tensión", objetivo="Clímax de acción"))
beat("", id="h3aj", dur=9.2, mus=("seventies", 1),
     shots=[N(AK, 1081.4, z=(1.0, 1.03),
              dlg=[(1081.7, 1084.5, "JASON", "Vamos a que tomes un poco de aire. Por aquí."),
                   (1085.5, 1088.2, "JASON", "¿Me vas a contar cómo terminaste aquí?"), (1088.7, 1090.5, "LUCÍA", "Larga historia.")])],
     sb=dict(accion="Salen de la mina", sonido="Música cálida, baja", objetivo="Alivio con humor"))
beat("Y vaya si lo es.", id="h3ak", mus=("seventies", 1), tono="sorpresa", hold=0.8,
     shots=[N(AK, 1090.6, z=(1.0, 1.04))])
beat("Todo esto pasa si Lucía entra sola al almacén. En esta otra partida, entra con Jason… y la noche termina distinto.",
     id="h3al", mus=("seventies", 1), tono="calma",
     shots=[N(AK, 1094.25, freeze=2.5), NA("En esta otra partida", AK, 1147.6), NA("y la noche", AK, 1258.8, z=(1.0, 1.0))],
     sb=dict(accion="La salida de la mina; el mismo encuentro con otra Lucía; Jason llega", objetivo="El otro final"))
beat("", id="h3am", dur=8.6 + 5.6 + 5.6, mus=("seventies", 1),
     shots=[S(None, f"x:{AK}@0", cont=True, z=(1.0, 1.0), dlg=[(1261.0, 1265.7, "JASON", "Oye, sí, soy yo. ¿Estás bien?"), (1266.4, 1267.05, "LUCÍA", "Sí.")]),
            N(AK, 1274.0, dt=8.6, **PUNCH, dlg=[(1274.8, 1276.0, "JASON", "Está muerto."), (1277.9, 1279.4, "LUCÍA", "Gracias a Dios.")]),
            N(AK, 1284.9, dt=8.6 + 5.6, z=(1.0, 1.02),
              dlg=[(1285.2, 1288.4, "LUCÍA", "¿Entonces todo este tiempo… era solo él?"), (1288.6, 1290.4, "JASON", "Sí, eso parece.")])],
     sb=dict(accion="Jason la ayuda a levantarse", sonido="Original + música cálida"))
beat("Y en pantalla aparece una opción: tomarse de la mano.", id="h3an", mus=("seventies", 1), tono="calma", hold=1.0,
     shots=[N(AK, 1290.5, ga="off", freeze=1.4, card=True, card_zoom=(0.835, 0.885, 0.995, 0.995), zoom_at=1.0)],
     sb=dict(accion="La indicación «HOLD HANDS»", plano="Inserto", objetivo="Recompensa emocional real"))

# ================================================================ EPÍLOGO
beat("Tres historias. Un fantasma que solo quiere asustarte. Un juego con reglas. Y un señor muy amable que contesta el teléfono.",
     id="ep1", pre=0.3, mus=("tropical", 1), tono="calma",
     shots=[N(TG, 219.6)],
     sb=dict(accion="Vice City de día", sonido="Tropical suave: vuelta al principio", objetivo="Resumen en tres imágenes"))
beat("Al final, lo que más miedo da en GTA 6 no está en la niebla. Está en la gente. Y lo único que te salva… también.",
     id="ep2", mus=("tropical", 1), tono="calma", hold=0.6,
     shots=[N(RJ, 419.1, z=(1.25, 1.28), f=(0.45, 0.0)), NA("Y lo único", TG, 236.0)],
     sb=dict(accion="Vice City de noche; después, de día", objetivo="La idea final nace de lo visto"))
beat("¿Cuál de las tres te dio más miedo? Te leo en los comentarios.", id="cta", mus=("tropical", 1), tono="animada", hold=0.8,
     shots=[Gx(None, "subscribe")], sfx=[(0.1, "pop", 0.35)],
     sb=dict(plano="Gráfico", objetivo="Conversación"))
beat("", dur=20.0, mus=("tropical", 1), id="end",
     shots=[Gx(None, "end", title="SIGUIENTE HISTORIA", sub="Más GTA 6, contado de otra forma")], trans="fade")

def music_fn(total, beats_tl):
    """Música por tramos: crossfade de 1,2 s entre estilos; «none» es silencio, y entrar o salir de él es un corte casi seco
    (0,25 s), para que los silencios caigan justo en el plano que los motiva."""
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
        y = audio.compose(sg["style"], e0 - a0, energy=en, seed=7100 + 23 * i, key_shift=0)
        L = len(y); s = int(a0 * audio.SR)
        fi = int((xf if prev_mus else (dry if i else 0.05)) * audio.SR); fi = min(fi, L)
        y[:fi] *= np.linspace(0, 1, fi)[:, None] ** 1.2
        fo = int((xf if next_mus else (dry if i + 1 < len(segs) else 2.5)) * audio.SR); fo = min(fo, L)
        y[L - fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
        e = min(n, s + L); out[s:e] += y[: e - s]
    return out / (np.abs(out).max() + 1e-9) * 0.8

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "VIDEO_LARGO_10_GTA6_LA_LLORONA_Y_ALGO_PEOR"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)
_SCR = "/tmp/claude-0/-home-user-Claude-ia/2692e1fb-2c8d-5e01-9751-d8741cc42ebb/scratchpad"
VIDEO = dict(id="ll", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="noche", credit=False,
             title="GTA 6 esconde a La Llorona… y algo mucho peor",
             format="Largo (16:9, 1920×1080, 30 fps) · partidas reales de GTA 6 con su sonido", music="storm", music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.26, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             game_audio={LL: 0.0, SW: 0.0, AK: 0.0, TG: -6.0, RJ: -6.0}, game_duck_db=-15.0, game_level=-16.0,
             # barra de progreso roja de la guía de IGN pegada arriba (segundos del original, fila inferior en el intermedio)
             topband={AK: [(14.5, 32.0, 17), (59.5, 66.8, 10), (94.5, 101.0, 25), (111.0, 141.0, 11), (200.5, 224.5, 25),
                           (283.5, 304.0, 33), (411.0, 431.5, 25), (519.9, 536.5, 67), (748.5, 753.0, 1), (785.5, 798.5, 25),
                           (845.5, 857.0, 25), (1147.5, 1153.0, 67)]},
             # subtítulos del juego en inglés que asoman abajo (fila superior del texto en el intermedio; medidos con subband.py)
             botband={AK: [(242.1, 246.4, 1063), (252.3, 256.9, 1013), (348.3, 351.9, 1062), (361.2, 368.1, 1063), (375.7, 378.9, 1067),
                           (544.1, 546.0, 1064), (618.6, 620.0, 1052), (725.3, 731.0, 972), (746.0, 748.5, 1004), (853.6, 857.0, 1070),
                           (867.8, 868.7, 1064), (1008.3, 1009.0, 1067)]},
             game_audio_stems={LL: (f"{_SCR}/sep/out/htdemucs/llo/no_vocals.wav", 16.0), SW: (f"{_SCR}/sep/out/htdemucs/saw/no_vocals.wav", 14.0)},
             src_names={LL: "IGN · La Llorona", SW: "IGN · la trampa de Saw", AK: "IGN · los turistas desaparecidos",
                        TG: "Testing Games · Vice City de día", RJ: "RajmanGaming HD · Vice City de noche"},
             retencion={"Primeros 15 s": "Sin una palabra: un auto detenido en la niebla verde y algo que gatea sobre el cofre. Después, el nombre y la promesa: no es lo peor.",
                        "Minuto 1": "Ya estamos en la carretera de La Llorona, con sus reglas y un chiste («Lucía se baja del auto») antes del susto.",
                        "Mitad": "La trampa de Saw: el consejo del banco queda sin explicar hasta el WASTED; después, revancha y premio.",
                        "Final": "Los turistas desaparecidos: tres llamadas, un hombre amable y una sola palabra que lo delata. Terror, rescate y la mano de Jason.",
                        "Experiencia": "Tres escalones de miedo con escenas reales y su sonido, no una lista de curiosidades."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

def thumbnail(c):
    """La Llorona sobre el cofre (fotograma real) + «Y ALGO PEOR»: la promesa del vídeo sin revelar la tercera historia."""
    import skia
    from gfx import draw_text, rect
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo")
    R._bg(c, os.path.join(base, "miniatura_fondo.png"), 0, 0, Wt, Ht)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 300)], [skia.Color(8, 9, 11, 240), skia.Color(8, 9, 11, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 300, Wt, 300), g)
    rect(c, 40, 36, 300, 64, "#FFC72C", 1, r=12); draw_text(c, "GTA 6", 190, 86, "anton", 50, "#16181B", 1, align="center", tracking=4)
    draw_text(c, "LA LLORONA…", 52, Ht - 150, "anton", 92, "#F3F0E9", 1, tracking=2)
    draw_text(c, "Y ALGO PEOR", 52, Ht - 44, "anton", 118, "#FFC72C", 1, tracking=3)
