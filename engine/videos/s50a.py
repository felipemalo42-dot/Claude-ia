"""SHORT_01 — «Así quedó Jason tras comer 55.780 calorías en GTA 6» (9:16). Función: comparación (antes/después) con giro.

Concepto: la transformación de Jason contada como una microhistoria con giro, no como un recorte. Gancho: Jason con
sobrepeso se mira la barriga (fotograma 1). Desarrollo: así empezó (puro músculo) → el atracón del día 1 (perros calientes, granizados, malteadas, cervezas: 15.140 kcal) → la
aplicación apenas cambia → el giro: iba corriendo de un sitio a otro, sin querer hacía cardio → la solución absurda (un
scooter de movilidad, hasta por la autopista) → batidos y cervezas → día 21: sobrepeso → vuelve en traje de baño al carrito
del primer día. Cierre: el antes y el después, lado a lado, abren el vídeo relacionado (sus primeros 5 s). Es la nº 22 de
las 50, nivel 3 («lo ves si haces el tonto»).

Datos (IGN, «I Fed Jason 55,780 Calories», nm8R4rk1-HM; transcrito): «ripped… high muscle and low body fat»; día 1, «15,140
calories in a single day»; día 2, de «ripped» a «muscular»; día 3, «still muscular… I'd still been doing cardio» → «mobility
scooter»; día 4, «5 protein shakes along with 20 beers… still wasn't doing the trick»; «more than an in-game week… On day
21… overweight»; «estimated 55,780 calories»; vuelve a «Chihuahua Hot Dogs… in my best swimwear». Recortes verticales del 4K
con el contador de calorías de IGN (arriba a la derecha) y su cámara fuera de cuadro.
"""
from videos import ds_render as R
from videos.s50 import S, EX, C, music, video, portada, frame_png, ROOT, BASE
import os

B = []
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("Así quedó Jason después de comer {55.780|cincuenta y cinco mil setecientas ochenta} calorías en GTA 6.", id="a1", pre=0.05,
     tono="sorpresa", hold=0.15, shots=[S(None, f"v:{C}@702.2@0.64", z=(1.0, 1.07), w=6.2)],
     sfx=[(0.0, "impact", 0.35)],
     sb=dict(accion="Jason con sobrepeso, en bañador junto al agua, se mira la barriga", plano="Recorte vertical 4K", camara="Acercamiento lento",
             sonido="Golpe + voz + juego", transicion="Entrada en seco", objetivo="Gancho: el resultado primero"))
beat("Y así empezó: puro músculo. IGN quiso ver qué le pasa a su cuerpo si no para de comer.", id="a2", tono="animada", hold=0.1,
     shots=[S(None, f"v:{C}@0.4@0.5", z=(1.0, 1.05), step="DÍA 0", w=6.4), S("IGN quiso", f"v:{C}@65.1@0.45", z=(1.0, 1.06), w=4.0)],
     sb=dict(accion="Jason en forma, sin camiseta; el carrito de perros calientes Chihuahua", objetivo="Contraste: el punto de partida"))
beat("Día uno: perros calientes, granizados, malteadas…", id="a3", tono="animada", hold=0.0,
     shots=[S(None, f"v:{C}@84.65@0.42", step="DÍA 1", w=1.8), S("granizados", f"v:{C}@164.95@0.4", w=1.9),
            S("malteadas", f"v:{C}@185.55@0.27", w=2.9)],
     sfx=[("w:granizados", "pop", 0.25), ("w:malteadas", "pop", 0.25)],
     sb=dict(accion="Jason come un perro caliente en el puesto, sorbe un granizado en una tienda y bebe una malteada", plano="Montaje rápido",
             objetivo="Ritmo: el atracón"))
beat("y cervezas hasta la noche. Más de quince mil calorías en un solo día.", id="a4", tono="sorpresa", hold=0.2,
     shots=[S(None, f"v:{C}@346.55@0.32", w=3.4), S("Más de quince mil", f"v:{C}@88.05@0.3", step="15.140 KCAL", w=1.9)],
     sb=dict(accion="De noche, Jason bebe cerveza en una terraza; primer plano comiendo", objetivo="Cifra del día 1"))
