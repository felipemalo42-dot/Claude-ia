"""SHORT_01 — «Así quedó Jason tras comer 55.780 calorías en GTA 6» (9:16). Función: comparación (antes/después) con giro.

Concepto: la transformación de Jason contada como una microhistoria con giro, no como un recorte. Gancho: Jason con
sobrepeso se mira la barriga (fotograma 1). Desarrollo: así empezó (puro músculo) → el atracón del día 1 (perros calientes, granizados, malteadas, cervezas: 15.140 kcal) → la
aplicación apenas cambia → el giro: iba corriendo de un sitio a otro, sin querer hacía cardio → la solución absurda (un
scooter de movilidad, hasta por la autopista) → día 21: sobrepeso. Cierre-puente: «es solo la curiosidad 22 de 50» y un
avance de la nº 30 del vídeo largo (un volquete descarga sus rocas encima de unos obreros) que se congela antes del desenlace:
«¿qué crees que les pasó?», con el rótulo «MÍRALO EN EL VÍDEO COMPLETO». Nivel 3 («lo ves si haces el tonto»).

Datos (IGN, «I Fed Jason 55,780 Calories», nm8R4rk1-HM; transcrito): «ripped… high muscle and low body fat»; día 1, «15,140
calories in a single day»; día 2, de «ripped» a «muscular»; día 3, «still muscular… I'd still been doing cardio» → «mobility
scooter»; día 4, «5 protein shakes along with 20 beers… still wasn't doing the trick»; «more than an in-game week… On day
21… overweight»; «estimated 55,780 calories»; vuelve a «Chihuahua Hot Dogs… in my best swimwear». Recortes verticales del 4K
con el contador de calorías de IGN (arriba a la derecha) y su cámara fuera de cuadro.
"""
from videos import ds_render as R
from videos.s50 import S, EX, C, L, CTA, CIERRE, music, video, portada, frame_png, ROOT, BASE
import os

B = []
# avance del nº 30 (LazarBeam, NwQKirh2dxE): en este tramo no sale su cámara, así que va a imagen completa (el obrero está a la
# izquierda, junto al contenedor verde); se congela 0,33 s después del corte al plano cenital, con las rocas cayendo encima
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))

beat("Así quedó Jason después de comer {55.780|cincuenta y cinco mil setecientas ochenta} calorías en GTA 6.", id="a1", pre=0.05,
     tono="sorpresa", hold=0.15, shots=[S(None, f"v:{C}@702.35@0.64", z=(1.0, 1.07), w=5.9), S("en GTA", f"v:{C}@708.6@0.45", w=2.2)],
     sfx=[(0.0, "impact", 0.35)],
     sb=dict(accion="Jason con sobrepeso, en bañador junto al agua, se mira la barriga", plano="Recorte vertical 4K", camara="Acercamiento lento",
             sonido="Golpe + voz + juego", transicion="Entrada en seco", objetivo="Gancho: el resultado primero"))
beat("Y así empezó: puro músculo. Quisimos ver qué le pasa a su cuerpo si no para de comer.", id="a2", tono="animada", hold=0.1,
     shots=[S(None, f"v:{C}@0.4@0.5", z=(1.0, 1.05), step="DÍA 0", w=6.4), S("si no para", f"v:{C}@65.1@0.45", dt=0.33, z=(1.0, 1.06), w=2.6)],
     sb=dict(accion="Jason en forma, sin camiseta; el carrito de perros calientes Chihuahua", objetivo="Contraste: el punto de partida"))
beat("Día uno: perros calientes, granizados, malteadas…", id="a3", tono="animada", hold=0.0,
     shots=[S(None, f"v:{C}@84.47@0.42", step="DÍA 1", w=2.0), S("granizados", f"v:{C}@164.55@0.4", dt=-0.35, w=1.4),
            S("malteadas", f"v:{C}@185.55@0.27", dt=-0.1, w=2.0)],
     sfx=[("w:granizados", "pop", 0.25), ("w:malteadas", "pop", 0.25)],
     sb=dict(accion="Jason come un perro caliente en el puesto, sorbe un granizado en una tienda y bebe una malteada", plano="Montaje rápido",
             objetivo="Ritmo: el atracón"))
beat("y cervezas hasta la noche. Más de quince mil calorías en un solo día.", id="a4", tono="sorpresa", hold=0.2,
     shots=[S(None, f"v:{C}@346.5@0.32", w=2.8), S("calorías", f"v:{C}@343.95@0.38", step="15.140 KCAL", w=2.3)],
     sb=dict(accion="De noche, Jason bebe cerveza en una terraza y come junto a un barco", objetivo="Cifra del día 1"))
beat("Al día siguiente, la aplicación de salud solo le bajó un escalón. Y al tercer día… seguía igual.", id="a5", tono="intriga", hold=0.15,
     shots=[S(None, f"v:{C}@359.98@0.45", step="DÍA 2", dt=-1.2, w=6.1), S("día…", f"v:{C}@540.5@0.6", step="DÍA 3", w=2.1)],
     sb=dict(accion="El móvil con la app de salud; la app: «Heavy Muscular · Muscle High · Body Fat High»", objetivo="Tensión: no funciona"))
