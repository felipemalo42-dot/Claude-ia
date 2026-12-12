"""SHORT_PROMOCIONAL_01 — «La Oficina Oval escondida bajo una isla de GTA 6» (9:16). Concepto: escena con giro (curiosidad).

Lleva al vídeo largo «El caso Russo» (VIDEO_LARGO_12) contando UNA escena del caso como microhistoria, sin resolverla:
- gancho (0–4 s): Lucía, con los pies sobre el escritorio y el teléfono rojo: «Habla el presidente. Necesito un martini
  sucio, ya.» Suena la frase original del juego, con la traducción en pantalla;
- desarrollo: no es la presidenta ni la Casa Blanca, es una Oficina Oval de imitación bajo una islita. Cómo se llega: la
  puerta con grafitis, el teclado de seis cifras (no se dice el código), el túnel a oscuras y la luz;
- giro: al fondo, una grabadora que lo grabó todo. Suena la llamada de Lucía en la cinta… y después habla el presidente
  asesinado en 1965, al que le recuerdan cuatro números y un protocolo;
- puente: «¿Adónde llevan esos números?». Se resuelve en el vídeo completo (Vídeo relacionado).
No cuenta el resto del caso: ni los otros dos códigos ni el tanque, el documento secreto, la espiral o el final.

Material:
- recortes verticales 4K del recorrido del búnker (GN3y7scpMYw, 127,5–228,9 s);
- una foto fija del tablero de recortes del juego, con el titular en español «¡ASESINAN AL PRESIDENTE…!»;
- gráficos propios.
Sonido:
- frases del juego con su audio original en los dos momentos sin narrador (h1 y t2);
- en el resto, el juego sin voces (Demucs);
- música «mystery», efectos de teclado, luz y cinta.
"""
from videos import ds_render as R
from videos.rp import S, Vc, Gx, GN, ROOT, LONG, music, video
from videos import rp

EX = dict(exag=0.55, cfg=0.42)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

# Frase de Lucía. En el escritorio, 179,2–183,5; el plano entra en 179,62, después del «Yeah». En la cinta, 207,6–211,9.
DLG_MESA = [(179.75, 183.5, "LUCÍA", "Habla el presidente. Necesito un martini sucio, ya.")]
DLG_CINTA = [(207.6, 211.9, "LA CINTA", "Sí, habla el presidente. Necesito un martini sucio, ya.")]
Z = dict(z=(1.22, 1.28), fy=0.3)   # ampliación que deja fuera los subtítulos en inglés incrustados abajo

# ---------------------------------------------------------------- gancho
beat(id="h1", dur=3.75, hold=0.0,
     shots=[Vc(179.87, 0.42, ga="orig", dlg=DLG_MESA, nocap=True, **Z),
            Vc(183.0, 0.52, dt=3.13, ga="orig", dlg=DLG_MESA, z=(1.22, 1.23), fy=0.3)],
     sb=dict(accion="Lucía, con gafas amarillas y los pies sobre el escritorio, habla por el teléfono rojo; la cámara pasa junto al globo",
             sonido="Su frase original + traducción en pantalla", objetivo="Gancho: alguien que juega a ser presidenta"))
beat("Ella no es la presidenta. Y esto no es la Casa Blanca.", id="h2", tono="intriga", pre=0.05, hold=0.05,
     shots=[Vc(0, 0.52, cont=True, z=(1.23, 1.3), fy=0.3),
            Vc(164.2, 0.56, anchor="Y esto", z=(1.08, 1.16), fy=0.4, gamma=0.85)],
     sfx=[("w:Casa Blanca", "hit", 0.22)],
     sb=dict(accion="Lucía sigue al teléfono; corte a una sala a oscuras con el sello presidencial en el suelo", objetivo="Primer giro: no es lo que parece"))
