# Control de la voz: guion frente a narración final (WER) — 50 detalles de GTA 6, del más obvio al más obsesivo

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1549 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 3 |
| **WER final** | **0.194%** (coincidencia 99.806%) |
| WER solo con Parakeet TDT v3 | 1.808% (28 errores) |
| WER solo con Whisper small | 3.551% (55 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.775% (12 errores en 1549 palabras, 35 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 25.0 dB · percentil 5 12.5 dB · mínimo -0.3 dB (1001 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

- 455.69 s · «En una tienda de segunda mano está «Key Lento», guiño a «Cayo Largo», el clásico de Humphrey Bogart de mil novecientos cuarenta y ocho.» → Parakeet: «En una tienda de segunda mano está Kilento, Guiño Cayo Largo, el clásico de Humphrey Vogart de 1948.» · Whisper: «En una tienda de segunda mano está Quilento, guiño cayo largo, el clásico de Humphrey Bogart de 1948.» · omisión: «a» → «— / —»
- 476.57 s · «En Brian's Marina hay un libro sobre Flaco Hernández, un pistolero de Red Dead Redemption 2.» → Parakeet: «En Bryant's Marina hay un libro sobre Flaco Hernández, un pistolero de Herbet Dead Redemption II.» · Whisper: «En "Brayas Marina" hay un libro sobre flaco Hernández, un pistolero de Herbet de Redemption 2.» · sustitución: «red» → «herbet / herbet»
- 621.78 s · «Esos son los cincuenta.» → Parakeet: «Eso son los 50.» · Whisper: «Eso son los 50.» · sustitución: «esos» → «eso / eso»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 47.92 s · «garra» = «gara» | «garra» = «gara»
- 384.8 s · «volquetes» = «bolquetes»
- 455.69 s · «bogart» = «vogart»
- 463.54 s · «gorra» = «gora» | «gorra» = «gora»
- 496.88 s · «cassidy» = «cassidi» | «cassidy» = «cacidy»
- 561.84 s · «billar» = «villar»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 152.64 s · «en tren» = «entre en»
- 240.14 s · «sale en» = «salen»
- 242.38 s · «en rojo» = «enrojo»
- 317.31 s · «parabrisas» = «para brisas»
- 354.94 s · «nadando» = «nada ando»
- 393.44 s · «a uno» = «aun no»
- 529.75 s · «vive en» = «viven»
- 555.42 s · «dejan vetas» = «de jambetas»
- 564.55 s · «moja hasta» = «mojasta»
- 577.64 s · «deforma» = «de forma»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.1 | 20.24 | 62 | 1 | 1 | 0 |  |
| 23.41 | 43.72 | 45 | 0 | 0 | 0 |  |
| 44.04 | 64.39 | 46 | 0 | 1 | 0 |  |
| 64.25 | 74.66 | 18 | 0 | 0 | 0 |  |
| 77.17 | 92.44 | 40 | 0 | 0 | 0 |  |
| 93.22 | 111.25 | 30 | 2 | 1 | 0 |  |
| 111.26 | 129.4 | 50 | 1 | 1 | 1 | inserción: «» → «te / te» |
| 129.01 | 145.38 | 37 | 1 | 3 | 1 | sustitución: «adentro» → «dentro / dentro» |
| 145.5 | 161.56 | 37 | 1 | 1 | 0 |  |
| 164.59 | 179.5 | 35 | 0 | 1 | 0 |  |
| 180.12 | 200.07 | 40 | 0 | 0 | 0 |  |
| 205.14 | 223.49 | 48 | 0 | 2 | 0 |  |
| 224.35 | 242.48 | 58 | 0 | 2 | 0 |  |
| 242.18 | 261.72 | 53 | 2 | 0 | 0 |  |
| 261.44 | 278.0 | 46 | 0 | 0 | 0 |  |
| 278.2 | 291.43 | 34 | 0 | 0 | 0 |  |
| 291.49 | 311.97 | 47 | 1 | 0 | 0 |  |
| 312.07 | 324.06 | 23 | 0 | 0 | 0 |  |
| 324.26 | 340.93 | 43 | 0 | 0 | 0 |  |
| 340.74 | 354.8 | 36 | 0 | 0 | 0 |  |
| 354.74 | 375.25 | 58 | 0 | 0 | 0 |  |
| 375.75 | 395.44 | 53 | 0 | 0 | 0 |  |
| 398.5 | 413.72 | 40 | 0 | 0 | 0 |  |
| 413.75 | 431.11 | 45 | 1 | 0 | 0 |  |
| 431.72 | 446.85 | 31 | 0 | 1 | 0 |  |
| 447.06 | 463.04 | 46 | 1 | 1 | 0 |  |
| 463.34 | 483.16 | 55 | 4 | 12 | 2 | sustitución: «ventilation» → «son / ventileysson» | sustitución: «red» → «herbet / herbet» |
| 482.61 | 502.32 | 58 | 8 | 7 | 6 | sustitución: «love» → «l / —» | sustitución: «fist» → «office / lofiz» | sustitución: «vice» → «de / —» | sustitución: «city» → «vaisity / bicyty» | omisión: «vice» → «— / —» | sustitución: «city» → «vysity / bicyty» |
| 502.62 | 522.11 | 53 | 0 | 2 | 0 |  |
| 522.12 | 541.79 | 60 | 2 | 2 | 2 | sustitución: «gta» → «a / a» | inserción: «» → «g / gente» |
| 541.99 | 561.36 | 48 | 1 | 0 | 0 |  |
| 561.64 | 576.73 | 45 | 0 | 1 | 0 |  |
| 577.44 | 596.64 | 53 | 0 | 0 | 0 |  |
| 597.29 | 617.73 | 57 | 0 | 0 | 0 |  |
| 621.58 | 629.03 | 19 | 0 | 2 | 0 |  |
