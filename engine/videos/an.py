"""VIDEO_LARGO_7 — «Los animales más raros de GTA 6… y la historia real detrás de cada uno».

Partidas reales (créditos en la descripción, no en pantalla):
- IGN, «GTA 6: 99 Incredible Little Details» (4K): la guarida de contrabando de animales y el loro, el perro que defiende
  a su dueño, el cocodrilo que no ataca a quien está inconsciente y el hocico manchado de sangre.
- IGN, «7 Optional Missions in GTA 6 You Won't Want to Miss» (4K): el Skunk Ape (aullidos, ciervo, tótem, carteles,
  la cita con Kirk) y Dodo Rising (la publicación, la protesta y el santuario de chimpancés).
- MELOO, «GTA 6 … Free Bear …» (1440p): la protesta «Free the bear», el camión de Leonida Animal Services y el oso polar.
  (Sin su marca de agua ni los subtítulos del juego: recorte fijo; el título de su vídeo no se usa.)
- IGN, «GTA 6: Gorgeous Underwater Gameplay» (4K): la inmersión de la despedida de soltero, las medusas y el tiburón.
Datos reales (en la descripción, con fuentes): FWC / USGS / NPS (caimanes y cocodrilos), Wild Florida (caimanes albinos),
CBS News 2023 (huevos de loro en el aeropuerto de Miami), FWC 2015 (osos negros), Save the Chimps (Fort Pierce),
Smithsonian / Atlas Obscura (Skunk Ape, Dave Shealy), GTA 5 «The Last One», ISAF 2024 (mordeduras de tiburón),
Coleman 2007 (ninguna pantera negra documentada en Florida), UF/IFAS y FWC (varano del Nilo y caimán de anteojos).
Las fichas de la colección del juego (iguana azul, pantera negra, gato Bullworth) se citan como texto del juego.
"""
import os
import numpy as np
import audio
from videos import dc_render as R

B = []
EX = dict(exag=0.6, cfg=0.4)
def beat(vo="", **k): B.append(dict(vo=vo, scene=(R.scene if not B else None), **{**EX, **k}))
def S(anchor, src, **k): return dict(anchor=anchor, src=src, **k)
Q, O, M, U = "QV9A1GYQ4Sc", "xnNu7YybiCM", "SwiOWTSQBbw", "JKjf8-mt1X8"
def X(v, t, **k): return S(None, f"x:{v}@{t}", **{"z": (1.0, 1.05), **k})
def XA(anchor, v, t, **k): return S(anchor, f"x:{v}@{t}", **{"z": (1.0, 1.05), **k})
def C(anchor, q, who): return S(anchor, "g:quote", q=q, who=who)

# ================================================================ APERTURA
beat("En GTA 6 hay un cocodrilo que no se come a un hombre inconsciente… hasta que se despierta. Hay un loro que te chiva dónde hay dinero escondido. Un oso polar suelto en una autopista de Florida. Y una criatura del pantano de la que solo llegas a ver las piernas. Hoy te enseño los animales más raros de GTA 6… y la historia real que hay detrás de cada uno.",
     pre=0.3, id="o01", mus=("tension", 2),
     shots=[S(None, "g:cover", kicker="SAFARI EN LEONIDA", lines=["LOS ANIMALES", "MÁS RAROS"], sub="de GTA 6… y su historia real"),
            XA("Y un oso polar", M, 120.0), XA("Hoy te enseño", U, 433.0)],
     sfx=[(0.0, "riser", 0.35), ("w:oso polar", "stamp", 0.5)])
beat("Leonida es la Florida de GTA 6, y está llena de animales: en los pantanos, en el mar, en las autopistas… y hasta en las redes sociales del juego. Vamos por orden: caimanes y cocodrilos, el loro del contrabando, el oso polar, unos chimpancés, el Skunk Ape… y lo que hay bajo el mar. Y al final, los animales más raros de la guía del propio juego.",
     id="o02", mus=("tension", 1),
     shots=[S(None, "g:list", title="EL SAFARI", subt="Así va el vídeo",
              items=["Caimanes y cocodrilos", "El loro del contrabando", "Un oso polar", "Los chimpancés", "El Skunk Ape", "Bajo el mar"],
              cues=["caimanes", "el loro", "el oso polar", "unos chimpancés", "el Skunk Ape", "bajo el mar"])], sfx=[])

