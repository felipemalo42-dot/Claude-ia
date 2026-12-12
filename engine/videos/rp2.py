"""SHORT_PROMOCIONAL_02 — «El presidente de GTA 6 que copia a Kennedy» (9:16). Concepto: comparación de pruebas.

Lleva al vídeo largo «El caso Russo» (VIDEO_LARGO_12) con la primera pista real del caso. Sirve de revelación complementaria:
enseña la pista entera y anuncia que hay dos más.
- gancho (0–3 s): el cartel electoral del presidente Russo: «Este presidente de GTA 6 nunca existió… pero tiene su placa en
  Vice City»;
- desarrollo:
  - la placa traducida (n.º 35, enero de 1963 – noviembre de 1965, asesinado);
  - Kennedy (n.º 35, enero de 1961 – noviembre de 1963, asesinado);
  - el cara a cara: «los mismos meses, dos años después»;
- giro: el muro de la placa tiene un círculo sin escudo; el monumento real de Miami (la Antorcha de la Amistad, dedicada a
  Kennedy) también tiene un hueco, el de Cuba;
- puente: el expediente con dos pistas resueltas (la placa y el muro) y dos pendientes (el búnker y el documento secreto), que
  están en el vídeo completo (Vídeo relacionado).
No cuenta lo que hay dentro del búnker ni el documento secreto, la espiral o el final.

Material:
- fotos fijas del juego en 4K: la placa, el muro y el tablero de recortes;
- un recorte vertical de la escena del muro (GN3y7scpMYw, 85,9 s);
- dos fotos reales de dominio público: el retrato de Kennedy de Cecil W. Stoughton (1963) y la Antorcha de la Amistad, de
  Miramar93 (Wikimedia Commons).
Sonido: música «tension», más rápida que la del Short 1; voz más enérgica; efectos de foto, sello y chincheta.
"""
from videos import ds_render as R
from videos.rp import S, Vc, Gx, GN, ROOT, LONG, music, video
from videos import rp

EX = dict(exag=0.65, cfg=0.4)
B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

JFK = "John_Fitzgerald_Kennedy_official_White_House_portrait_July_1963_.jpg"
TORCH = "The_Torch_of_Friendship.JPG"

# ---------------------------------------------------------------- gancho
beat("Este presidente de GTA 6 nunca existió… pero tiene su placa en Vice City.", id="p1", tono="sorpresa", hold=0.05,
     shots=[Gx(None, "photo", img="juego_tablero.jpg", kb=((0.47, 0.6, 0.16), (0.47, 0.57, 0.125)), cert="GTA 6 · CARTEL ELECTORAL"),
            Gx("su placa", "photo", img="juego_placa.jpg", kb=((0.3, 0.45, 0.3), (0.265, 0.47, 0.165)), cert="VICE CITY · LA PLACA",
               cues=["35", "enero"], trans=dict(y=1060, kicker="LA PLACA · TRADUCCIÓN", lines=["35.º PRESIDENTE DE EE. UU.", "ENERO 1963 – NOV. 1965"],
                                                 cues=[0, 1], at=0))],
     sfx=[(0.0, "impact", 0.3), ("w:su placa", "shutter", 0.3)],
     sb=dict(accion="El cartel «VOTE FOR RUSSO» del tablero del juego; la placa del monumento: «JOE S RUSSO, 35th PRESIDENT…»",
             objetivo="Gancho: un presidente inventado con placa real en el juego"))
beat("Número {35|treinta y cinco}, de enero del {63|sesenta y tres} a noviembre del {65|sesenta y cinco}… asesinado.",
     id="p2", tono="animada", hold=0.1,
     shots=[Gx("asesinado", "photo", img="juego_tablero.jpg", kb=((0.075, 0.46, 0.15), (0.07, 0.44, 0.12)), cert="TABLERO DEL CASO · EN EL JUEGO",
               cues=["asesinado"], stamp=dict(text="ASESINADO", at=0, y=1230, size=110))],
     sfx=[("w:35", "tick", 0.25), ("w:enero", "tick", 0.2), ("w:asesinado", "stamp", 0.35)],
     sb=dict(accion="Acercamiento a la placa con la traducción línea a línea; el recorte «RUSSO KILLED» con el sello «ASESINADO»",
             objetivo="Los datos del juego"))
# ---------------------------------------------------------------- la comparación
beat("¿Te suena? {Kennedy|Kénedi}: número {35|treinta y cinco}, de enero del {61|sesenta y uno} a noviembre del {63|sesenta y tres}… asesinado.",
     id="p4", tono="sorpresa", hold=0.1,
     shots=[Gx("Kennedy", "photo", img=JFK, kb=((0.5, 0.5, 0.85), (0.42, 0.6, 0.62)), cert="FOTO REAL · 1963",
               cues=["35", "enero", "asesinado"], trans=dict(y=950, kicker="EN LA REALIDAD", lines=["35.º PRESIDENTE DE EE. UU.", "ENERO 1961 – NOV. 1963"],
                                                              cues=[0, 1], at=0),
               stamp=dict(text="ASESINADO", at=2, y=1250, size=110))],
     sfx=[("w:Kennedy", "shutter", 0.3), ("w:asesinado", "stamp", 0.35)],
     sb=dict(accion="Retrato oficial de Kennedy (1963) con sus datos y el mismo sello", objetivo="La coincidencia"))
