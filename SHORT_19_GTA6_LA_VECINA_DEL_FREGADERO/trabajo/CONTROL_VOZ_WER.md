# Control de la voz: guion frente a narración final (WER) — Le arreglas el fregadero a tu vecina en GTA 6… y sale esto

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 89 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 1.124% (1 errores) |
| WER solo con Whisper small | 5.618% (5 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 2.247% (2 errores en 89 palabras, 3 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 21.0 dB · percentil 5 5.9 dB · mínimo 4.2 dB (62 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 17.81 s · «sierras» = «cierras» | «sierras» = «cierras»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 17.15 s · «acido» = «has sido»
- 17.81 s · «acido» = «ha sido»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.15 | 18.86 | 45 | 2 | 2 | 2 | inserción: «» → «al / algo» | inserción: «» → «al / algo» |
| 18.31 | 35.95 | 37 | 2 | 0 | 0 |  |
| 35.7 | 38.87 | 7 | 0 | 2 | 0 |  |