beat("Al día siguiente, la aplicación de salud solo le bajó un escalón. Y al tercer día… seguía igual.", id="a5", tono="intriga", hold=0.15,
     shots=[S(None, f"v:{C}@360.2@0.45", step="DÍA 2", w=5.8), S("Y al tercer día", f"v:{C}@541.05@0.6", step="DÍA 3", w=2.3)],
     sb=dict(accion="El móvil con la app de salud; la app: «Heavy Muscular · Muscle High · Body Fat High»", objetivo="Tensión: no funciona"))
beat("¿El problema? Iba corriendo de un restaurante a otro: sin querer, hacía cardio.", id="a6", tono="sorpresa", hold=0.15,
     shots=[S(None, f"v:{C}@134.05@0.45", w=4.9)], sfx=[("w:hacía cardio", "ding", 0.3)],
     sb=dict(accion="Jason cruza a la carrera el estacionamiento de una gasolinera", objetivo="El giro de la historia"))
beat("Solución: un {scooter|escúter} de movilidad. Hasta por la autopista.", id="a7", tono="animada", hold=0.25,
     shots=[S(None, f"v:{C}@569.9@0.5", w=2.7), S("Hasta por la autopista", f"v:{C}@590.2@0.5", z=(1.0, 1.08), w=4.7)],
     sb=dict(accion="Jason en un scooter de movilidad; el scooter por la autopista con un camión detrás", objetivo="Humor: la solución absurda"))
beat("Ni así. Cinco batidos de proteína y veinte cervezas después… los abdominales seguían ahí.", id="a8", tono="intriga", hold=0.15,
     shots=[S(None, f"v:{C}@653.6@0.3", w=1.9), S("veinte cervezas", f"v:{C}@656.05@0.33", w=4.3)],
     sb=dict(accion="Jason bebe en la cocina, una lata y luego otra botella", objetivo="Escalada"))
beat("Hizo falta más de una semana de juego. Día veintiuno: sobrepeso, poco músculo… y grasa al máximo.", id="a9", tono="sorpresa", hold=0.3,
     shots=[S(None, f"v:{C}@672.65@0.5", w=5.8), S("Día veintiuno", f"v:{C}@688.45@0.47", step="DÍA 21", w=3.4)],
     sfx=[("w:Día veintiuno", "impact", 0.3)],
     sb=dict(accion="Jason en la cocina de su casa; la app: «Overweight · Muscle Low · Body Fat Max»", objetivo="Pago: la transformación"))
beat("Y lo celebró volviendo en traje de baño al carrito de perros calientes del primer día.", id="a10", tono="calma", hold=0.3,
     shots=[S(None, f"v:{C}@708.55@0.45", w=11.9)],
     sb=dict(accion="Jason con sobrepeso, de espaldas, camina hasta el puesto Chihuahua", objetivo="Cierre de la historia (vuelta al inicio)"))
beat("El antes y el después, lado a lado, abren el video relacionado. Y es solo una de cincuenta cosas de GTA 6.", id="a11", tono="intriga", hold=1.6,
     shots=[S(None, "g:rel", num=22, nivel=3, lines=["El antes y el después de Jason, al empezar"], cues=["video relacionado"])],
     sfx=[(0.0, "pop", 0.45), ("w:video relacionado", "ding", 0.4)],
     sb=dict(accion="Miniatura del vídeo largo, «Nº 22 de 50», Obsesiómetro en el nivel 3, flecha al vídeo relacionado",
             plano="Gráfico propio", objetivo="Expectativa que cumplen los primeros 5 s del vídeo largo"))

FOLDER = f"{BASE}/SHORT_01"
VIDEO = video("s50a", FOLDER, "Así quedó Jason tras comer 55.780 calorías en GTA 6", "GTA 6 · EXPERIMENTO", B,
              music("dembow", 5011, marks=[(None, 1), ("a3", 2), ("a6", 1), ("a7", 2), ("a9", 3), ("a10", 1), ("a11", 1)]),
              [C], 3,
              {"Primeros 3 s": "Jason con sobrepeso se mira la barriga y la voz da la cifra: 55.780 calorías.",
               "Mitad": "El giro: sin querer hacía cardio… y la solución es un scooter de movilidad por la autopista.",
               "Final": "Día 21, sobrepeso, y vuelve en traje de baño al carrito del primer día; el antes y el después abren el vídeo relacionado.",
               "Experiencia": "Una transformación real contada como historia con giro."})

def thumbnail(c):
    bg = frame_png(f"v:{C}@702.2@0.64", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=2.4)
    portada(c, bg, ["55.780", "CALORÍAS", "DESPUÉS"], 3, sizes=[190, 150, 150], hl=(0,))
