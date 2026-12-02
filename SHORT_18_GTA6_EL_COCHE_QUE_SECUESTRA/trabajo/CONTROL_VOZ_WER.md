# Control de la voz: guion frente a narración final (WER) — Robó un coche en GTA 6… y el coche la secuestró

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 165 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 1.818% (3 errores) |
| WER solo con Whisper small | 5.455% (9 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 1.818% (3 errores en 165 palabras, 4 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 21.5 dB · percentil 5 8.1 dB · mínimo -0.0 dB (115 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción): ninguno.

Uniones o separaciones de palabras (la separación entre palabras no se oye): ninguna.

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.27 | 17.95 | 46 | 1 | 0 | 0 |  |
| 17.63 | 37.74 | 50 | 0 | 0 | 0 |  |
| 37.69 | 57.45 | 44 | 3 | 2 | 1 | sustitución: «control» → «tu / contron» |
| 57.3 | 71.85 | 25 | 2 | 3 | 2 | sustitución: «gta» → «g / te» | sustitución: «seis» → «t6 / haceis» |