# ================================================================ 1. CAIMANES Y COCODRILOS
beat("Empezamos por lo más típico de Florida. En GTA 6 hay caimanes y cocodrilos, y no es un capricho: el sur de Florida es el único lugar del mundo donde los dos conviven en libertad. Lo dicen la Comisión de Pesca y Vida Silvestre de Florida y el Servicio Geológico de Estados Unidos.",
     id="c1a", chapter=(1, "CAIMANES Y COCODRILOS"), mus=("nature", 2),
     shots=[X(Q, 140.3), C("el sur de Florida", "El sur de Florida es el único lugar del mundo donde caimanes y cocodrilos conviven en libertad.", "FWC · USGS")],
     sfx=[("w:el único lugar", "stamp", 0.4)])
beat("El cocodrilo americano aguanta mejor el agua salada que el caimán, y el juego lo sabe: en su propia guía de animales, lo describe como el reptil más grande de Leonida, más cómodo en el agua salada que un caimán.",
     id="c1b", mus=("nature", 2),
     shots=[X(Q, 145.5), C("en su propia guía", "«El cocodrilo americano es el reptil más grande de Leonida. Más cómodo en agua salada que un caimán…»", "LA GUÍA DE ANIMALES DEL JUEGO")],
     sfx=[])
beat("Y tiene un comportamiento curioso: si dejas a alguien inconsciente junto a un cocodrilo, no le hace ni caso… mientras no se mueva. Cuando se despierta, la cosa cambia. Fíjate en el hocico, manchado de sangre.",
     id="c1c", mus=("nature", 3),
     shots=[X(Q, 131.9), XA("Fíjate en el hocico", Q, 152.4)],
     sfx=[("w:hocico", "impact", 0.45)])
beat("Y no solo van a por la gente. Por Leonida es fácil cruzarse con animales peleándose entre ellos; eso sí, si los asustas, salen corriendo.",
     id="c1e", mus=("nature", 2),
     shots=[X(Q, 126.4)], sfx=[])
beat("El juego también tiene un caimán albino, muy poco común. En la vida real son rarísimos: según el parque Wild Florida, se calcula que hay entre cien y doscientos en todo el mundo.",
     id="c1d", mus=("nature", 1),
     shots=[C(None, "«Caimán americano albino: una variante poco común, vista de vez en cuando en los humedales de Leonida.»", "LA GUÍA DE ANIMALES DEL JUEGO"),
            C("En la vida real", "Entre 100 y 200 caimanes albinos en todo el mundo, según las estimaciones.", "WILD FLORIDA")],
     sfx=[("w:entre cien y doscientos", "ding", 0.4)])

# ================================================================ 2. EL LORO DEL CONTRABANDO
beat("Ahora, un secreto que pocos han visto. A medida que avanzas, por todo el mapa van apareciendo guaridas de bandas. Una de las primeras, en el pueblo de Jason, es una operación ilegal de contrabando de animales. Y hay un detalle: si te paras a escuchar al loro, te da una pista para encontrar más botín.",
     id="c2a", chapter=(2, "EL LORO DEL CONTRABANDO"), mus=("mystery", 2),
     shots=[X(Q, 96.8), XA("si te paras a escuchar", Q, 108.0)],
     sfx=[("w:loro", "ding", 0.4)])
beat("Esto tampoco es inventado. En 2023, en el aeropuerto de Miami, una bolsa empezó a piar. Dentro había veintinueve huevos de loro de contrabando, de un viajero que llegaba de Nicaragua. Veinticuatro polluelos salieron adelante. Y según un profesor de la Universidad Internacional de Florida, esa ruta de tráfico desde Centroamérica funciona desde hace años.",
     id="c2b", mus=("mystery", 2),
     shots=[C(None, "Aeropuerto de Miami, 2023: una bolsa que piaba escondía 29 huevos de loro de contrabando.", "CBS NEWS"),
            C("Veinticuatro polluelos", "24 polluelos sobrevivieron. La ruta del tráfico desde Centroamérica funciona desde hace años.", "CBS NEWS · FIU")],
     sfx=[("w:piar", "pop", 0.4)])
beat("Y ojo con los perros: si insultas a alguien que pasea al suyo, el perro sale a defenderlo. Aunque no todos son tan fieros: si encuentras la casa de Navidad, busca a su perro. Va vestido para la ocasión… y se deja acariciar.",
     id="c2c", mus=("mystery", 1),
     shots=[X(Q, 114.0), XA("si encuentras la casa", Q, 491.9), XA("busca a su perro", Q, 495.8)], sfx=[("w:defenderlo", "hit", 0.4)])

