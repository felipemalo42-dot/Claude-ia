# Control de la voz: guion frente a narración final (WER) — Así quedó Jason tras comer 55.780 calorías en GTA 6

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 163 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 1 |
| **WER final** | **0.613%** (coincidencia 99.387%) |
| WER solo con Parakeet TDT v3 | 1.840% (3 errores) |
| WER solo con Whisper small | 6.135% (10 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.000% (0 errores en 163 palabras, 4 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 1 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 22.5 dB · percentil 5 8.2 dB · mínimo 1.3 dB (124 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **NO CUMPLE**.

## Diferencias que quedan (frase a frase)

- 70.62 s · «Y es solo una de cincuenta cosas de GTA 6.» → Parakeet: «Y es solo una de cincuenta cosas de G a seis.» · Whisper: «y es solo una de 50 cosas de GT-6.» · sustitución: «gta» → «a / gt»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 14.52 s · «perros» = «peros»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 9.63 s · «si no» = «sino»
- 55.22 s · «grasa al» = «grasal»

## Términos clave


- 70.62 s · «gta» en «Y es solo una de cincuenta cosas de GTA 6.»

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.1 | 19.47 | 40 | 0 | 1 | 0 |  |
| 19.15 | 38.39 | 45 | 1 | 0 | 0 |  |
| 38.45 | 55.02 | 31 | 1 | 2 | 0 |  |
| 55.02 | 74.02 | 47 | 0 | 1 | 0 |  |
