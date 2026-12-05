# Control de la voz: guion frente a narración final (WER) — ¿Qué pasa si…? Puse a prueba GTA 6 con 4 experimentos

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 817 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 1.224% (10 errores) |
| WER solo con Whisper small | 4.896% (40 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.122% (1 errores en 817 palabras, 21 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 23.5 dB · percentil 5 11.4 dB · mínimo -4.5 dB (576 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 54.95 s · «kotaku» = «cotaku»
- 183.14 s · «verlo» = «berlo»
- 361.67 s · «cayo» = «callo»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 62.05 s · «superauto» = «super auto»
- 73.71 s · «al sedan» = «alcedan» | «al sedan» = «alcedan»
- 354.66 s · «hay una» = «ayuna»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.15 | 16.87 | 46 | 0 | 2 | 0 |  |
| 20.74 | 38.01 | 46 | 1 | 0 | 0 |  |
| 41.61 | 61.48 | 52 | 2 | 0 | 0 |  |
| 61.85 | 78.63 | 35 | 1 | 3 | 1 | sustitución: «infernus» → «infernos / inferno» |
| 78.31 | 98.42 | 38 | 2 | 0 | 0 |  |
| 99.23 | 118.26 | 41 | 0 | 0 | 0 |  |
| 117.98 | 137.25 | 35 | 0 | 6 | 0 |  |
| 137.21 | 156.29 | 26 | 0 | 0 | 0 |  |
| 156.08 | 173.68 | 46 | 0 | 0 | 0 |  |
| 174.3 | 191.75 | 41 | 0 | 0 | 0 |  |
| 195.73 | 215.32 | 53 | 0 | 0 | 0 |  |
| 215.31 | 231.27 | 32 | 0 | 0 | 0 |  |
| 237.63 | 256.69 | 52 | 2 | 1 | 0 |  |
| 256.55 | 273.81 | 42 | 0 | 1 | 0 |  |
| 274.04 | 292.92 | 44 | 1 | 0 | 0 |  |
| 294.07 | 313.25 | 29 | 0 | 1 | 0 |  |
| 312.81 | 330.85 | 22 | 0 | 1 | 0 |  |
| 330.94 | 350.27 | 46 | 1 | 1 | 0 |  |
| 350.22 | 367.8 | 39 | 2 | 0 | 0 |  |
| 368.04 | 388.26 | 31 | 0 | 9 | 0 |  |
| 387.81 | 396.55 | 21 | 0 | 2 | 0 |  |