# ================================================================ 3. EL OSO POLAR
beat("Y ahora, lo más absurdo. Es una de esas escenas que te encuentras por casualidad: en una autopista de Leonida, el tráfico está parado y un grupo de manifestantes rodea un camión con carteles: «¡Liberad al oso!».",
     id="c3a", chapter=(3, "EL OSO POLAR"), mus=("tension", 2),
     shots=[X(M, 2.0), XA("con carteles", M, 13.0)],
     sfx=[("w:«¡Liberad", "stamp", 0.45)])
beat("Corean sin parar «¡Abrid la trampa!», y dicen que vienen a liberar a su «hermana osa» de su cárcel con ruedas. El camión es de los servicios de animales de Leonida, y lleva animales vivos. Los manifestantes te piden que rompas el candado… y dentro hay un oso polar.",
     id="c3b", mus=("tension", 2),
     shots=[X(M, 52.0), XA("te piden que rompas", M, 76.0), XA("y dentro hay", M, 112.0)],
     sfx=[("w:oso polar", "impact", 0.5)])
beat("Ya te imaginas cómo acaba: el oso no distingue entre opresores y libertadores. Y uno de los manifestantes, en el suelo, todavía grita que el dolor físico no es nada comparado con el de la opresión.",
     id="c3c", mus=("storm", 2),
     shots=[X(M, 128.0), XA("Y uno de los manifestantes", M, 141.0)],
     sfx=[])
beat("Un oso polar en Florida es pura ficción. Allí el oso salvaje es el oso negro, que también está en la guía del juego: en Florida, la Comisión de Pesca y Vida Silvestre contó unos cuatro mil en su último recuento, de 2015.",
     id="c3d", mus=("tension", 1),
     shots=[C(None, "El oso de Florida es el oso negro americano, y también está en la guía de caza del juego.", "LO REAL"),
            C("en su último recuento", "Unos 4.000 osos negros adultos en Florida (recuento de 2014-2015).", "FWC")],
     sfx=[])
beat("Y en Florida, tener uno no es tan fácil: los osos, los grandes felinos y los grandes primates, como los chimpancés, son animales de clase uno, la categoría más restringida para tenerlos en cautividad.",
     id="c3e", mus=("tension", 1),
     shots=[C(None, "Clase I: osos, grandes felinos y grandes primates. La categoría más restringida para tenerlos en cautividad en Florida.", "COMISIÓN DE PESCA Y VIDA SILVESTRE DE FLORIDA")],
     sfx=[])

# ================================================================ 4. LOS CHIMPANCÉS
beat("Los activistas de los animales tienen hasta su propio grupo en GTA 6: Dodo Rising. Los encuentras en una red social del móvil.",
     id="c4a", chapter=(4, "LOS CHIMPANCÉS"), mus=("tropical", 2),
     shots=[X(O, 256.2)], sfx=[("w:Dodo Rising", "stamp", 0.45)])
beat("Protestan contra un santuario de chimpancés cerca del aeropuerto de Vice City… y te reclutan para colarte de noche y sacar a los monos. Y no es su única misión: después vienen muchas más con otros miembros del grupo, a cuál más rara.",
     id="c4b", mus=("tropical", 2),
     shots=[X(O, 269.2), XA("y te reclutan", O, 282.0), XA("para colarte de noche", O, 295.0)],
     sfx=[])
beat("El nombre tiene guasa: el dodo es el ave que se extinguió en el siglo diecisiete. Y lo del santuario también tiene su versión real: en Fort Pierce, en Florida, está Save the Chimps, que se presenta como el mayor santuario de chimpancés del mundo, con chimpancés rescatados de laboratorios, del espectáculo y del comercio de mascotas.",
     id="c4c", mus=("tropical", 1),
     shots=[C(None, "El dodo: el ave de la isla Mauricio que se extinguió en el siglo XVII.", "LO REAL"),
            C("en Fort Pierce", "Save the Chimps (Fort Pierce, Florida): chimpancés rescatados de laboratorios, del espectáculo y del comercio de mascotas.", "LO REAL")],
     sfx=[])

