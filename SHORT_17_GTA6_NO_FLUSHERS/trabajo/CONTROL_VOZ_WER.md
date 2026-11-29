# Control de la voz: guion frente a narración final (WER) — La misión secreta de GTA 6 que empieza en un váter

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 128 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 5.469% (7 errores) |
| WER solo con Whisper small | 4.688% (6 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.000% (0 errores en 128 palabras, 3 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 20.3 dB · percentil 5 4.2 dB · mínimo -0.3 dB (85 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción): ninguno.

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 17.41 s · «manda a» = «manda» | «manda a» = «manda»
- 39.3 s · «adonde» = «a donde» | «adonde» = «a donde»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.15 | 17.3 | 48 | 0 | 3 | 0 |  |
| 17.21 | 35.83 | 43 | 2 | 1 | 0 |  |
| 35.45 | 49.89 | 37 | 0 | 2 | 0 |  |