beat("Es una Oficina Oval escondida bajo tierra, en una islita de GTA 6.", id="h3", tono="intriga", hold=0.1,
     shots=[Vc(168.1, 0.62, z=(1.05, 1.14)), Vc(127.55, 0.5, anchor="en una islita", z=(1.1, 1.22))],
     sfx=[("w:islita", "pin", 0.3)],
     sb=dict(accion="El escritorio presidencial desde arriba; el mapa del juego con la marca en una islita", objetivo="Qué es y dónde está"))
# ---------------------------------------------------------------- desarrollo: el camino
beat("Para entrar: una puerta con grafitis, un teclado de seis cifras… y un túnel a oscuras. Hasta que Lucía enciende la luz.", id="d1",
     tono="intriga", hold=0.0,
     shots=[Vc(131.95, 0.48, z=(1.0, 1.1), gamma=0.85),
            # el teclado antes de que aparezcan cifras en su pantalla (desde 140,6 s): el código no se ve
            Vc(137.6, 0.5, anchor="un teclado", z=(1.06, 1.16), digits=6, gamma=0.85),
            Vc(148.75, 0.45, anchor="y un túnel", z=(1.0, 1.08)),
            # la linterna sobre el cuadro eléctrico (antes de que salga el botón del juego, a los 153,5 s)
            Vc(152.05, 0.45, anchor="Hasta que", z=(1.0, 1.05), gamma=0.85),
            # a oscuras ante el cuadro; las luces parpadean a los 158,6 s del original: justo al decir «luz»
            Vc(157.82, 0.45, anchor="enciende", z=(1.04, 1.14), gamma=0.75)],
     sfx=[("w:teclado", "beep", 0.3), ("w:seis", "beep", 0.3), ("w:cifras", "beep", 0.3), ("w:luz", "neon", 0.5)],
     sb=dict(accion="Lucía camina hacia una puerta de búnker con grafitis; su mano ante el teclado (seis casillas vacías); el túnel de chapa; "
                    "a oscuras con la linterna; el cuadro eléctrico y se encienden las luces",
             objetivo="El camino, sin revelar el código; tensión y descarga"))
beat(id="luz", dur=1.0, hold=0.0,
     sb=dict(accion="Las luces del túnel parpadean y se quedan encendidas", sonido="Solo el juego y el zumbido de los fluorescentes", objetivo="Respiro"))
beat("Y aparece esto: una Oficina Oval de imitación… con su teléfono rojo.", id="d4", tono="sorpresa", hold=0.1,
     shots=[Vc(172.2, 0.45, anchor="una Oficina", z=(1.22, 1.3), fy=0.3, gamma=0.85)],
     sfx=[("w:aparece", "whoosh", 0.25)],
     sb=dict(accion="El túnel iluminado; el escritorio con la bandera, el globo y el teléfono rojo", objetivo="La recompensa visual"))
# ---------------------------------------------------------------- giro: la cinta
beat("Al fondo del búnker hay una grabadora… que lo grabó todo.", id="d6", tono="intriga", hold=0.0,
     shots=[Vc(188.2, 0.52, z=(1.22, 1.27), fy=0.3),
            Vc(199.6, 0.37, anchor="una grabadora", end_at=207.45, z=(1.1, 1.22), fy=0.35, gamma=0.85)],
     sb=dict(accion="Lucía en la silla presidencial, con los brazos abiertos; ante la grabadora del cuarto del fondo",
             objetivo="Pivote: de la broma al misterio"))
beat(id="t2", dur=4.85, hold=0.0,
     shots=[Vc(207.45, 0.37, ga="orig", dlg=DLG_CINTA, nocap=True, z=(1.22, 1.3), fy=0.3, gamma=0.85)],
     sfx=[(0.0, "tape", 0.3)],
     sb=dict(accion="Lucía ante la grabadora; la cinta reproduce su propia llamada", sonido="La cinta con su frase (original) + traducción",
             objetivo="Callback del gancho"))
