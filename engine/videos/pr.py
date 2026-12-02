"""VIDEO_LARGO_9 — «¿Se puede escapar en el prólogo de GTA 6? Lo probamos todo» (16:9). Solo GTA 6. Experimento.

Experiencia: un experimento con una pregunta («¿se puede escapar?») y varias partidas reales que van cambiando la respuesta:
atrapada, escapando a pie (escena extra en la entrevista), en coche y en moto de agua (diálogo especial). Mitad del vídeo: aviso
de spoiler y la revelación que da sentido a todo: Lucía dejó a su bebé en la cafetería. Cierre: por qué, hagas lo que hagas, el
prólogo acaba igual. Título y miniatura sin spoilers.

Partidas reales:
- GTA Series, «GTA 6 - Prologue [Full Walkthrough - PS5 4K]» (sin comentarista): la rama en la que Lucía escapa un rato
  («So you're saying you ran?»), el paquete de tinta y la captura; sonido del juego. Se recorta el logo y los subtítulos.
- Testing Games, «GTA 6 - Gameplay of the First 40 Minutes on PS5 | 4K» (sin comentarista): la rama en la que la atrapan enseguida.
- IGN, «The GTA 6 prologue changes based on your decisions» y «Rockstar made a special cutscene for gamers who tried to escape
  by jet ski in GTA 6» (vídeos verticales): solo la franja de partida, sin sus rótulos ni subtítulos.
Datos de las ramas: IGN (escapar en coche → sigues al volante y el coche queda inservible; moto de agua → diálogo alternativo).
"""
import os
import numpy as np
import audio
from videos import dc_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
Z, N, G, J = "Zh6VrJuW_i8", "Noj01-ScLv8", "OgHePn5Kfls", "Iy1N9vfQlOM"
def X(v, t, **k): return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.05), **k})
def XA(anchor, v, t, **k): return S(anchor, f"x:{v}@{t}", **{"z": (1.0, 1.05), **k})
def C(anchor, q, who): return S(anchor, "g:quote", q=q, who=who)
ZIN = dict(z=(1.0, 1.2))

# ================================================================ APERTURA
beat("Esta es la primera huida de GTA 6. Lucía acaba de atracar una tienda… y la policía va detrás.", pre=0.2, id="o01",
     mus=("electro", 2), tono="sorpresa", hold=1.0,
     shots=[X(Z, 742.0)], sfx=[(0.0, "riser", 0.3)],
     sb=dict(accion="Lucía corre por los muelles con la bolsa del dinero", sonido="Sirenas y pasos del juego", camara="Seguimiento por detrás",
             objetivo="Gancho: acción real desde el primer fotograma"))
beat("Casi todo el mundo la juega igual: huye unos segundos… y la atrapan. Pero hay jugadores que consiguieron escapar. Y el juego cambia.",
     id="o02", mus=("electro", 2),
     shots=[X(N, 344.0), XA("Pero hay jugadores", Z, 755.0), XA("Y el juego cambia", G, 22.4)], sfx=[("w:cambia", "impact", 0.4)])
beat("Hoy jugamos el prólogo de todas las formas posibles: atrapada, escapando a pie, en coche… y en moto de agua. Para descubrir qué cambia… y por qué, hagas lo que hagas, acaba igual.",
     id="o03", mus=("electro", 1), tono="animada",
     shots=[X(J, 6.7), S("Para descubrir", "g:cover", kicker="EXPERIMENTO", lines=["¿SE PUEDE ESCAPAR", "EN EL PRÓLOGO?"], sub="GTA 6 · el primer golpe de Lucía")],
     sfx=[("w:Para descubrir", "stamp", 0.45)],
     sb=dict(objetivo="Promesa: varias partidas, una pregunta y una respuesta inesperada al final"))

# ================================================================ 1. DOS AÑOS ANTES
beat("Pero antes de la huida, el juego te lleva atrás. Vice City, dos años antes.", id="c1a", chapter=(1, "DOS AÑOS ANTES"), mus=("mystery", 1),
     tono="calma", hold=0.6,
     shots=[X(Z, 19.6)], sfx=[],
     sb=dict(plano="El rótulo del propio juego: «Vice City, two years ago»", transicion="Salto en el tiempo"))