# ================================================================ LLAMADA A MITAD
beat("Si te está gustando este safari, dale like y suscríbete a Sal y Asfalto. Que ahora viene el bicho más buscado de Florida.",
     id="cta", cta=True, mus=("mystery", 1),
     shots=[X(U, 6.0)], sfx=[("w:dale like", "ding", 0.45), ("w:suscríbete", "pop", 0.45)])

# ================================================================ 5. EL SKUNK APE
beat("Si navegas por los humedales de Grassrivers, puede que oigas unos aullidos que ponen los pelos de punta. Si sigues el olor de un ciervo muerto, llegas a un tótem que parece sacado de la serie True Detective… y te desmayas. Lo último que ves son unas piernas peludas.",
     id="c5a", chapter=(5, "EL SKUNK APE"), mus=("mystery", 2),
     shots=[X(O, 67.0), XA("Si sigues el olor", O, 79.2), XA("Lo último que ves", O, 94.4)],
     sfx=[("w:aullidos", "riser", 0.35), ("w:piernas", "impact", 0.5)])
beat("Por Key Lento hay carteles que preguntan: «¿Has visto al Skunk Ape?», con un número de teléfono. Llamas a Kirk… y quedas con él de noche.",
     id="c5b", mus=("mystery", 2),
     shots=[X(O, 103.8), XA("Llamas al número", O, 114.0), XA("y quedas con él", O, 130.2)],
     sfx=[("w:Skunk Ape", "stamp", 0.45)])
beat("El Skunk Ape es el Bigfoot de Florida: una leyenda de los pantanos sobre un simio enorme que, dicen, apesta. En Ochopee, junto a los Everglades, hay hasta un Cuartel General de Investigación del Skunk Ape. Lo lleva Dave Shealy, que asegura que lo vio por primera vez en 1974, con diez años.",
     id="c5c", mus=("mystery", 2),
     shots=[C(None, "El Skunk Ape: el «Bigfoot» de los pantanos de Florida.", "LA LEYENDA"),
            C("En Ochopee", "Skunk Ape Research Headquarters (Ochopee, Florida). Dave Shealy dice que lo vio por primera vez en 1974, con 10 años.", "LO REAL")],
     sfx=[])
beat("Eso sí: nadie ha demostrado que exista. Los expertos suelen explicar los avistamientos como animales que la gente confunde, y alguna grabación famosa parece, sin más, un hombre disfrazado de mono.",
     id="c5e", mus=("mystery", 1),
     shots=[X(O, 100.4)], sfx=[])
beat("Y no es el primer Bigfoot de Rockstar: en GTA 5, al completar el juego al cien por cien, se desbloqueaba The Last One, una cacería del Pie Grande.",
     id="c5d", mus=("mystery", 1),
     shots=[C(None, "GTA 5: «The Last One», la cacería del Pie Grande que se desbloquea al 100 %.", "OTRO JUEGO DE ROCKSTAR")],
     sfx=[("w:The Last One", "ding", 0.4)])

# ================================================================ 6. BAJO EL MAR
beat("Para terminar el safari, bajamos al mar. En una despedida de soltero, Jason lleva a unos amigos a bucear hasta un barco hundido. La única regla: no separarse nunca del compañero.",
     id="c6a", chapter=(6, "BAJO EL MAR"), mus=("nature", 2),
     shots=[X(U, 24.0), XA("a bucear", U, 84.0)], sfx=[])
beat("Abajo hay arrecifes, bancos de peces y medusas. «¿Es de las que pican?», pregunta uno. Otro de los amigos se muere de ganas de tocarlas… aunque sabe que no debe.",
     id="c6b", mus=("nature", 2),
     shots=[X(U, 118.0), XA("Otro de los amigos", U, 140.0)], sfx=[])
beat("Y ese paisaje también tiene su versión real: frente a los Cayos de Florida está el único arrecife de coral de barrera vivo de los Estados Unidos continentales, según la NOAA. Mide más de quinientos kilómetros.",
     id="c6f", mus=("nature", 1),
     shots=[X(U, 160.0), C("según la NOAA", "Florida: el único arrecife de coral de barrera vivo de los Estados Unidos continentales. Más de 560 km.", "NOAA")],
     sfx=[])
beat("Claro que nadie hace caso. En el barco hundido, uno de ellos se mete donde no debe buscando un tesoro, se queda atrapado… y sale sangrando.",
     id="c6e", mus=("tension", 2),
     shots=[X(U, 300.0), XA("se queda atrapado", U, 325.0), XA("y sale sangrando", U, 398.0)], sfx=[("w:sangrando", "hit", 0.4)])
