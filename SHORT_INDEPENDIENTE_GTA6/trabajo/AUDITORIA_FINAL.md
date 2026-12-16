# Auditoría final — «En GTA 6 puedes robar un banco sin entrar al banco»

Hecha el 16/12/2026 sobre el archivo exportado `SHORT_FINAL.mp4` (59,2 s · 1080×1920 · 30 fps), no sobre el proyecto.
Cada punto dice cómo se comprobó. Lo que no se pudo hacer está en «Pendiente» al final.

## 20. Pruebas anti-linealidad y anti-relleno

### 20.1 Sin sonido — SUPERADA
Se revisó una hoja de contactos con un fotograma cada 3 s, sin audio, y los cortes fotograma a fotograma.
- **Desde el fotograma 0** se lee la cabecera «GTA 6 · EL ROBO DEL CAJERO» con el icono de un cajero.
- **En el primer segundo** se ve un cajero arrancado tirado en el asfalto.
- **Progresión visual sin voz:**
  1. el cajero en la calle;
  2. la camioneta;
  3. el cabrestante en el taller;
  4. la cita del taller;
  5. la marcha atrás hasta un cajero;
  6. el explosivo;
  7. el cajero arrancado entre chispas;
  8. «+ 3.960 $»;
  9. el aviso de la tinta;
  10. la pantalla rosa;
  11. «CAPÍTULO 3» y el objetivo traducido;
  12. el perista;
  13. la ilustración de la vida real, con camioneta, cadena, cajero y billetes con tinta;
  14. «¿TE ARRIESGARÍAS?»;
  15. el botón de suscripción.
- **Subtítulos:** van palabra a palabra y quemados en la imagen, así que el Short se sigue entero en silencio.

### 20.2 Sin imagen — SUPERADA
Se leyó la narración sola, en GUION_DEFINITIVO.txt. Es una microhistoria con causa y efecto, no una lista:
- una promesa: robar un banco sin entrar;
- la herramienta y el método;
- el botín;
- el giro: la tinta arruina el botín;
- la solución: el inhibidor y el perista;
- el paralelo real;
- la pregunta.

Cada frase depende de la anterior: «Pero ojo», «Si explota», «La solución», «Y esto nos llamó la atención».

### 20.3 Intercambiabilidad — SUPERADA, con una salvedad
Los planos del método no se pueden reordenar sin romper el sentido:
- camioneta → cabrestante → marcha atrás → explosivo → arrancado → billetes;
- billetes → tinta → rosa → solución.

Ejemplos:
- Con el plano del cajero arrancado antes del explosivo, el método deja de tener sentido.
- Con la pantalla rosa antes del aviso de la tinta, el giro se entiende antes de plantearse.

**Salvedad:** el perista (P13) y la ilustración de la vida real (P14) son los dos únicos bloques que podrían cambiar de orden con poca pérdida. El orden elegido cierra primero el juego y después abre el paralelo real, que lleva a la pregunta final.

### 20.4 Valor autónomo — SUPERADA
Alguien que no conoce el canal recibe dentro del propio Short:
- la idea completa;
- el método;
- el problema;
- la solución;
- un dato real.

No hace falta buscar otro vídeo. La pregunta final («¿Te arriesgarías sin el inhibidor?») abre conversación; no deja nada a medias.

### 20.5 Anti-publicidad — SUPERADA
- **Dónde va la llamada a la acción:** al final, después de la recompensa. La pregunta va de 53,7 a 55,4 s y «Dale like y suscríbete a Sal y Asfalto» de 55,7 a 58,2 s: 2,5 s de voz, el 4 % del Short.
- **Qué no se anuncia:** ningún producto, ningún vídeo largo y ningún enlace.
- **Qué ocupa el resto:** los 53 s anteriores son historia y demostración.

## 21. Auditoría final