beat("Así se conocen Jason y Lucía. Él intenta llevarse un coche… y aparece ella, furiosa: «¿Qué haces con el coche de mi madre?».",
     id="c1b", mus=("mystery", 1),
     shots=[X(Z, 31.2, gamma=1.9), XA("y aparece ella", Z, 39.6, gamma=1.6)], sfx=[])
beat("Pero llega la policía.", id="c1b2", mus=("mystery", 1), tono="intriga", hold=0.6,
     shots=[X(Z, 45.2, gamma=1.3)], sfx=[("w:policía", "whoosh", 0.3)])
beat("Y Lucía le confiesa a Jason en voz baja: «En realidad no es mi coche. Lo robé… para mi madre». Y le pide: «Sígueme la corriente».",
     id="c1b3", mus=("mystery", 1), tono="sorpresa",
     shots=[X(Z, 60.4), XA("Y le pide", Z, 69.6)], sfx=[],
     sb=dict(plano="Los dos con las manos en alto, ante el coche patrulla", objetivo="Humor: el primer giro de su historia"))
beat("Al policía le cuenta otra historia: «Sí, es mi novio. Es un coche nuevo, y estábamos discutiendo quién manejaba. Él quería, pero maneja peor que mi abuela… y eso que tiene cataratas».",
     id="c1c", mus=("mystery", 1), tono="sorpresa", hold=0.6,
     shots=[X(Z, 78.0), XA("Él quería", Z, 91.0)], sfx=[("w:cataratas", "pop", 0.35)])
beat("El policía la insulta. Mala idea.", id="c1c2", mus=("mystery", 2), tono="sorpresa", hold=1.2,
     shots=[X(Z, 99.0), XA("Mala idea", Z, 111.4)], sfx=[("w:Mala idea", "impact", 0.4)],
     sb=dict(sonido="En la pausa se oye la pelea", objetivo="Sorpresa: Lucía no es de las que se callan"))
beat("Y se escapan juntos… manejando ella, claro.", id="c1d", mus=("tropical", 1), tono="sorpresa",
     shots=[X(Z, 115.6), XA("manejando ella", Z, 121.2)], sfx=[])
beat("Escondidos en el coche, Jason le pregunta: «¿De verdad lo robaste para tu madre?». «Sueña con ser agente inmobiliaria. Para triunfar en eso, hay que aparentar». Y él, como buen profesional: «Pues cámbiale las placas antes de dárselo».",
     id="c1d2", mus=("tropical", 1),
     shots=[X(Z, 141.0), XA("«Sueña con", Z, 147.4), XA("Y él", Z, 154.0)], sfx=[])
beat("Él se ofrece a irse para que ella pueda irse a la cama. «¿A la cama? ¿Me tomas el pelo?». Y por fin, él se presenta: «Soy Jason».",
     id="c1d3", mus=("tropical", 1), tono="animada",
     shots=[X(Z, 162.0), XA("«¿A la cama", Z, 166.4), XA("Y por fin", Z, 170.4)], sfx=[])
beat("Tiempo después, ya viven juntos. «Todavía no me creo que me juntara con un ladrón de coches», bromea ella. Pero sabe que Jason anda en algo peor: vuelve a casa «con un fajo de billetes». Ella quiere entrar: «Llévame, sé disparar». Y Jason, muy serio: «Esta vida no es para ti. No es para nadie».",
     id="c1e", mus=("tropical", 1),
     shots=[X(Z, 196.6), XA("Pero sabe", Z, 207.0), XA("Ella quiere", Z, 219.4), XA("Y Jason", Z, 225.8)], sfx=[])
beat("Le promete una buena cena, ir de compras… y pensar «un plan que no sea una estupidez». Pero ella no quiere esperar: «Pues lo haré por mi cuenta». «No, no lo harás».",
     id="c1e2", mus=("mystery", 1), tono="intriga",
     shots=[X(Z, 229.6), XA("Pero ella", Z, 238.6)], sfx=[],
     sb=dict(objetivo="Plantar la decisión que la lleva a la cárcel"))
beat("Y entonces, una llamada.", id="c1f", pre=0.8, mus=("mystery", 1), tono="intriga", hold=3.4,
     shots=[X(Z, 249.0)], sfx=[],
     sb=dict(sonido="Se oye la grabación: «This is a free call from Lucia Caminos, an inmate at the Hamlet Correctional Facility»",
             objetivo="Primer giro: Lucía en la cárcel"))
