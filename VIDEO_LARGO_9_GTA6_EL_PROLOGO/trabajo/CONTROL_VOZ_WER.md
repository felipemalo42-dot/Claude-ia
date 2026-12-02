# Control de la voz: guion frente a narración final (WER) — ¿Se puede escapar en el prólogo de GTA 6? Lo probamos todo

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1171 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 2 |
| **WER final** | **0.171%** (coincidencia 99.829%) |
| WER solo con Parakeet TDT v3 | 0.769% (9 errores) |
| WER solo con Whisper small | 6.832% (80 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.427% (5 errores en 1171 palabras, 26 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 23.7 dB · percentil 5 10.4 dB · mínimo -5.7 dB (779 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

- 0.45 s · «Esta es la primera huida de GTA 6.» → Parakeet: «Esta es la primera video de GTA VI.» · Whisper: «Esta es la primera vida de GTA 6.» · sustitución: «huida» → «video / vida»
- 158.48 s · «Y circula un rumor: al consejero de antes lo han despedido.» → Parakeet: «Y circuló un rumor, al consejero de antes lo han despedido.» · Whisper: «y circuló un rumor al consejero de antes lo han despedido.» · sustitución: «circula» → «circulo / circulo»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 98.34 s · «tomas» = «thomas» | «tomas» = «thomas»
- 120.9 s · «estupidez» = «estupides»
- 137.22 s · «reclusa» = «recluza»
- 156.19 s · «a» = «ha»
- 474.61 s · «huyes» = «uyyes»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 46.18 s · «llega» = «llega a»
- 104.62 s · «bromea» = «brome a»
- 162.48 s · «apellidada» = «apellidada a»
- 221.44 s · «apuntar» = «a apuntar»
- 326.39 s · «ibas» = «y vas»
- 422.73 s · «a thomas» = «atomas»
- 450.13 s · «ha cambiado» = «acambiado»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.25 | 17.85 | 42 | 0 | 2 | 0 |  |
| 17.82 | 35.67 | 48 | 0 | 0 | 0 |  |
| 36.7 | 56.4 | 53 | 0 | 0 | 0 |  |
| 56.53 | 74.22 | 38 | 0 | 1 | 0 |  |
| 75.4 | 94.54 | 45 | 0 | 0 | 0 |  |
| 94.54 | 113.87 | 66 | 0 | 1 | 0 |  |
| 113.65 | 133.67 | 53 | 0 | 1 | 0 |  |
| 137.03 | 156.34 | 46 | 1 | 0 | 0 |  |
| 155.99 | 173.6 | 41 | 0 | 3 | 0 |  |
| 173.48 | 192.56 | 49 | 0 | 2 | 0 |  |
| 192.81 | 211.91 | 51 | 0 | 0 | 0 |  |
| 212.48 | 232.53 | 41 | 1 | 2 | 0 |  |
| 233.2 | 251.9 | 40 | 0 | 0 | 0 |  |
| 251.78 | 270.43 | 32 | 0 | 0 | 0 |  |
| 270.05 | 289.08 | 42 | 2 | 0 | 0 |  |
| 291.04 | 309.6 | 55 | 5 | 2 | 2 | inserción: «» → «cabra / juego» | inserción: «» → «cabra / juego» |
| 309.14 | 329.1 | 53 | 1 | 3 | 1 | sustitución: «sigues» → «sigue / sigue» |
| 329.08 | 348.25 | 43 | 0 | 0 | 0 |  |
| 347.9 | 364.09 | 41 | 0 | 1 | 0 |  |
| 363.94 | 383.95 | 39 | 0 | 1 | 0 |  |
| 385.86 | 404.16 | 39 | 2 | 4 | 2 | omisión: «volvia» → «— / —» | sustitución: «en» → «volvian / volvian» |
| 403.94 | 422.75 | 45 | 0 | 0 | 0 |  |
| 422.53 | 442.52 | 46 | 0 | 1 | 0 |  |
| 441.97 | 459.13 | 40 | 0 | 3 | 0 |  |
| 458.91 | 477.38 | 53 | 1 | 0 | 0 |  |
| 477.13 | 489.98 | 30 | 1 | 0 | 0 |  |