beat("Con sangre en el agua, aparece un tiburón, y toca defenderse con el fusil submarino.",
     id="c6c", mus=("storm", 3),
     shots=[X(U, 440.0)], sfx=[("w:tiburón", "impact", 0.5)])
beat("En la vida real, Florida es la capital mundial de las mordeduras de tiburón: en 2024 registró catorce ataques no provocados, el treinta por ciento de todos los del mundo, según el Archivo Internacional de Ataques de Tiburón. Y más de la mitad, en un solo condado: Volusia.",
     id="c6d", mus=("nature", 1),
     shots=[C(None, "Florida, 2024: 14 mordeduras de tiburón no provocadas, el 30 % de todas las del mundo.", "ISAF · MUSEO DE HISTORIA NATURAL DE FLORIDA"),
            C("Y más de la mitad", "8 de las 14, en el condado de Volusia.", "ISAF")],
     sfx=[("w:catorce", "ding", 0.4)])

# ================================================================ 7. LA GUÍA DEL JUEGO
beat("Y ahora, los más raros de todos. El juego tiene una guía de animales para cazar y estudiar, que hasta te recomienda qué arma usar con cada uno para no estropear la pieza. Y en ella hay ejemplares de lo más extraño.",
     id="c7a", chapter=(7, "LOS MÁS RAROS DE LA GUÍA"), mus=("tropical", 2),
     shots=[C(None, "Una guía de animales para cazar y estudiar, con el arma recomendada para no estropear la pieza.", "LA GUÍA DE ANIMALES DEL JUEGO")], sfx=[])
beat("Una iguana azul eléctrico, a la que le faltan los pigmentos rojos y amarillos. Una pantera negra… aunque en Florida nunca se ha documentado una pantera negra de verdad.",
     id="c7b", mus=("tropical", 2),
     shots=[C(None, "«Iguana azul axántica: le falta el pigmento rojo y amarillo, y por eso es de un azul eléctrico.»", "LA GUÍA DE ANIMALES DEL JUEGO"),
            C("Una pantera negra", "Pantera negra de Leonida… En Florida nunca se ha documentado una pantera negra.", "LO REAL")],
     sfx=[])
beat("Un varano del Nilo y un caimán de anteojos, que en Florida son especies invasoras de verdad: tienen poblaciones que se reproducen en el sur del estado.",
     id="c7c", mus=("tropical", 2),
     shots=[C(None, "Varano del Nilo y caimán de anteojos: invasores reales, con poblaciones que se reproducen en el sur de Florida.", "FWC · UNIVERSIDAD DE FLORIDA")],
     sfx=[])
beat("Y un gato, el Bullworth de pelo largo. Bullworth es el internado de Bully, otro juego de Rockstar, de 2006.",
     id="c7d", mus=("tropical", 1),
     shots=[C(None, "«Bullworth de pelo largo»: Bullworth es el internado de Bully (Rockstar, 2006).", "OTRO JUEGO DE ROCKSTAR")],
     sfx=[("w:Bully", "ding", 0.4)])
beat("Y el manatí, que según la guía del juego no tiene depredadores naturales. En la vida real, tampoco: sus mayores amenazas son humanas, empezando por los choques con las lanchas.",
     id="c7e", mus=("tropical", 1),
     shots=[C(None, "«Manatí de Leonida: grande, lento y sin defensas… y, sorprendentemente, sin depredadores naturales.»", "LA GUÍA DE ANIMALES DEL JUEGO"),
            C("En la vida real", "Las mayores amenazas del manatí en Florida son humanas, como los choques con embarcaciones.", "FWC")],
     sfx=[])

# ================================================================ CIERRE
beat("Repasemos: caimanes y cocodrilos como en el sur de Florida, el loro del contrabando, un oso polar que nadie debió soltar, los chimpancés de Dodo Rising, el Skunk Ape… y el tiburón.",
     id="r0a", mus=("tropical", 1),
     shots=[S(None, "g:list", title="EL SAFARI", subt="Lo que hemos visto",
              items=["Caimanes y cocodrilos", "El loro del contrabando", "Un oso polar", "Los chimpancés", "El Skunk Ape", "El tiburón"],
              cues=["caimanes", "el loro", "un oso polar", "los chimpancés", "el Skunk Ape", "el tiburón"])], sfx=[])