beat("«Llamada gratuita de Lucía Caminos, reclusa del Centro Penitenciario de Hamlet».", id="c1g", mus=("mystery", 1), tono="calma",
     shots=[X(Z, 262.0)], sfx=[("w:Hamlet", "stamp", 0.4)])
beat("Lo hizo por su cuenta.", id="c1h", pre=0.3, mus=("mystery", 1), tono="intriga", hold=0.8,
     shots=[X(Z, 274.0)], sfx=[("w:cuenta", "stamp", 0.35)])

# ================================================================ 2. LA ENTREVISTA
beat("Ahora sí, el prólogo. Lucía lleva unos nueve meses encerrada. Se pasa el día mirando por la ventana. «Puedes mirar ahí fuera todo el día, chica», le dice otra presa. «No va a cambiar nada».",
     id="c2a0", chapter=(2, "LA ENTREVISTA"), mus=("mystery", 1), tono="calma",
     shots=[X(Z, 399.0), XA("Se pasa el día", Z, 403.6), XA("«Puedes mirar", Z, 406.4)], sfx=[])
beat("Y circula un rumor: al consejero de antes lo han despedido. Ahora le toca una nueva, apellidada Gates.",
     id="c2a1", mus=("mystery", 1),
     shots=[X(Z, 474.6), XA("Ahora le toca", Z, 480.0)], sfx=[])
beat("Otra presa se informa: «Stephanie Gates. Diez años en el puesto. Muy estricta». Y le da un consejo: «Cuéntale solo lo necesario… y no te hagas la graciosa».",
     id="c2a2", mus=("mystery", 1),
     shots=[X(Z, 533.0), XA("Y le da un consejo", Z, 562.0)], sfx=[])
beat("Ya en el despacho, Gates le pregunta si sabe por qué está ahí. «Mala suerte, supongo». No: es por una oferta. Libertad vigilada, con pulsera electrónica… para dejar camas libres.",
     id="c2a3", mus=("mystery", 1), tono="sorpresa",
     shots=[X(Z, 588.0), XA("«Mala suerte", Z, 599.4), XA("es por una oferta", Z, 614.0)], sfx=[])
beat("Solo tiene que explicar cómo terminó en la cárcel. «Tuve un mal día», dice. «Mi vida se estaba desmoronando… y vi una señal».",
     id="c2b", mus=("mystery", 2), tono="calma",
     shots=[X(Z, 628.0), XA("«Tuve un mal día»", Z, 638.0), XA("y vi una señal", Z, 650.0)], sfx=[])
beat("Nueve meses antes, en una cafetería. Lucía solo pide agua con hielo… y la camarera le pide que pague la cuenta.",
     id="c2c", mus=("mystery", 1), tono="calma",
     shots=[X(Z, 343.0), XA("Lucía solo pide", Z, 359.6), XA("y la camarera", Z, 379.0)], sfx=[],
     sb=dict(plano="El rótulo del juego: «Nine months ago»", transicion="Salto atrás en el tiempo", objetivo="Entender la «señal»"))
beat("Y al otro lado de la calle, la señal. Literalmente: un cartel que promete «dinero ya».", id="c2c2", mus=("electro", 1), tono="sorpresa", hold=0.6,
     shots=[X(Z, 370.6, **ZIN)], sfx=[("w:dinero ya", "stamp", 0.4)],
     sb=dict(plano="La tienda de cambio de cheques vista desde la cafetería", camara="Acercamiento al cartel", objetivo="Pequeña revelación"))
beat("Lo que viene después, lo juegas tú.", id="c2c3", mus=("electro", 1), tono="intriga",
     shots=[X(Z, 668.0)], sfx=[])
beat("«¡Esto es un atraco!».", id="c2d", mus=("electro", 2), tono="sorpresa", hold=1.4, amb=0.35,
     shots=[X(Z, 676.0)], sfx=[("w:atraco", "impact", 0.45)],
     sb=dict(sonido="Tras la frase, el atraco suena de fondo", objetivo="Entrar en la acción"))
beat("El juego te enseña a atracar sobre la marcha: amenazar al cajero, apuntar… «No quiero hacer daño a nadie», grita Lucía. «Solo necesito dinero, rápido». Bolsa del dinero… y sirenas.",
     id="c2e", mus=("electro", 2), hold=0.8, amb=0.6,
     shots=[X(Z, 693.4), XA("«No quiero", Z, 698.0), XA("Bolsa del dinero", Z, 710.0), XA("y sirenas", Z, 724.0)], sfx=[("w:sirenas", "whoosh", 0.35)],
     sb=dict(plano="Las propias indicaciones del juego en pantalla", objetivo="El jugador se convierte en Lucía"))

