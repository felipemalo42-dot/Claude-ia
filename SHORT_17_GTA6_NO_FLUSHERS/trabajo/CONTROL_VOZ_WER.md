# Control de la voz: guion frente a narración final (WER) — La misión secreta de GTA 6 que empieza en un váter

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 170 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 2.353% (4 errores) |
| WER solo con Whisper small | 7.647% (13 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.000% (0 errores en 170 palabras, 4 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 19.0 dB · percentil 5 4.7 dB · mínimo -3.4 dB (114 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción): ninguno.

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 34.07 s · «adonde» = «a donde» | «adonde» = «a donde»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.15 | 17.3 | 48 | 0 | 3 | 0 |  |
| 17.21 | 35.27 | 46 | 2 | 0 | 0 |  |
| 35.05 | 49.62 | 35 | 0 | 1 | 0 |  |
| 50.53 | 68.46 | 41 | 1 | 0 | 0 |  |