beat("¿Cuál es el animal más raro que te has encontrado en Leonida? Cuéntamelo en los comentarios. Y si quieres más secretos, tienes nuestro vídeo de Niko Bellic en el canal, y un montón de Shorts con detalles que casi nadie ha contado. Suscríbete a Sal y Asfalto, y nos vemos en el próximo.",
     id="r01", mus=("tropical", 1), hold=0.6,
     shots=[C(None, "¿Cuál es el animal más raro que te has encontrado en Leonida?", "ESCRÍBELO EN LOS COMENTARIOS"), S("Suscríbete", "g:subscribe")],
     sfx=[("w:Suscríbete", "pop", 0.45)])
beat("", dur=21.0, mus=("tropical", 1), id="end", shots=[S(None, "g:end")], trans="fade")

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
        y = audio.compose(sg["style"], dur, energy=en, seed=9300 + 17 * i, key_shift=0)
        L = len(y); s = int(a0 * audio.SR)
        fi = int((xf if i else 0.05) * audio.SR); y[:fi] *= np.linspace(0, 1, fi)[:, None] ** 1.2
        fo = int(xf * audio.SR)
        if i + 1 < len(segs) and L > fo: y[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.2
        e = min(n, s + L); out[s:e] += y[: e - s]
    return out / (np.abs(out).max() + 1e-9) * 0.8

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOLDER = "VIDEO_LARGO_7_GTA6_ANIMALES"
for _d in ("trabajo", "trabajo/audio"):
    os.makedirs(os.path.join(_ROOT, FOLDER, _d), exist_ok=True)
VIDEO = dict(id="an", folder=FOLDER, file="VIDEO_FINAL", res_dir="trabajo", theme="playa", credit=False,
             title="Los animales más raros de GTA 6 (y su historia real)",
             format="Largo (16:9, 1920×1080, 30 fps) · escenas reales del juego", music="tension", music_fn=music_fn,
             voice="host", beats=B, overlay=R.overlay, grade=None, music_gain=0.30, duck=0.22, duck_release=0.9, sfx_gain=0.5,
             expr_pick=dict(seeds=2, confs=[(0.6, 0.4), (0.7, 0.45)]),
             # sin subtítulos del juego (abajo) ni marcas de agua: zoom por fuente; MELOO con encuadre fijo (su marca va arriba a la derecha)
             mask={Q: (1.2, 1.24, 0.0), O: (1.2, 1.24, 0.0), U: (1.2, 1.24, 0.0), M: (1.35, 1.38, 0.25, 0.35)},
             max_tries=6, qa_metric="wer", qa_thr=1.0, drone_clean=True, trim_tail="energia", stems="trabajo/audio/pistas", trans=("cut", 0.0),
             final_codec="h264_hq", crf=18, x264_tune="film", size=(1920, 1080),
             names=dict(narr_wav="trabajo/audio/narracion_original.wav", narr_mp3="trabajo/NARRACION.mp3", srt="SUBTITULOS.srt",
                        script="trabajo/guion_con_tiempos.txt", thumb="MINIATURA.png"))
THUMB_MARK = None

def thumbnail(c):
    """Fotograma real del oso polar (o del cocodrilo) + «LOS ANIMALES MÁS RAROS DE GTA 6»."""
    import skia
    from gfx import draw_text, rect
    Wt, Ht = 1280, 720; base = os.path.join(_ROOT, FOLDER, "trabajo")
    R._bg(c, os.path.join(base, "miniatura_fondo.png"), 0, 0, Wt, Ht)
    g = skia.Paint(); g.setShader(skia.GradientShader.MakeLinear([(0, Ht), (0, Ht - 340)], [skia.Color(8, 6, 14, 245), skia.Color(8, 6, 14, 0)]))
    c.drawRect(skia.Rect.MakeXYWH(0, Ht - 340, Wt, 340), g)
    rect(c, 40, 36, 420, 64, "#F2C14E", 1, r=12); draw_text(c, "Y SU HISTORIA REAL", 250, 84, "anton", 44, "#14101E", 1, align="center", tracking=3)
    draw_text(c, "LOS ANIMALES MÁS RAROS", Wt / 2, Ht - 140, "anton", 104, "#FFFFFF", 1, align="center", tracking=2)
    draw_text(c, "DE GTA 6", Wt / 2, Ht - 40, "anton", 92, "#F2C14E", 1, align="center", tracking=4)