# ================================================================ 3. PARTIDA 1: ATRAPADA
beat("Primera partida: la de casi todos. Lucía sale corriendo… pero la policía está demasiado cerca.",
     id="c3a", chapter=(3, "PARTIDA 1 · ATRAPADA"), mus=("electro", 2),
     shots=[X(N, 331.0), XA("pero la policía", N, 352.0)], sfx=[])
beat("Unos segundos después, se acabó.", id="c3b", mus=("electro", 2), tono="intriga", hold=2.0,
     shots=[X(N, 362.0)], sfx=[("w:se acabó", "stamp", 0.4)],
     sb=dict(sonido="El final de la persecución, con el sonido del juego"))
beat("Y el juego salta directamente al final del prólogo. Sin escenas extra. Recuerda ese final: volveremos a él.", id="c3c", mus=("mystery", 1),
     tono="calma",
     shots=[X(N, 377.0)], sfx=[])

# ================================================================ 4. PARTIDA 2: ESCAPAR A PIE
beat("Segunda partida. Esta vez, Lucía consigue despistarlos.", id="c4a", chapter=(4, "PARTIDA 2 · ESCAPAR A PIE"), mus=("electro", 2),
     shots=[X(Z, 752.0), XA("consigue despistarlos", Z, 764.0)], sfx=[])
beat("Y aquí pasa algo que mucha gente no ha visto: el juego vuelve a la entrevista. Y la consejera pregunta…", id="c4b", mus=("mystery", 1),
     tono="intriga", hold=4.0,
     shots=[X(Z, 770.0), XA("el juego vuelve", Z, 789.0)], sfx=[],
     sb=dict(sonido="Se oye a Stephanie: «So you're saying you ran?»", objetivo="Primer descubrimiento: una escena que solo existe si escapas"))
beat("«¿Así que saliste huyendo?». «Sí, salí huyendo». «¿Qué se te pasó por la cabeza?». «Fue instinto. Malos instintos». Esta escena solo existe cuando escapas.",
     id="c4c", mus=("mystery", 1), tono="sorpresa",
     shots=[X(Z, 797.6), XA("«Fue instinto", Z, 811.0), XA("Esta escena", Z, 816.0)], sfx=[])
beat("En otra variante, la consejera lee el informe: «Aquí dice que te escapaste». Y de nuevo, acción.", id="c4d", mus=("electro", 1),
     shots=[X(G, 13.2), XA("«Aquí dice", G, 16.3), XA("Y de nuevo", Z, 834.0)], sfx=[])
beat("Pero la bolsa del dinero tiene una sorpresa.", id="c4e", mus=("electro", 2), tono="intriga", hold=2.0,
     shots=[X(Z, 846.0)], sfx=[],
     sb=dict(sonido="Lucía: «Shit, it's beeping», con el pitido de la bolsa"))
beat("Empieza a pitar. Es un paquete de tinta de seguridad. Y cuando explota, todo se tiñe de rojo… y ya no hay forma de esconderse.",
     id="c4f", mus=("electro", 3), tono="sorpresa",
     shots=[X(Z, 852.0), XA("Y cuando explota", Z, 866.0), XA("y ya no hay", Z, 878.0)], sfx=[("w:explota", "impact", 0.5)])

beat("Si te está gustando el experimento, dale like y suscríbete a Sal y Asfalto. Que todavía faltan dos formas de escapar… y el final.",
     id="cta", cta=True, mus=("electro", 1), tono="animada",
     shots=[X(Z, 888.0), S("dale like", "g:subscribe")], sfx=[("w:dale like", "ding", 0.45), ("w:suscríbete", "pop", 0.45)])

# ================================================================ 5. PARTIDAS 3 Y 4: COCHE Y MOTO DE AGUA
beat("¿Y si te escapas en coche? El juego lo recuerda: al volver a la acción, sigues al volante. Pero la tinta explota igual… y el coche queda inservible.",
     id="c5a", chapter=(5, "PARTIDAS 3 Y 4 · COCHE Y MOTO DE AGUA"), mus=("electro", 2),
     shots=[X(G, 18.0), XA("al volver a la acción", G, 30.3), XA("Pero la tinta", G, 34.4)], sfx=[("w:explota", "impact", 0.4)])
