# Control de la voz: guion frente a narración final (WER) — GTA 6 se burla de Hideo Kojima… y del meme «antes que GTA 6»

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 159 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 3.145% (5 errores) |
| WER solo con Whisper small | 19.497% (31 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.629% (1 errores en 159 palabras, 4 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 19.8 dB · percentil 5 8.9 dB · mínimo -1.8 dB (103 ventanas de 0,5 s) |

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
| 0.15 | 18.72 | 41 | 0 | 2 | 0 |  |
| 18.17 | 31.8 | 33 | 0 | 0 | 0 |  |
| 31.56 | 50.29 | 55 | 0 | 3 | 0 |  |
| 50.2 | 61.31 | 30 | 2 | 2 | 1 | sustitución: «slaughter» → «loter / slotter» |