beat("Los mismos meses… dos años después.", id="p5", tono="sorpresa", hold=0.45,
     shots=[Gx(None, "vs", rows=[("PRESIDENTE", "Nº 35", "Nº 35"), ("MANDATO", "ENE 63 – NOV 65", "ENE 61 – NOV 63"), ("FINAL", "ASESINADO", "ASESINADO")],
               badge="MISMOS MESES · +2 AÑOS", cues=["dos años"], cap_y=1540)],
     sfx=[(0.0, "whoosh", 0.3), ("w:dos años", "impact", 0.35)],
     sb=dict(accion="Las dos fichas cara a cara y el veredicto", objetivo="La comparación en una imagen"))
# ---------------------------------------------------------------- giro: el hueco del muro
beat("En el muro de la placa nos fijamos en algo: cada círculo lleva un escudo… menos uno.", id="p6", tono="intriga", hold=0.1,
     shots=[Vc(85.9, 0.30, z=(1.25, 1.32), fy=0.25),
            Gx("menos uno", "photo", img="juego_muro.jpg", kb=((0.25, 0.445, 0.243), (0.236, 0.36, 0.16)), kb_t=(0.0, 1.2),
               cues=["menos uno"], rings=[(0.236, 0.315, 0.045, 0, "SIN ESCUDO")])],
     sfx=[("w:menos uno", "pin", 0.3)],
     sb=dict(accion="José dormido junto al muro de escudos; acercamiento al círculo vacío", objetivo="La anomalía"))
beat("En Miami hay un muro casi idéntico, dedicado a {Kennedy|Kénedi}: la Antorcha de la Amistad.",
     id="p7", tono="animada", hold=0.05,
     shots=[Gx(None, "photo", img=TORCH, cert="FOTO REAL · MIAMI", cues=["Kennedy", "hueco"],
               kbk=[(0.0, (0.36, 0.5, 0.42)), ("c0", (0.17, 0.74, 0.25)), ("c1", (0.405, 0.76, 0.22))],
               rings=[(0.105, 0.765, 0.055, 0, "JOHN F. KENNEDY"), (0.405, 0.787, 0.035, 1, "AQUÍ IBA CUBA")])],
     sfx=[("w:Miami", "shutter", 0.25), ("w:Kennedy", "pin", 0.2)],
     sb=dict(accion="La Antorcha de la Amistad (Bayfront Park, Miami); la cámara baja hasta la dedicatoria a Kennedy", objetivo="El original real"))
beat("Y también tiene un hueco: el del escudo de Cuba.", id="p8", tono="sorpresa", hold=0.15,
     sfx=[("w:hueco", "pin", 0.3)],
     sb=dict(accion="La cámara recorre el muro hasta el hueco entre los escudos; círculo «AQUÍ IBA CUBA»", objetivo="El giro"))
beat("Rockstar no lo ha confirmado… pero el parecido llega hasta el hueco.", id="p9", tono="intriga", hold=0.3,
     shots=[Gx(None, "split", cues=["hueco"], stamp=dict(text="¿COINCIDENCIA?", at=0),
               parts=[dict(img="juego_muro.jpg", view=(0.236, 0.43, 0.45), ring=(0.236, 0.315, 0.045), label="GTA 6 · VICE CITY"),
                      dict(img=TORCH, view=(0.405, 0.78, 0.45), ring=(0.405, 0.787, 0.035), label="MIAMI · FOTO REAL")])],
     sfx=[(0.0, "whoosh", 0.25), ("w:hueco", "impact", 0.35)],
     sb=dict(accion="Pantalla partida: el hueco del juego arriba y el de Miami abajo; sello «¿COINCIDENCIA?»", objetivo="Prueba visual"))
# ---------------------------------------------------------------- puente al vídeo largo
beat("Y es solo la primera pista. El búnker y un documento secreto también tienen su versión real: están en el video completo.",
     id="c1", tono="animada", hold=1.1,
     shots=[Gx(None, "end_expediente", cues=["primera", "pista", "búnker", "documento", "video completo"],
               rows=[("LA PLACA: KENNEDY", True), ("EL MURO: MIAMI", True), ("EL BÚNKER: ¿?", False), ("EL DOCUMENTO SECRETO: ¿?", False)])],
     sfx=[("w:primera", "paper", 0.25), ("w:video completo", "ding", 0.3)],
     sb=dict(accion="El expediente: dos pistas resueltas (✓) y dos pendientes; miniatura del vídeo completo y flecha", objetivo="Revelación complementaria → vídeo largo"))

FOLDER = f"{LONG}/SHORT_PROMOCIONAL_02"
VIDEO = video("rp2", FOLDER, "El presidente de GTA 6 que copia a Kennedy", "GTA 6 · EXPEDIENTE RUSSO", "lupa", "expediente", B,
              music("tension", 2611, marks=[(None, 2), ("p4", 2), ("p5", 3), ("p6", 1), ("p7", 2), ("p9", 3), ("c1", 1)]),
              {"Primeros 3 s": "El cartel electoral del presidente Russo: «nunca existió… pero tiene su placa en Vice City».",
               "Mitad": "El cara a cara Russo–Kennedy: mismos meses, dos años después.",
               "Final": "El hueco del muro también está en Miami (el de Cuba); el expediente deja dos pistas para el vídeo completo.",
               "Experiencia": "Una comparación de pruebas que se va cerrando y abre dos más."},
              cap_hl=rp.MAR, pause_mul=0.85)

THUMB_MARK = None
def thumbnail(c):
    rp.portada(c, rp.foto("juego_tablero.jpg"), ["COPIA A", "KENNEDY"], hl=(1,), sizes=[130, 210], view=(0.47, 0.6, 0.16), tag="¿COINCIDENCIA?")