### 21.1 Contenido — CUMPLE
- **Idea independiente:** salió de una investigación propia de 17 ideas, puntuada en IDEAS_Y_DECISION.md. Ningún Short del canal la trata.
- **Actual:** el juego salió el 19/11/2026 y la guía usada para la imagen es del 30/11/2026.
- **Verificada con varias fuentes** (todas en CREDITOS_Y_FUENTES.txt):
  - Lo dicho del juego se ve en la propia partida: el texto del taller, el aviso de la tinta, el objetivo «Pick up the dye pack jammer» y el marcador de dinero.
  - Además lo confirman cuatro guías: PC Gamer, Dexerto, AlcastHQ y games.gg.
  - Lo de la vida real lo confirman Krebs on Security, ATM Marketplace y NCR Atleos.
- **Sin spoilers de la historia:** el capítulo 3 se nombra solo como el momento en que se consigue el inhibidor.

### 21.2 Imagen — CUMPLE
- **El gameplay coincide con lo narrado:**
  - cada cosa nombrada está en pantalla al decirla (revisado fotograma a fotograma);
  - dos cortes van anclados a la palabra, con un desfase medio de −0,06 s;
  - el fogonazo cae en «entrar» y las chispas en «sale».
- **Reencuadre vertical:** es propio, plano a plano, con el encuadre elegido sobre la acción.
  - Detalle visible: en P03 (6,0–7,5 s) el texto del taller asoma cortado por la izquierda hasta que un paneo de 0,75 s lo muestra entero. El paneo es deliberado; la tarjeta propia lo traduce completo después.
- **Sin créditos sobreimpresos, nombres de canales ni marcas de agua:**
  - se evitaron los tramos del original con rótulos de IGN (92–95 s y 137,5–141,x s);
  - la única letra del juego que se ve es su propia interfaz.
- **Fluidez, medida en el archivo exportado:**
  - 30 fps constantes y 1777 fotogramas;
  - 0 saltos atrás;
  - 0 congelados o repetidos de 1383 comprobados;
  - 0 tramos en negro;
  - 15 de 15 planos con material continuo suficiente.
- **Corrección en esta revisión:** las tarjetas propias se quedaban hasta 0,7 s sobre el plano siguiente; la del perista llegó a pisar la ilustración. Ahora todas desaparecen antes del corte (comprobado fotograma a fotograma en 24,7, 29,7, 34,0, 39,5, 42,95 y 55,55 s).

### 21.3 Voz — CUMPLE
- **La voz:** la misma voz femenina del canal, en español latinoamericano, con tono por frase (intriga, calma, ánimo, sorpresa).
- **WER final: 0,000 %**, una coincidencia del 100 % con el umbral en ≥ 99,8 %.
  - Se mide con dos reconocedores; una palabra cuenta como error solo si la fallan los dos.
  - Por separado: Parakeet 2,703 % y Whisper 4,054 %. Sus fallos son distintos y se concentran en «like» y «Sal y Asfalto».
  - Detalle en CONTROL_VOZ_WER.md.
- **Voz frente a música y efectos:** mediana +20,8 dB, percentil 5 +4,9 dB.
  - El mínimo es +2,3 dB a los 17,0 s, cuando el cajero se arranca. Ese tramo pasa el WER sin errores.
- **Sin menciones prohibidas:** la narración no nombra a ningún medio, canal ni creador, y no dice de dónde sale la imagen ni habla de «partidas reales».
  - El «nosotros» editorial aparece una sola vez: «Y esto nos llamó la atención».
- **El audio del MP4 es la mezcla medida:** correlación 0,9999 y desfase 0.
  - Volumen: −14,1 LUFS, con el pico en −1,3 dBFS.

### 21.4 Identidad — CUMPLE
- **Paleta del canal:** Asfalto, Sal, Amarillo y Mar, con la tipografía de siempre.
- **No es una plantilla repetida:**
  - una cabecera nueva con el icono de un cajero;
  - tarjetas de «texto del juego» con traducción;
  - una ilustración animada propia de la vida real.