beat("Pero la cinta sigue… y la siguiente voz ya no es la suya.", id="t3", tono="intriga", hold=0.05,
     shots=[Vc(0, 0.37, cont=True, z=(1.3, 1.33), fy=0.3, gamma=0.85), Vc(214.1, 0.35, anchor="sigue", z=(1.22, 1.32), fy=0.3, gamma=0.85,
            cues=["Es el presidente"], quote=dict(at=0, y=300, who="LA CINTA · EL PRESIDENTE",
                                                  text="¿Y desde cuándo decide la IAA dónde me alojo?", sub="IAA: la CIA del universo de GTA"))],
     sfx=[("w:siguiente", "glitch", 0.2)],
     sb=dict(accion="La grabadora sigue girando; Lucía escucha de pie", objetivo="Segundo giro"))
beat("Es el presidente de este búnker. Lo asesinaron en {1965|mil novecientos sesenta y cinco}.", id="t4", tono="intriga", hold=0.1,
     shots=[Gx("Lo asesinaron", "photo", img="juego_tablero.jpg", kb=((0.245, 0.38, 0.2), (0.225, 0.36, 0.15)), cert="TABLERO DEL CASO · EN EL JUEGO",
               cues=["1965"], stamp=dict(text="1965", at=0, y=1230, size=110, col=rp.ROJO))],
     sfx=[("w:asesinaron", "impact", 0.3)],
     sb=dict(accion="La cita traducida de la cinta; el titular «¡ASESINAN AL PRESIDENTE DE LOS ESTADOS UNIDOS!» del tablero del juego",
             objetivo="Quién habla y por qué importa"))
beat("Y nos fijamos en algo: alguien le recuerda cuatro números… y un protocolo.", id="t5", tono="intriga", hold=0.15,
     shots=[Vc(222.05, 0.17, anchor="alguien", z=(1.0, 1.08), fy=0.4, gamma=0.6, cues=["cuatro", "protocolo"],
               nums=dict(text="5 2 9 7", sub="PROTOCOLO 2", at=0, sub_at=1, y=930))],
     sfx=[("w:cuatro", "tick", 0.3), ("w:números", "tick", 0.3), ("w:protocolo", "stamp", 0.25)],
     sb=dict(accion="Primer plano de Lucía escuchando; aparecen 5 · 2 · 9 · 7 y «PROTOCOLO 2»", objetivo="La pista sin resolver"))
# ---------------------------------------------------------------- puente al vídeo largo
beat("¿Adónde llevan esos números? Lo resolvemos en el video completo.", id="c1", tono="calma", hold=1.3,
     shots=[Gx(None, "end_cinta", lines=["¿ADÓNDE LLEVAN", "ESOS NÚMEROS?"], cues=["video completo"])],
     sfx=[("w:video completo", "ding", 0.3)],
     sb=dict(accion="La cinta sigue girando; la pregunta y la miniatura del vídeo completo; flecha hacia el vídeo relacionado",
             objetivo="Curiosidad abierta → vídeo largo"))

FOLDER = f"{LONG}/SHORT_PROMOCIONAL_01"
VIDEO = video("rp1", FOLDER, "La Oficina Oval escondida bajo una isla de GTA 6", "GTA 6 · BAJO LA ISLA", "cinta", "cinta", B,
              music("mystery", 1207, marks=[(None, 1), ("d1", 1), ("luz", 2), ("d4", 2), ("d6", 1), ("t3", 2), ("t4", 3), ("t5", 2), ("c1", 1)],
                    quiet=("h1", "t2")),
              {"Primeros 3 s": "Lucía al teléfono rojo, con los pies en el escritorio: «Habla el presidente. Necesito un martini sucio, ya.»",
               "Mitad": "Las luces del túnel se encienden y aparece la Oficina Oval de imitación.",
               "Final": "La cinta: su llamada grabada, la voz del presidente asesinado y cuatro números sin resolver.",
               "Experiencia": "Una escena con dos giros que deja una pregunta para el vídeo completo."},
              cap_hl=rp.AMA)

THUMB_MARK = None
def thumbnail(c):
    import os
    bg = rp.frame_png(186.6, 0.52, os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"))
    rp.portada(c, bg, ["LA OFICINA OVAL", "ESCONDIDA"], hl=(1,), sizes=[120, 180], z=1.2, fy=0.3, tag="BAJO TIERRA")
