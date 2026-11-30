# Control de la voz: guion frente a narración final (WER) — Los animales más raros de GTA 6 (y su historia real)

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1534 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 1 |
| **WER final** | **0.065%** (coincidencia 99.935%) |
| WER solo con Parakeet TDT v3 | 1.108% (17 errores) |
| WER solo con Whisper small | 3.651% (56 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.261% (4 errores en 1534 palabras, 31 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 1 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 22.4 dB · percentil 5 10.5 dB · mínimo -0.1 dB (962 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

- 228.4 s · «Protestan contra un santuario de chimpancés cerca del aeropuerto de Vice City… y te reclutan para colarte de noche y sacar a los monos.» → Parakeet: «Protestan contra un santuario de chimpancés cerca del aeropuerto de Bay City y te reclutan para colarte de noche y sacar a los monos.» · Whisper: «Protestan contra un santuario de chimpancés cerca del aeropuerto de Báit City y te reclutan para colarte de noche y sacar a los monos.» · sustitución: «vice» → «bay / bait»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 114.04 s · «piar» = «pillar»
- 162.04 s · «osa» = «oza»
- 276.79 s · «ciervo» = «siervo» | «ciervo» = «siervo»
- 328.3 s · «caceria» = «caseria»
- 358.41 s · «noaa» = «noah» | «cayos» = «callos»
- 402.2 s · «volusia» = «bolucia» | «volusia» = «volucia»
- 409.82 s · «caza» = «casa» | «caza» = «casa»
- 415.48 s · «ciervos» = «siervos» | «coges» = «cojes» | «ciervos» = «siervos»
- 420.32 s · «caza» = «casa» | «caza» = «casa»
- 470.38 s · «varano» = «barano» | «varano» = «barano»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 28.44 s · «loro de» = «lorode»
- 53.29 s · «dicen» = «dice en»
- 87.35 s · «albino» = «al vino» | «albino» = «al vino»
- 140.84 s · «busca a» = «busca» | «busca a» = «busca»
- 160.18 s · «al oso» = «aloso»
- 271.19 s · «grassrivers» = «grass rivers» | «grassrivers» = «grass rivers»
- 427.12 s · «dispara a» = «dispara»
- 431.79 s · «minigolf» = «mini golf» | «minigolf» = «mini golf»
- 523.23 s · «asfalto» = «a asfalto»

## Términos clave


- 228.4 s · «vice» en «Protestan contra un santuario de chimpancés cerca del aeropuerto de Vice City… y te reclutan para colarte de noche y sacar a los monos.»

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.35 | 19.64 | 55 | 0 | 0 | 0 |  |
| 19.67 | 38.97 | 60 | 0 | 0 | 0 |  |
| 38.72 | 59.16 | 65 | 0 | 0 | 0 |  |
| 59.13 | 79.5 | 69 | 0 | 5 | 0 |  |
| 78.96 | 97.06 | 53 | 0 | 3 | 0 |  |
| 97.02 | 113.93 | 52 | 0 | 0 | 0 |  |
| 113.84 | 128.01 | 33 | 2 | 2 | 0 |  |
| 127.44 | 145.46 | 54 | 1 | 1 | 1 | sustitución: «pasea» → «pase / pase» |
| 145.28 | 161.88 | 46 | 0 | 0 | 0 |  |
| 161.84 | 177.5 | 49 | 1 | 0 | 0 |  |
| 177.47 | 192.29 | 44 | 0 | 0 | 0 |  |
| 192.11 | 203.79 | 37 | 0 | 4 | 0 |  |
| 207.97 | 228.25 | 57 | 1 | 0 | 0 |  |
| 228.2 | 248.71 | 59 | 4 | 2 | 2 | omisión: «vice» → «— / —» | sustitución: «city» → «vaisity / baisiti» |
| 248.58 | 268.36 | 55 | 0 | 1 | 0 |  |
| 268.14 | 287.41 | 58 | 0 | 2 | 0 |  |
| 287.27 | 307.36 | 65 | 2 | 13 | 0 |  |
| 307.34 | 327.67 | 52 | 1 | 0 | 0 |  |
| 328.1 | 348.06 | 57 | 1 | 2 | 1 | sustitución: «cien» → «ciento / ciento» |
| 348.01 | 358.21 | 30 | 0 | 1 | 0 |  |
| 358.21 | 373.27 | 41 | 0 | 2 | 0 |  |
| 372.89 | 385.38 | 36 | 0 | 0 | 0 |  |
| 385.36 | 403.95 | 50 | 1 | 3 | 0 |  |
| 403.94 | 420.17 | 43 | 0 | 0 | 0 |  |
| 420.12 | 436.44 | 48 | 0 | 1 | 0 |  |
| 436.31 | 456.02 | 59 | 2 | 0 | 0 |  |
| 455.74 | 470.32 | 38 | 0 | 0 | 0 |  |
| 470.18 | 487.08 | 49 | 0 | 0 | 0 |  |
| 487.07 | 497.7 | 30 | 0 | 1 | 0 |  |
| 497.65 | 515.88 | 53 | 0 | 4 | 0 |  |
| 515.59 | 527.43 | 37 | 2 | 0 | 0 |  |
