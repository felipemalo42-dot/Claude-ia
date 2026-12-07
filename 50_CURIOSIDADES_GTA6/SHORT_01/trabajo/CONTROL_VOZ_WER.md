# Control de la voz: guion frente a narración final (WER) — Así quedó Jason tras comer 55.780 calorías en GTA 6

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 160 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 0.625% (1 errores) |
| WER solo con Whisper small | 4.375% (7 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.000% (0 errores en 160 palabras, 4 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 22.5 dB · percentil 5 8.1 dB · mínimo 1.3 dB (122 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 14.52 s · «perros» = «peros»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 9.63 s · «si no» = «sino»
- 55.22 s · «grasa al» = «grasal»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.1 | 19.47 | 40 | 0 | 1 | 0 |  |
| 19.15 | 38.39 | 45 | 1 | 0 | 0 |  |
| 38.45 | 55.02 | 31 | 1 | 2 | 0 |  |
| 55.02 | 72.55 | 44 | 0 | 0 | 0 |  |
