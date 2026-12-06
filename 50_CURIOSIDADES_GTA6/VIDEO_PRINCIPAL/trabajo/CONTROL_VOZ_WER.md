# Control de la voz: guion frente a narración final (WER) — 50 detalles de GTA 6, del más obvio al más obsesivo

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1557 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 1.220% (19 errores) |
| WER solo con Whisper small | 3.918% (61 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.578% (9 errores en 1557 palabras, 34 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 25.0 dB · percentil 5 12.0 dB · mínimo 1.5 dB (1004 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 47.92 s · «garra» = «gara» | «garra» = «gara»
- 384.55 s · «volquetes» = «bolquetes» | «volquetes» = «bolquetes»
- 457.1 s · «bogart» = «vogart»
- 464.95 s · «gorra» = «gora»
- 498.29 s · «cassidy» = «cassidi» | «cassidy» = «cacidy»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 153.44 s · «en tren» = «entre en»
- 240.93 s · «sale en» = «salen»
- 243.17 s · «en rojo» = «enrojo»
- 320.27 s · «ojo si» = «ojos y» | «parabrisas» = «para brisas»
- 340.56 s · «a algunos» = «algunos»
- 355.45 s · «nadando» = «nada ando»
- 393.55 s · «a uno» = «aun no»
- 531.16 s · «vive en» = «viven»
- 556.83 s · «dejan vetas» = «de jambetas»
- 565.96 s · «moja hasta» = «mojasta»
- 579.04 s · «deforma» = «de forma»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.1 | 20.24 | 62 | 1 | 1 | 0 |  |
| 23.41 | 43.72 | 45 | 0 | 0 | 0 |  |
| 44.04 | 64.39 | 46 | 0 | 1 | 0 |  |
| 64.25 | 75.46 | 19 | 2 | 0 | 0 |  |
| 77.97 | 93.24 | 40 | 0 | 0 | 0 |  |
| 94.02 | 112.05 | 30 | 1 | 1 | 0 |  |
| 112.06 | 130.19 | 50 | 1 | 1 | 1 | inserción: «» → «te / te» |
| 129.8 | 146.17 | 37 | 1 | 3 | 1 | sustitución: «adentro» → «dentro / dentro» |
| 146.3 | 162.35 | 37 | 1 | 1 | 0 |  |
| 165.38 | 180.29 | 35 | 0 | 0 | 0 |  |
| 180.92 | 200.87 | 40 | 0 | 0 | 0 |  |
| 205.94 | 224.29 | 48 | 0 | 2 | 0 |  |
| 225.15 | 243.27 | 58 | 0 | 2 | 0 |  |
| 242.97 | 262.52 | 53 | 3 | 4 | 0 |  |
| 262.23 | 278.8 | 46 | 1 | 0 | 0 |  |
| 279.0 | 294.46 | 35 | 0 | 1 | 0 |  |
| 294.45 | 314.93 | 47 | 1 | 0 | 0 |  |
| 315.03 | 335.17 | 42 | 1 | 2 | 1 | sustitución: «kreekcraft» → «cricraft / clickcraft» |
| 335.09 | 355.32 | 61 | 1 | 1 | 0 |  |
| 355.25 | 375.3 | 59 | 1 | 5 | 1 | sustitución: «consiguio» → «consigo / consigio» |
| 375.5 | 395.55 | 54 | 2 | 2 | 0 |  |
| 398.61 | 414.52 | 42 | 0 | 0 | 0 |  |
| 414.65 | 432.52 | 46 | 0 | 3 | 0 |  |
| 433.13 | 448.26 | 31 | 0 | 1 | 0 |  |
| 448.47 | 464.44 | 46 | 2 | 2 | 0 |  |
| 464.75 | 484.57 | 55 | 4 | 11 | 2 | sustitución: «ventilation» → «son / ventileysson» | sustitución: «red» → «herbet / herbet» |
| 484.02 | 503.73 | 58 | 8 | 4 | 3 | sustitución: «love» → «l / —» | sustitución: «fist» → «office / lofiz» | sustitución: «gta» → «deje / gt» |
| 504.03 | 523.52 | 53 | 0 | 1 | 0 |  |
| 523.53 | 543.2 | 60 | 1 | 2 | 0 |  |
| 543.4 | 562.77 | 48 | 0 | 0 | 0 |  |
| 563.05 | 578.14 | 45 | 1 | 1 | 0 |  |
| 578.84 | 598.05 | 53 | 0 | 0 | 0 |  |
| 598.7 | 619.14 | 57 | 0 | 0 | 0 |  |
| 622.99 | 630.44 | 19 | 0 | 2 | 0 |  |