beat("¿El problema? Iba corriendo de un restaurante a otro: sin querer, hacía cardio.", id="a6", tono="sorpresa", hold=0.15,
     shots=[S(None, f"v:{C}@134.05@0.45", w=4.5), S("hacía", f"v:{C}@558.05@0.58", w=3.0)], sfx=[("w:hacía cardio", "ding", 0.3)],
     sb=dict(accion="Jason cruza a la carrera el estacionamiento de una gasolinera; en el móvil, la app con «Cardio Workout»", objetivo="El giro de la historia"))
beat("Solución: un {scooter|escúter} de movilidad. Hasta por la autopista.", id="a7", tono="animada", hold=0.25,
     shots=[S(None, f"v:{C}@569.6@0.5", w=2.7), S("Hasta por la autopista", f"v:{C}@590.2@0.5", z=(1.0, 1.08), w=3.7)],
     sb=dict(accion="Jason en un scooter de movilidad; el scooter por la autopista con un camión detrás", objetivo="Humor: la solución absurda"))
beat("Hizo falta más de una semana de juego. Día veintiuno: sobrepeso, poco músculo… y grasa al máximo.", id="a9", tono="sorpresa", hold=0.3,
     shots=[S(None, f"v:{C}@672.6@0.5", dt=-1.63, w=4.7), S("Día veintiuno", f"v:{C}@685.22@0.54", dt=0.3, step="DÍA 21", w=1.0),
            S("sobrepeso", f"v:{C}@688.1@0.47", dt=-0.12, w=3.7),
            # Jason en bañador ya desde «…al máximo» (la app no llega a cubrir toda la frase); el rótulo sale al decir «curiosidad»
            S("máximo", f"v:{C}@710.7@0.45", dt=0.75, step="Nº 22 DE 50", step_cue=True, cues=["curiosidad"], w=3.2)],
     sfx=[("w:Día veintiuno", "impact", 0.3)],
     sb=dict(accion="Jason en la cocina de su casa; sentado en la cama; la app: «Overweight · Muscle Low · Body Fat Max»", objetivo="Pago: la transformación"))
beat("Y esta es solo la curiosidad veintidós de cincuenta. En la número treinta, probamos un volquete encima de unos obreros…", id="a11",
     tono="intriga", hold=0.15,
     shots=[S("En la número", f"c:{L}@630.95", step="Nº 30 DE 50"),
            S("obreros", f"c:{L}@636.88", step="Nº 30 DE 50", step_in=False, freeze=0.33, q="¿QUÉ LES PASÓ?", q_on="¿Qué", **CTA)],
     sfx=[("w:En la número", "whoosh", 0.3)],
     sb=dict(accion="Jason con sobrepeso camina en bañador hacia el carrito del primer día; corte a una tarjeta 16:9 con el nº 30 del vídeo "
                    "largo: un volquete cargado de rocas por las vías y, al decir «obreros», el plano cenital: la caja levantada y un obrero "
                    "junto a un contenedor verde, con las rocas cayendo; la imagen se congela", plano="Recorte vertical + avance 16:9 en tarjeta",
             objetivo="Puente: es una de 50 y la siguiente promete algo peor"))
beat("¿Qué crees que les pasó? " + CIERRE, id="a12", tono="intriga", hold=1.2, sfx=[("w:¿Qué", "impact", 0.3), ("w:video completo", "ding", 0.3)],
     sb=dict(accion="Imagen congelada antes de que las rocas lleguen al obrero; «¿QUÉ LES PASÓ?» y «MÍRALO EN EL VÍDEO COMPLETO» con una "
                    "flecha hacia el vídeo relacionado", plano="Avance congelado + rótulos propios",
             objetivo="Bucle abierto que solo cierra el vídeo largo"))

FOLDER = f"{BASE}/SHORT_01"
VIDEO = video("s50a", FOLDER, "Así quedó Jason tras comer 55.780 calorías en GTA 6", "GTA 6 · Nº 22 DE 50", B,
              music("dembow", 5011, marks=[(None, 1), ("a3", 2), ("a6", 1), ("a7", 2), ("a9", 3), ("a11", 2), ("a12", 1)]),
              [C, L], 3,
              {"Primeros 3 s": "Jason con sobrepeso se mira la barriga y la voz da la cifra: 55.780 calorías.",
               "Mitad": "El giro: sin querer hacía cardio… y la solución es un scooter de movilidad por la autopista.",
               "Final": "Día 21, sobrepeso; «es solo la 22 de 50» y el avance de la 30 (un volquete sobre unos obreros) se congela antes del desenlace: «¿qué les pasó?», solo en el vídeo completo.",
               "Experiencia": "Una transformación real contada como historia con giro."})

def thumbnail(c):
    bg = frame_png(f"v:{C}@702.2@0.64", os.path.join(ROOT, FOLDER, "trabajo", "portada_fondo.png"), t_off=2.4)
    portada(c, bg, ["55.780", "CALORÍAS", "DESPUÉS"], 3, sizes=[190, 150, 150], hl=(0,))
