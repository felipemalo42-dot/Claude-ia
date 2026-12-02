# Control de la voz: guion frente a narración final (WER) — Investigamos a Mandy: ¿la vecina más peligrosa de GTA 6?

Audio comprobado: `trabajo/audio/narracion_original.wav` (narración final, la misma que lleva el vídeo). Método en `engine/wer_final.py` y `engine/voice_qa.py`.

| Medida | Resultado |
|---|---|
| Palabras del guion | 1256 |
| Errores (por frase; una palabra es error si la fallan los dos reconocedores) | 1 |
| **WER final** | **0.080%** (coincidencia 99.920%) |
| WER solo con Parakeet TDT v3 | 1.513% (19 errores) |
| WER solo con Whisper small | 4.777% (60 errores) |
| WER en bloques de ~20 s (uniones entre tomas) | 0.876% (11 errores en 1256 palabras, 28 bloques) |
| Términos clave no reconocidos por ningún reconocedor | 0 |
| Tomas solapadas | 0 |
| Tomas que terminan de golpe con voz | 0 |
| Voz frente a música y efectos | voz por encima de música + efectos mientras hay voz: mediana 23.7 dB · percentil 5 9.9 dB · mínimo -0.7 dB (845 ventanas de 0,5 s) |

Objetivo del encargo: WER ≤ 0,2 % (coincidencia ≥ 99,8 %). Resultado: **CUMPLE**.

## Diferencias que quedan (frase a frase)

- 438.41 s · «El ácido y las sierras: hay gente que hace bricolaje.» → Parakeet: «El ácido y las sierras hay gente que hace aubricolaje.» · Whisper: «El ácido y las sierras hay gente que hace auricolaje.» · sustitución: «bricolaje» → «aubricolaje / auricolaje»

## Igualdades que no cuentan como error

Homófonos del español latinoamericano (misma pronunciación, otra ortografía en la transcripción):
- 262.44 s · «sierras» = «cierras» | «bidones» = «vidones» | «sierras» = «cierras»
- 349.77 s · «echa» = «hecha»
- 471.17 s · «acido» = «hacido» | «sierras» = «cierras» | «sierras» = «cierras»
- 473.26 s · «cavada» = «cabada»

Uniones o separaciones de palabras (la separación entre palabras no se oye):
- 135.48 s · «y mandy» = «imandi»
- 143.48 s · «nunca ha» = «nunca»
- 200.98 s · «a algo» = «algo»
- 203.46 s · «exnovios» = «ex novios»
- 225.78 s · «mandy se» = «mandice»
- 306.0 s · «mandy le» = «mandile» | «caja a» = «caja»
- 322.82 s · «por que» = «porque»
- 327.08 s · «exnovia» = «ex novia»
- 341.17 s · «ibamos» = «y vamos» | «ibamos» = «y vamos»
- 349.77 s · «mandy lo» = «mandilo»
- 391.96 s · «remata» = «re mata»
- 401.67 s · «llama» = «llama a»
- 441.37 s · «tierra» = «tierra ha»
- 460.38 s · «cadaver» = «cada ver»
- 471.17 s · «acido» = «has sido»
- 491.6 s · «toca a» = «toca»

## Términos clave

Todos los nombres propios, cifras y términos de GTA del guion los reconoce al menos un reconocedor.

## Bloques de ~20 s

| Desde | Hasta | Palabras | Errores Parakeet | Errores Whisper | Errores (mejor) | Detalle |
|---|---|---|---|---|---|---|
| 0.25 | 16.76 | 34 | 0 | 0 | 0 |  |
| 17.23 | 37.77 | 58 | 0 | 0 | 0 |  |
| 37.22 | 56.63 | 48 | 2 | 4 | 1 | sustitución: «pipework» → «pipewalk / —» |
| 57.36 | 76.61 | 44 | 0 | 0 | 0 |  |
| 76.4 | 95.85 | 51 | 0 | 1 | 0 |  |
| 95.76 | 113.85 | 30 | 0 | 1 | 0 |  |
| 113.81 | 132.74 | 40 | 0 | 0 | 0 |  |
| 132.48 | 151.38 | 49 | 0 | 3 | 0 |  |
| 151.65 | 170.45 | 46 | 0 | 0 | 0 |  |
| 170.17 | 185.97 | 33 | 1 | 0 | 0 |  |
| 185.93 | 203.7 | 47 | 0 | 2 | 0 |  |
| 203.26 | 220.48 | 41 | 1 | 0 | 0 |  |
| 220.94 | 239.73 | 59 | 0 | 1 | 0 |  |
| 239.65 | 260.03 | 61 | 0 | 0 | 0 |  |
| 259.87 | 276.48 | 44 | 1 | 3 | 0 |  |
| 277.19 | 292.5 | 45 | 0 | 3 | 0 |  |
| 292.95 | 311.91 | 49 | 0 | 1 | 0 |  |
| 311.56 | 327.02 | 34 | 0 | 1 | 0 |  |
| 326.88 | 347.22 | 45 | 2 | 2 | 2 | inserción: «» → «apenas / apenas» | inserción: «» → «apenas / apenas» |
| 346.65 | 366.37 | 40 | 4 | 3 | 2 | inserción: «» → «la / la» | inserción: «» → «la / la» |
| 365.8 | 379.3 | 28 | 2 | 2 | 2 | inserción: «» → «no / no» | inserción: «» → «no / no» |
| 378.73 | 399.13 | 47 | 7 | 6 | 3 | inserción: «» → «entonces / entonces» | inserción: «» → «se / mucho» | inserción: «» → «se / mucho» |
| 398.58 | 417.26 | 58 | 2 | 0 | 0 |  |
| 416.86 | 436.58 | 55 | 0 | 8 | 0 |  |
| 436.53 | 455.62 | 54 | 1 | 2 | 1 | sustitución: «bricolaje» → «auricolaje / auricolaje» |
| 455.54 | 475.03 | 52 | 0 | 0 | 0 |  |
| 475.06 | 493.12 | 37 | 0 | 0 | 0 |  |
| 493.16 | 506.16 | 27 | 1 | 0 | 0 |  |