beat("Y luego está la opción más Vice City de todas: huir en moto de agua.", id="c5b", mus=("tropical", 2), tono="animada",
     shots=[X(J, 0.1), XA("huir en moto", J, 3.8)], sfx=[("w:moto de agua", "whoosh", 0.4)])
beat("Rockstar lo vio venir. Si lo haces, la consejera no da crédito: «¿Ibas en una qué?». «En una moto de agua». Y Lucía se justifica: «Es Vice City: todo el mundo tiene una».",
     id="c5c", mus=("tropical", 1), tono="sorpresa",
     shots=[X(J, 13.6), XA("«¿Ibas en una qué?»", J, 23.4), XA("Y Lucía se justifica", J, 28.3)], sfx=[("w:todo el mundo", "ding", 0.4)],
     sb=dict(objetivo="Recompensa a mitad: el detalle más divertido del experimento"))
beat("Resultado del experimento. Si te atrapan, pasas directamente a la siguiente escena. Si escapas a pie, hay entrevista extra. Si huyes en coche, vuelves al volante. Y en moto de agua, diálogo especial. Cuatro escapes distintos… y un mismo final: la tinta.",
     id="c5d", mus=("electro", 1), tono="animada",
     shots=[S(None, "g:list", title="EL EXPERIMENTO", subt="Cuatro huidas",
              items=["Atrapada → escena siguiente", "A pie → «¿Saliste huyendo?»", "En coche → otra vez al volante", "Moto de agua → «Es Vice City»"],
              cues=["Si te atrapan", "Si escapas", "Si huyes", "Y en moto"]),
            XA("Cuatro escapes", N, 340.0)], sfx=[("w:la tinta", "stamp", 0.4)],
     sb=dict(plano="Tabla de resultados", objetivo="Recompensa: la respuesta del experimento antes del giro final"))

# ================================================================ 6. LO QUE DEJÓ ATRÁS (spoiler)
beat("A partir de aquí te contamos el final del prólogo: zona de spoilers. Si todavía no lo has jugado, este es el momento de pausar.",
     id="c6a", chapter=(6, "LO QUE DEJÓ ATRÁS"), mus=("mystery", 1), tono="calma",
     shots=[S(None, "g:cover", kicker="AVISO", lines=["SPOILERS", "DEL PRÓLOGO"], sub="a partir de aquí, el final")], sfx=[("w:zona de spoilers", "stamp", 0.45)])
beat("Hagas lo que hagas, Lucía acaba en el suelo, rodeada de policías.", id="c6b", mus=("mystery", 1),
     shots=[X(Z, 906.0), XA("rodeada", Z, 936.0)], sfx=[])
beat("Y cuando recupera el conocimiento, solo repite una cosa: que se dejó algo en la cafetería.", id="c6c", mus=("mystery", 2), tono="intriga", hold=1.0,
     shots=[X(Z, 944.0), XA("solo repite", Z, 952.0)], sfx=[])
beat("«Señora, ¿qué hay en la cafetería?».", id="c6c2", mus=("mystery", 2), tono="intriga", hold=0.8,
     shots=[X(Z, 963.6)], sfx=[])
beat("La policía va a buscarlo.", id="c6d", pre=0.8, mus=("mystery", 2), tono="intriga", hold=0.6,
     shots=[X(N, 399.0)], sfx=[])
beat("Era su bebé.", id="c6e", pre=0.8, mus=("tension", 2), tono="sorpresa", hold=2.4,
     shots=[X(N, 406.4, **ZIN)], sfx=[("w:bebé", "impact", 0.45)],
     sb=dict(sonido="Silencio antes; después se oye «We have the baby»", camara="Acercamiento lento", objetivo="La revelación que cambia todo"))
beat("Lucía había salido de la cafetería diciendo que volvía en dos minutos… y entró a atracar una tienda.", id="c6f", mus=("tension", 1), tono="calma",
     shots=[X(Z, 655.0), XA("y entró a atracar", N, 300.0)], sfx=[])
beat("Ahí cambia el sentido de toda la persecución que acabas de jugar. No solo escapabas de la policía. Te alejabas… de tu hijo.", id="c6g", mus=("tension", 1),
     tono="calma",
     shots=[X(N, 414.0), XA("No solo escapabas", Z, 896.0)], sfx=[])

