# Control de la voz: guion frente a narración final (WER) — ¿Quién mató al presidente de GTA 6? El caso Russo

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1624 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 1 |
| **WER final** | **0.062%** (coincidencia 99.938%) |
| WER solo con Parakeet TDT v3 | 2.155% (35 errores) |
| WER solo con Whisper small | 4.002% (65 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.185% (3 errores en 1624 palabras, 38 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 23.2 dB · percentil 5 9.8 dB · mínimo -3.4 dB (1086 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

- 429.18 s · «Y al bajar la escalera, un cartel: sitio negro de la IAA.» → Parakeet: «Y al bajar la escalera un cartel Sitio negro de la Yar.» · Whisper: «y al bajar la escalera un cartel sitio negro de la llave.» · sustitución: «iaa» → «yar / llave»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 246.78 s · «corrugada» = «corugada»
- 336.03 s · «iaa» = «ia»
- 344.38 s · «bese» = «vese»
- 353.01 s · «lampedusa» = «lampeduza»
- 444.65 s · «hangar» = «angar»
- 490.21 s · «iaa» = «ia» | «iaa» = «ia»
- 496.97 s · «asunto» = «assunto»
- 513.81 s · «billar» = «villar»
- 622.19 s · «cia» = «silla»
- 695.26 s · «cia» = «silla»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 178.22 s · «tocar rumba» = «tocarrumba»
- 324.23 s · «iaa» = «ia a»
- 344.38 s · «acerca a» = «acerca» | «acerca a» = «acerca»
- 398.0 s · «e es» = «es»
- 419.32 s · «suroeste» = «su roeste»
- 541.02 s · «northwoods» = «north woods»
- 560.93 s · «northwoods» = «north woods»
- 581.7 s · «gafas amarillas» = «gafa samarillas»
- 600.6 s · «acertijos» = «hacer tijos»
- 610.59 s · «entrenaba» = «entrenaba a»
- 622.19 s · «mkultra» = «mk ultra»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 7.65 | 25.43 | 47 | 2 | 7 | 1 | sustitución: «oval» → «oal / al» |
| 25.58 | 43.18 | 43 | 2 | 0 | 0 |  |
| 43.03 | 58.68 | 40 | 0 | 0 | 0 |  |
| 58.58 | 78.51 | 52 | 0 | 0 | 0 |  |
| 79.78 | 99.45 | 57 | 0 | 0 | 0 |  |
| 99.31 | 117.58 | 40 | 1 | 2 | 0 |  |
| 117.6 | 132.99 | 36 | 0 | 1 | 0 |  |
| 132.7 | 146.28 | 28 | 0 | 0 | 0 |  |
| 151.14 | 167.46 | 41 | 1 | 2 | 0 |  |
| 167.61 | 186.59 | 48 | 0 | 3 | 0 |  |
| 186.36 | 204.77 | 45 | 0 | 2 | 0 |  |
| 212.32 | 230.81 | 49 | 0 | 1 | 0 |  |
| 230.5 | 250.43 | 42 | 0 | 2 | 0 |  |
| 256.92 | 275.88 | 51 | 1 | 0 | 0 |  |
| 276.29 | 296.71 | 36 | 0 | 3 | 0 |  |
| 296.97 | 312.6 | 31 | 1 | 0 | 0 |  |
| 324.03 | 341.6 | 48 | 0 | 0 | 0 |  |
| 341.78 | 361.91 | 66 | 3 | 3 | 2 | sustitución: «el» → «la / la» | sustitución: «lampedusa» → «pedusa / empedusa» |
| 362.07 | 382.21 | 45 | 0 | 4 | 0 |  |
| 382.03 | 398.0 | 36 | 0 | 0 | 0 |  |
| 397.8 | 409.52 | 36 | 6 | 1 | 0 |  |
| 410.08 | 429.47 | 41 | 1 | 1 | 0 |  |
| 428.98 | 447.0 | 34 | 1 | 0 | 0 |  |
| 447.41 | 464.92 | 21 | 1 | 0 | 0 |  |
| 468.87 | 485.2 | 25 | 0 | 0 | 0 |  |
| 485.21 | 505.1 | 49 | 0 | 1 | 0 |  |
| 505.1 | 524.36 | 45 | 3 | 0 | 0 |  |
| 524.11 | 540.57 | 44 | 1 | 3 | 0 |  |
| 540.82 | 561.01 | 53 | 1 | 0 | 0 |  |
| 560.73 | 576.24 | 30 | 0 | 0 | 0 |  |
| 579.02 | 595.01 | 44 | 0 | 0 | 0 |  |
| 594.68 | 615.13 | 50 | 0 | 0 | 0 |  |
| 614.78 | 633.94 | 47 | 0 | 1 | 0 |  |
| 634.68 | 653.89 | 53 | 2 | 0 | 0 |  |
| 653.78 | 669.48 | 42 | 1 | 0 | 0 |  |
| 669.94 | 687.24 | 47 | 0 | 1 | 0 |  |
| 687.7 | 704.31 | 44 | 1 | 0 | 0 |  |
| 704.86 | 719.91 | 38 | 0 | 2 | 0 |  |