### 21.5 Autonomía — CUMPLE
- No procede de ningún vídeo largo del canal. Se buscó el identificador de la fuente (gCmnaPvU070) en toda la rama `videos` y solo aparece en los archivos de este Short.
- No menciona, no resume y no promociona ningún vídeo largo.
- Las instrucciones de publicación dicen explícitamente que no se configure «Vídeo relacionado».

### 21.6 Entrega — CUMPLE
- **Un solo Short final** con sus elementos de publicación: SHORT_FINAL.mp4, GUION_DEFINITIVO.txt, NARRACION.mp3, SUBTITULOS.srt, PORTADA.png, TITULO_Y_DESCRIPCION.txt y CREDITOS_Y_FUENTES.txt.
- **Todo está exportado y revisado.** No hay versiones alternativas, teaser ni Short promocional en esta carpeta.

## Anexo B. Matriz de aprobación

| Punto | Estado | Comprobación |
|---|---|---|
| La idea se investigó de forma independiente y no procede de un vídeo largo | ✔ | IDEAS_Y_DECISION.md (17 ideas puntuadas) |
| No se reutilizó ni recortó ninguna escena de un vídeo largo del canal | ✔ | la fuente gCmnaPvU070 no aparece en ningún otro vídeo de la rama `videos` |
| Una sola idea central y una microhistoria completa | ✔ | imagen → contexto → desarrollo → cambio → recompensa → cierre (GUION_DEFINITIVO.txt) |
| El primer segundo es claro y atractivo | ✔ | cabecera visible desde el fotograma 0 y cajero arrancado en la calle |
| Valor antes de cualquier llamada a la acción | ✔ | la llamada a la acción empieza a los 53,7 s |
| No parece una exposición ni un anuncio | ✔ | 20.2 y 20.5 |
| Voz editorial sin mencionar otros canales | ✔ | GUION_DEFINITIVO.txt y WER 0 % |
| Ni «partidas reales» ni la procedencia del gameplay | ✔ | GUION_DEFINITIVO.txt |
| Sin créditos sobreimpresos, nombres de canales ni marcas de agua añadidas | ✔ | revisión fotograma a fotograma; los créditos solo van en la descripción y el comentario fijado |
| Cada elemento nombrado tiene apoyo visual | ✔ | STORYBOARD.md y revisión del archivo exportado |
| Los gráficos complementan la evidencia | ✔ | las tarjetas traducen textos que el juego muestra; la ilustración está rotulada «ILUSTRACIÓN» |
| Spoilers tratados según la guía | ✔ | sin trama; el capítulo 3 solo como progreso; título y portada sin spoilers |
| La voz coincide con el guion y los subtítulos | ✔ | WER 0 %; subtítulos con 0 diferencias de 148 palabras |
| Fluidez revisada en el archivo exportado | ✔ | CONTROL_DE_CALIDAD.md |
| La llamada a la acción invita a seguir el canal, no a ver un vídeo largo | ✔ | «Dale like y suscríbete a Sal y Asfalto» |
| Sin «Vídeo relacionado» configurado ni mencionado | ✔ | TITULO_Y_DESCRIPCION.txt, «AL PUBLICAR» |
| Solo se entrega un Short final | ✔ | carpeta SHORT_INDEPENDIENTE_GTA6/ |

## Notas honestas y pendientes
- **Sonido del juego:** el vídeo de origen no trae sonido del juego aprovechable; lleva encima la voz y la música del autor. Por eso el ambiente y los efectos son propios del canal, sincronizados con la imagen. No se presentan como sonido del juego.
- **Fotogramas a 30 fps:** el original está a 25 fps porque la captura perdió 1 de cada 6 fotogramas de un juego a 30. Los huecos se rellenaron por interpolación solo donde faltaba un fotograma (`engine/si_mez.py`). Sin esa reconstrucción, cada 6 fotogramas habría un tirón.
- **Publicación:** no puedo subir el Short a YouTube, fijar el comentario ni marcar el contenido sintético. Son pasos de YouTube Studio y están descritos en TITULO_Y_DESCRIPCION.txt.
