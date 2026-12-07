# Control de la voz: guion frente a narración final (WER) — 50 detalles de GTA 6, del más obvio al más obsesivo

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1549 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 3 |
| **WER final** | **0.194%** (coincidencia 99.806%) |
| WER solo con Parakeet TDT v3 | 1.872% (29 errores) |
| WER solo con Whisper small | 3.615% (56 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.775% (12 errores en 1549 palabras, 35 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 25.1 dB · percentil 5 13.1 dB · mínimo -0.6 dB (997 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

- 455.89 s · «En una tienda de segunda mano está «Key Lento», guiño a «Cayo Largo», el clásico de Humphrey Bogart de mil novecientos cuarenta y ocho.» → Parakeet: «En una tienda de segunda mano está Kilento, Guiño Cayo Largo, el clásico de Humphrey Vogart de 1948.» · Whisper: «En una tienda de segunda mano está Quilento, guiño cayo largo, el clásico de Humphrey Bogart de 1948.» · omisión: «a» → «— / —»
- 476.77 s · «En Brian's Marina hay un libro sobre Flaco Hernández, un pistolero de Red Dead Redemption 2.» → Parakeet: «En Bryant's Marina hay un libro sobre Flaco Hernández, un pistolero de Herbet Dead Redemption II.» · Whisper: «En "Brayas Marina" hay un libro sobre flaco Hernández, un pistolero de Herbet de Redemption 2.» · sustitución: «red» → «herbet / herbet»
- 621.98 s · «Esos son los cincuenta.» → Parakeet: «Eso son los 50.» · Whisper: «Eso son los 50.» · sustitución: «esos» → «eso / eso»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 47.92 s · «garra» = «gara» | «garra» = «gara»
- 455.89 s · «bogart» = «vogart»
- 463.74 s · «gorra» = «gora» | «gorra» = «gora»
- 497.08 s · «cassidy» = «cassidi» | «cassidy» = «cacidy»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 152.64 s · «en tren» = «entre en»
- 240.14 s · «sale en» = «salen»
- 242.38 s · «en rojo» = «enrojo»
- 317.31 s · «parabrisas» = «para brisas»
- 354.94 s · «nadando» = «nada ando»
- 529.95 s · «vive en» = «viven»
- 555.62 s · «dejan vetas» = «de jambetas»
- 564.75 s · «moja hasta» = «mojasta»
- 577.84 s · «deforma» = «de forma»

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
| 375.95 | 395.64 | 53 | 0 | 0 | 0 |  |
| 398.7 | 413.92 | 40 | 0 | 0 | 0 |  |
| 413.94 | 431.31 | 45 | 1 | 0 | 0 |  |
| 431.92 | 447.05 | 31 | 0 | 1 | 0 |  |
| 447.26 | 463.24 | 46 | 1 | 1 | 0 |  |
| 463.54 | 483.36 | 55 | 4 | 12 | 2 | sustitución: «ventilation» → «son / ventileysson» | sustitución: «red» → «herbet / herbet» |
| 482.81 | 502.52 | 58 | 8 | 7 | 6 | sustitución: «love» → «l / —» | sustitución: «fist» → «office / lofiz» | sustitución: «vice» → «de / —» | sustitución: «city» → «vaisity / bicyty» | omisión: «vice» → «— / —» | sustitución: «city» → «vysity / bicyty» |
| 502.82 | 522.31 | 53 | 0 | 2 | 0 |  |
| 522.32 | 541.99 | 60 | 2 | 2 | 2 | sustitución: «gta» → «a / a» | inserción: «» → «g / gente» |
| 542.19 | 561.56 | 48 | 1 | 0 | 0 |  |
| 561.84 | 576.93 | 45 | 0 | 1 | 0 |  |
| 577.64 | 596.84 | 53 | 0 | 0 | 0 |  |
| 597.49 | 617.93 | 57 | 0 | 0 | 0 |  |
| 621.78 | 629.23 | 19 | 0 | 2 | 0 |  |