# ================================================================ 7. THOMAS
beat("En la entrevista, Lucía lo da todo por perdido: «No tengo ninguna esperanza, ¿verdad?». Y Gates le contesta con una sinceridad brutal: «Cariño, no sabes cuántas camas necesitamos liberar».",
     id="c6h", mus=("mystery", 1), tono="calma",
     shots=[X(Z, 985.9), XA("Y Gates", Z, 991.4)], sfx=[],
     sb=dict(objetivo="Humor negro: la salida de Lucía depende de las camas libres"))
beat("De vuelta en la entrevista, Lucía solo quiere saber una cosa: «¿Eso significa que recupero a Thomas?».", id="c7a", chapter=(7, "THOMAS"),
     mus=("mystery", 1), tono="calma",
     shots=[X(N, 432.0), XA("«¿Eso significa", Z, 998.4)], sfx=[])
beat("«La custodia de tu hijo es otro asunto», le responde. «No creo que consigas visitas enseguida. Pero una casa, un trabajo… son pasos en la buena dirección».",
     id="c7b", mus=("mystery", 1), hold=0.6,
     shots=[X(Z, 1004.6), XA("«No creo", Z, 1010.6)], sfx=[])
beat("Y en su formulario aparece un nombre: la dirección del padre. Jason Duval. «Tiene antecedentes», le advierte la consejera.", id="c7c",
     mus=("mystery", 2), tono="intriga",
     shots=[X(Z, 1018.0), XA("Jason Duval", Z, 1026.0)], sfx=[("w:Jason Duval", "ding", 0.4)])
beat("Y Lucía lo defiende: «Esto ha sido una llamada de atención para los dos. Ha cambiado. Se acabaron las estupideces».", id="c7d", mus=("mystery", 1), tono="calma", hold=1.2,
     shots=[X(Z, 1038.0), XA("Ha cambiado", Z, 1046.0)], sfx=[])

# ================================================================ 8. LA RESPUESTA
beat("Entonces, ¿se puede escapar en el prólogo de GTA 6? Sí… durante un rato. Puedes despistar a la policía, huir en coche, incluso en moto de agua… y el juego te lo reconoce con escenas distintas.",
     id="c8a", chapter=(8, "LA RESPUESTA"), mus=("tension", 1), tono="animada",
     shots=[X(N, 304.0), XA("Puedes despistar", Z, 759.4), XA("huir en coche", N, 320.0), XA("y el juego te lo reconoce", J, 18.4)], sfx=[])
beat("Pero la bolsa de tinta está ahí por algo: la historia necesita que Lucía acabe en la cárcel. Porque todo GTA 6 empieza ahí.",
     id="c8b", mus=("tension", 2),
     shots=[X(Z, 916.0), XA("Porque todo GTA 6", Z, 340.0)], sfx=[])
beat("En el prólogo puedes elegir cómo huyes. Lo que no puedes elegir… es lo que dejaste atrás.", id="c8c", pre=0.6, mus=("tension", 1), tono="calma",
     hold=1.4, shots=[X(N, 458.0, **ZIN)], sfx=[],
     sb=dict(objetivo="Frase final que resume el experimento y la historia"))
beat("¿Y tú? ¿Lograste escapar? Cuéntalo en los comentarios… y suscríbete a Sal y Asfalto para más historias de GTA 6.",
     id="r01", mus=("tension", 1), hold=0.8, tono="animada",
     shots=[C(None, "¿Te atraparon o escapaste en el prólogo?", "CUÉNTALO EN LOS COMENTARIOS"), S("y suscríbete", "g:subscribe")],
     sfx=[("w:suscríbete", "pop", 0.45)])
beat("", dur=20.0, mus=("tension", 1), id="end", shots=[S(None, "g:end")], trans="fade")

# planos cuyo segundo es intocable: en la pausa suena la frase del juego (la llamada, «So you're saying you ran?», el pitido de la tinta, el bebé)
FIXED = {("c1c2", 1), ("c1f", 0), ("c3b", 0), ("c4b", 1), ("c4e", 0), ("c6c2", 0), ("c6e", 0)}
# segundos de inicio recalculados con la duración real de la narración (sin solapes ni saltos atrás; ver tools/pack_long.py)
SHOT_T = {}
def _apply_shot_t():
    import re as _re
    ids = {b["id"]: b for b in B}
    for (bid, k), T in SHOT_T.items():
        sh = ids[bid]["shots"][k]; sh["src"] = _re.sub(r"@[0-9.]+$", f"@{T}", sh["src"])
