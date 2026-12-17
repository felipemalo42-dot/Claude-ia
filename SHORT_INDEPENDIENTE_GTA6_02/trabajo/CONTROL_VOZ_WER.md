# Control de la voz: guion frente a narración final (WER) — En GTA 6 alguien apuntó la clave al lado de la caja fuerte

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

Medición repetida el 16/12/2026 con la versión corregida de `engine/wer_final.py`, en la que las frases dichas sin pausa entre ellas se miden juntas (antes se cortaba el audio 0,12 s antes de la frase siguiente, dentro de la última palabra de la anterior). La narración original de este Short se perdió en un reinicio del entorno de trabajo; se regeneró aparte con las mismas tomas de voz, guardadas en caché. El `timeline.json` y los subtítulos que salen son idénticos byte a byte a los entregados, y la mezcla regenerada coincide con el audio de SHORT_FINAL.mp4 (correlación 0,9986, desfase 0). La medición anterior también daba 0,000 %.

| Medida | Resultado |
|---|---|
| Palabras del guion | 160 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 2.500% (4 errores) |
| WER solo con Whisper small | 3.125% (5 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.000% (0 errores en 160 palabras, 4 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 20.2 dB · percentil 5 9.2 dB · mínimo 3.0 dB (97 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

Frases que la voz dice sin pausa entre ellas y que, por eso, se miden juntas (medirlas por separado obligaría a cortar el audio dentro de la última palabra de la primera):

- «La lista trae dos claves más. ¿Cuál abrirías tú? Dale like y suscríbete a Sal y Asfalto.»

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 44.22 s · «hawai» = «hawaii»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 20.27 s · «a kade» = «aca de» | «a kade» = «aca de»
- 35.98 s · «de vuelta» = «devuelta» | «de vuelta» = «devuelta»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.05 | 20.19 | 49 | 2 | 0 | 0 |  |
| 20.07 | 35.63 | 44 | 2 | 2 | 0 |  |
| 35.78 | 52.35 | 50 | 2 | 0 | 0 |  |
| 52.31 | 59.23 | 17 | 0 | 1 | 0 |  |
