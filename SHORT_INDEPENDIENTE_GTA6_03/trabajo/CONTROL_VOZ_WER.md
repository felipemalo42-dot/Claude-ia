# Control de la voz: guion frente a narración final (WER) — En GTA 6 hay una rivalidad que no se gana a tiros

Audio comprobado: `trabajo/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 134 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 0 |
| **WER final** | **0.000%** (coincidencia 100.000%) |
| WER solo con Parakeet TDT v3 | 0.746% (1 errores) |
| WER solo con Whisper small | 7.463% (10 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.000% (0 errores en 134 palabras, 3 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 18.8 dB · percentil 5 9.2 dB · mínimo 5.5 dB (85 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

Frases que la voz dice sin pausa entre ellas y que, por eso, se miden juntas (medirlas por separado obligaría a cortar el audio dentro de la última palabra de la primera):

- «Cal, el amigo de Jason, pesca un pez loro de dos libras… y nos reta: «¡Supéralo!».»
- «Nos marca el sitio… y el reto: un pez loro de más de dos libras. Así que salimos en barca.»
- «¡Y pica! Un pez loro de dos libras y nueve onzas. Y el de Cal pesaba dos.»
- «¿Le ganarías tú a Cal? Dale like y suscríbete a Sal y Asfalto.»

## Diferencias que quedan (frase a frase)

Ninguna: las dos transcripciones coinciden con el guion en todas las frases o al menos una de ellas lo hace.

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción): ninguno.

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 0.25 s · «gana a» = «gana» | «gana a» = «gana»
- 9.62 s · «pez loro» = «pesloro»
- 22.67 s · «pez loro» = «pesloro»
- 32.25 s · «pez loro» = «pesloro»
- 41.63 s · «a cal» = «acal» | «a cal» = «acal»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.05 | 19.72 | 59 | 2 | 0 | 0 |  |
| 19.58 | 38.05 | 53 | 0 | 1 | 0 |  |
| 38.05 | 46.29 | 22 | 0 | 0 | 0 |  |