_apply_shot_t()

def music_fn(total, beats_tl):
    segs = []
    for b, bd in zip(B, beats_tl):
        st, lv = b.get("mus", ("tension", 1))
        if segs and segs[-1]["style"] == st: segs[-1]["en"].append((bd["start"] - segs[-1]["t0"], lv))
        else: segs.append(dict(style=st, t0=bd["start"], en=[(0.0, lv)]))
    n = int(total * audio.SR); out = np.zeros((n, 2)); xf = 1.2
    for i, sg in enumerate(segs):
        t1 = segs[i + 1]["t0"] if i + 1 < len(segs) else total
        a0 = max(0.0, sg["t0"] - (xf / 2 if i else 0)); dur = (t1 - a0) + (xf / 2 if i + 1 < len(segs) else 0)
        en = [(max(0.0, tt + (sg["t0"] - a0)), lv) for tt, lv in sg["en"]]
        y = audio.compose(sg["style"], dur, energy=en, seed=9500 + 17 * i, key_shift=0)
        L = len(y); s = int(a0 * audio.SR)
        fi = int((xf if i else 0.05) * audio.SR); y[:fi] *= np.linspace(0, 1, fi)[:, None] ** 1.2
        fo = int(xf * audio.SR)
        if i + 1 < len(segs) and L > fo: y[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
        e = min(n, s + L); out[s:e] += y[: e - s]
    return out / (np.abs(out).max() + 1e-9) * 0.8

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "VIDEO_LARGO_9_GTA6_EL_PROLOGO"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)
VIDEO = dict(id="pr", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="neon", credit=False,
             title="¿Se puede escapar en el prólogo de GTA 6? Lo probamos todo",
             format="Largo (16:9, 1920×1080, 30 fps) · partidas reales con su sonido", music="electro", music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.26, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)],
                            tonos={"calma": [(0.45, 0.5), (0.5, 0.45)], "intriga": [(0.5, 0.45), (0.55, 0.42)], "sorpresa": [(0.7, 0.4), (0.8, 0.38)]}),
             mask={Z: (1.12, 1.15, 0.0)}, mask_keep=True, game_audio={Z: -2.0, N: -2.0}, game_duck_db=-15.0,
             src_names={Z: "GTA Series · prólogo (escapa)", N: "Testing Games · primeros 40 minutos (atrapada)", G: "IGN · versiones del prólogo", J: "IGN · moto de agua"},
             retencion={"Primeros 15 s": "Huida real con sirenas; «hay jugadores que consiguieron escapar… y el juego cambia»; promesa del experimento.",
                        "Minuto 1": "Salto a «dos años antes»: cómo se conocen Jason y Lucía, con humor y el sonido de la escena.",
                        "Mitad": "Las partidas 1 y 2 (atrapada / escena extra / paquete de tinta), la llamada a la acción y la moto de agua como recompensa.",
                        "Final": "Aviso de spoiler y la revelación del bebé; Thomas y Jason Duval; respuesta a la pregunta y frase de cierre.",
                        "Experiencia": "Un experimento con varias partidas reales y una historia con giro, no una lista de datos."},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

def thumbnail(c):
    """Fotograma real de la huida + «¿SE PUEDE ESCAPAR?» (sin spoilers)."""
    import skia
    from gfx import draw_text, rect
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo")
    R._bg(c, os.path.join(base, "miniatura_fondo.png"), 0, 0, Wt, Ht)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 330)], [skia.Color(6, 8, 16, 245), skia.Color(6, 8, 16, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 330, Wt, 330), g)
    rect(c, 40, 36, 430, 64, "#13A8A0", 1, r=12); draw_text(c, "EL PRÓLOGO DE GTA 6", 255, 84, "anton", 42, "#FFFFFF", 1, align="center", tracking=2)
    draw_text(c, "¿SE PUEDE", Wt / 2, Ht - 140, "anton", 108, "#FFFFFF", 1, align="center", tracking=2)
    draw_text(c, "ESCAPAR?", Wt / 2, Ht - 40, "anton", 100, "#FFC72C", 1, align="center", tracking=4)
