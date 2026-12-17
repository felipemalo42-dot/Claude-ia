# Auditoría final — «En GTA 6 alguien apuntó la clave al lado de la caja fuerte»

Hecha el 16/12/2026 sobre el archivo exportado `SHORT_FINAL.mp4` (59,8 s · 1080×1920 · 30 fps · 1793 fotogramas), no sobre el proyecto.
Cada punto dice cómo se comprobó. Lo que no se pudo hacer está en «Notas honestas y pendientes», al final.

## 20. Pruebas anti-linealidad y anti-relleno

### 20.1 Sin sonido — SUPERADA
Se revisó una hoja de contactos de 24 fotogramas del vídeo exportado, sin audio, y los cortes uno a uno.
- **Desde el fotograma 0** se leen la cabecera «GTA 6 · LA CAJA FUERTE», con el icono de una caja fuerte, y la caja fuerte del juego con su aviso «ENTER CODE».
- **Progresión visual sin voz:**
  1. la caja fuerte y una mano en el teclado;
  2. el letrero de la bolera con la tarjeta «PORT GELLHORN · KINGPIN BOWLING»;
  3. un matón de la banda que se acerca y la pelea;
  4. la libreta con tres claves tachadas;
  5. la nota traducida en dos tarjetas («¡Deja de apuntar esto al lado de la caja fuerte!» y «…o ve a ver a Kade a los muelles: él tiene la lista»);
  6. el astillero al atardecer y la valla;
  7. el tráiler;
  8. la tarjeta «LA LISTA DEL TRÁILER» con tres cajas y tres claves;
  9. la ficha del mapa «KINGPIN BOWLING · Safe code: 0300» y la tarjeta «CLAVE DE LA BOLERA · 0300»;
  10. la escalera y el tejado;
  11. el guardia;
  12. el teclado: 0-3-0-0;
  13. la caja abierta, el dinero y «BONUS POR SIGILO»;
  14. la ilustración de la sala de control con el pósit;
  15. el mapa con otra caja fuerte y «¿CUÁL ABRES?»;
  16. el botón de suscripción.
- **Subtítulos:** van palabra a palabra y quemados en la imagen, así que el Short se sigue entero en silencio.

### 20.2 Sin imagen — SUPERADA
Se leyó la narración sola, en GUION_DEFINITIVO.txt. Es una microhistoria con causa y efecto, no una lista:
- un chiste que plantea el problema: la clave apuntada al lado de la caja;
- el lugar: la bolera de una banda;
- la pista: la libreta y la nota;
- el viaje a los muelles;
- el giro: la lista con tres claves;
- la vuelta y la recompensa;
- el paralelo real;
- la pregunta.

Cada frase depende de la anterior: «Y una nota», «Así que fuimos a los muelles», «La de la bolera», «De vuelta en la bolera», «Se abre».

### 20.3 Intercambiabilidad — SUPERADA, con una salvedad
Los planos no se pueden reordenar sin romper el sentido. La cadena es libreta → nota → muelles → tráiler → lista → clave → vuelta → teclado → caja abierta.

Ejemplos:
- Con la lista antes de la nota, no se entiende por qué se va a los muelles.
- Con la caja abierta antes del teclado, el gancho («apuntaba la clave») se resuelve sin la clave.

**Salvedad:** el letrero de la bolera (P02) y el matón (P03) podrían cambiar de orden con poca pérdida. El orden elegido presenta primero el sitio y después a la banda, como dice la frase.

### 20.4 Valor autónomo — SUPERADA
Alguien que no conoce el canal recibe dentro del propio Short:
- la historia completa: la pista, el viaje, la lista, la clave y la caja abierta;
- la clave real (0300) y dónde está la lista;
- un dato real.

No hace falta buscar otro vídeo. La pregunta final («La lista trae dos claves más. ¿Cuál abrirías tú?») abre conversación sin dejar nada a medias: las otras dos claves se ven en pantalla.

### 20.5 Anti-publicidad — SUPERADA
- **Dónde va la llamada a la acción:** al final, después de la recompensa. La pregunta va de 52,5 a 56,5 s y «Dale like y suscríbete a Sal y Asfalto» de 56,5 a 58,9 s: 2,4 s de voz, el 4 % del Short.
- **Qué no se anuncia:** ningún producto, ningún vídeo largo y ningún enlace.
- **Qué ocupa el resto:** los 52 s anteriores son historia y demostración.

## 21. Auditoría final

### 21.1 Contenido — CUMPLE
- **Idea independiente:** salió de una investigación propia de 20 ideas, puntuada en IDEAS_Y_DECISION.md. Ningún Short del canal la trata.
- **Actual:** el juego salió el 19/11/2026 y la guía usada para la imagen es del 21/11/2026.
- **Verificada con varias fuentes** (todas en CREDITOS_Y_FUENTES.txt):
  - Lo dicho del juego se ve en la propia partida: la libreta, la nota, la lista del tráiler, la ficha del mapa con «Safe code: 0300» y el aviso «Stealth Bonus».
  - Además lo confirman cuatro guías: PC Gamer, games.gg, KeenGamer y PlayNews.
  - Lo de la vida real lo confirman Hawaii News Now, Sophos, Quartz y SC Media.
- **Sin spoilers de la historia:** la bolera es una actividad del mundo abierto.
- **Prudencia:** no se nombra la droga del negocio de la banda ni se dice cuánto dinero hay; tampoco se reproduce la contraseña real de Hawái (el pósit dibujado lleva asteriscos).

### 21.2 Imagen — CUMPLE
- **El gameplay coincide con lo narrado:**
  - cada cosa nombrada está en pantalla al decirla (revisado con la hoja de contactos y fotograma a fotograma en los cortes);
  - siete cortes van anclados a la palabra, con un desfase medio de −0,06 s;
  - los cuatro pitidos del teclado caen en las cuatro pulsaciones que se ven (0-3-0-0).
- **Reencuadre vertical:** es propio, plano a plano, con el encuadre elegido sobre la acción. Dos planos llevan un paneo suave: de la caja abierta al aviso «Stealth Bonus», y del matón a la pelea.
- **Sin créditos sobreimpresos, nombres de canales ni marcas de agua:**
  - se usaron tramos del original sin rótulos del autor;
  - los círculos blancos que se ven en la sala azul son la interfaz del juego (objetos que se pueden recoger), no anotaciones;
  - la ficha del mapa es texto del propio juego.
- **Fluidez, medida en el archivo exportado (CONTROL_DE_CALIDAD.md):**
  - 30 fps constantes y 1793 fotogramas;
  - 0 saltos atrás;
  - 0 congelados o repetidos por el montaje, de 1465 comprobados;
  - 0 tramos en negro;
  - 16 de 16 planos con material continuo suficiente.
- **Corrección en esta revisión:** el mapa del juego se dibuja más lento que la partida: en su tramo, 1 de cada 4 imágenes del original repetía la anterior y el paneo daba tirones. Se rellenaron esas 45 imágenes con una imagen intermedia calculada por compensación de movimiento (`engine/si_mez.py`, `SI_DUPFILL=1`). Las demás quedan intactas: diferencia media de 0,14 niveles de gris con el recorte anterior, que es ruido de compresión.
  - Antes: 36 imágenes repetidas de origen en el Short. Ahora: 3 de 1465.
  - Se revisaron imágenes rellenadas a tamaño real. Sobre la ficha fija del mapa puede verse, durante 1/30 s, un leve emborronado de un icono; en movimiento no se aprecia.

### 21.3 Voz — CUMPLE
- **La voz:** la misma voz femenina del canal, en español latinoamericano, con tono por frase (intriga, calma, ánimo, sorpresa).
- **WER final: 0,000 %**, una coincidencia del 100 % con el umbral en ≥ 99,8 %.
  - Se mide con dos reconocedores; una palabra cuenta como error solo si la fallan los dos.
  - Por separado: Parakeet 2,500 % y Whisper 3,125 %. Sus fallos son distintos.
  - En bloques de ~20 s (uniones entre tomas): 0,000 %.
  - Detalle en CONTROL_VOZ_WER.md. Se volvió a medir con la versión corregida de la herramienta (las frases dichas sin pausa entre ellas se miden juntas) y el resultado sigue en 0,000 %.
- **Voz frente a música y efectos:** mediana +20,2 dB, percentil 5 +9,2 dB y mínimo +3,0 dB.
- **Sin menciones prohibidas:** la narración no nombra a ningún medio, canal ni creador, y no dice de dónde sale la imagen ni habla de «partidas reales».
  - El «nosotros» editorial aparece una sola vez: «fuimos a los muelles… y nos colamos».
- **El audio del MP4 es la mezcla medida:** correlación 0,9999 y desfase 0.
  - Volumen: −14,1 LUFS, con el pico en −1,5 dBFS.
  - La mezcla no cambió en el último render (solo cambió la imagen del mapa), así que la medición de WER sigue valiendo para este archivo.

### 21.4 Identidad — CUMPLE
- **Paleta del canal:** Asfalto, Sal, Amarillo y Mar, con la tipografía de siempre.
- **No es una plantilla repetida:**
  - una cabecera nueva con el icono de una caja fuerte;
  - tarjetas de nota con el texto del juego traducido y el original debajo;
  - una lista de tres filas;
  - una ilustración propia de la vida real.

### 21.5 Autonomía — CUMPLE
- No procede de ningún vídeo largo del canal. La fuente (3--JEQYRQDI) no aparece en ningún otro vídeo de la rama `videos` (comprobado en IDEAS_Y_DECISION.md).
- No menciona, no resume y no promociona ningún vídeo largo.
- Las instrucciones de publicación dicen explícitamente que no se configure «Vídeo relacionado».

### 21.6 Entrega — CUMPLE
- **Un solo Short final** con sus elementos de publicación: SHORT_FINAL.mp4, GUION_DEFINITIVO.txt, NARRACION.mp3, SUBTITULOS.srt, PORTADA.png, TITULO_Y_DESCRIPCION.txt y CREDITOS_Y_FUENTES.txt.
- **Todo está exportado y revisado.** No hay versiones alternativas, teaser ni Short promocional en esta carpeta.

## Anexo B. Matriz de aprobación

| Punto | Estado | Comprobación |
|---|---|---|
| La idea se investigó de forma independiente y no procede de un vídeo largo | ✔ | IDEAS_Y_DECISION.md (20 ideas puntuadas) |
| No se reutilizó ni recortó ninguna escena de un vídeo largo del canal | ✔ | la fuente 3--JEQYRQDI no aparece en ningún otro vídeo de la rama `videos` |
| Una sola idea central y una microhistoria completa | ✔ | imagen → contexto → desarrollo → cambio → recompensa → cierre (GUION_DEFINITIVO.txt) |
| El primer segundo es claro y atractivo | ✔ | cabecera visible desde el fotograma 0 y la caja fuerte con «ENTER CODE» |
| Valor antes de cualquier llamada a la acción | ✔ | la llamada a la acción empieza a los 52,5 s |
| No parece una exposición ni un anuncio | ✔ | 20.2 y 20.5 |
| Voz editorial sin mencionar otros canales | ✔ | GUION_DEFINITIVO.txt y WER 0 % |
| Ni «partidas reales» ni la procedencia del gameplay | ✔ | GUION_DEFINITIVO.txt |
| Sin créditos sobreimpresos, nombres de canales ni marcas de agua añadidas | ✔ | revisión fotograma a fotograma; los créditos solo van en la descripción y el comentario fijado |
| Cada elemento nombrado tiene apoyo visual | ✔ | STORYBOARD.md y revisión del archivo exportado |
| Los gráficos complementan la evidencia | ✔ | las tarjetas traducen textos que el juego muestra; la ilustración está rotulada «ILUSTRACIÓN» |
| Spoilers tratados según la guía | ✔ | sin trama; título y portada no revelan la clave ni la lista |
| La voz coincide con el guion y los subtítulos | ✔ | WER 0 %; subtítulos con 0 diferencias de 160 palabras |
| Fluidez revisada en el archivo exportado | ✔ | CONTROL_DE_CALIDAD.md |
| La llamada a la acción invita a seguir el canal, no a ver un vídeo largo | ✔ | «Dale like y suscríbete a Sal y Asfalto» |
| Sin «Vídeo relacionado» configurado ni mencionado | ✔ | TITULO_Y_DESCRIPCION.txt, «AL PUBLICAR» |
| Solo se entrega un Short final | ✔ | carpeta SHORT_INDEPENDIENTE_GTA6_02/ |

## Notas honestas y pendientes
- **Sonido del juego:** el vídeo de origen no trae sonido del juego aprovechable; lleva encima la voz y la música del autor. Por eso los efectos y la música son propios del canal, sincronizados con la imagen. No se presentan como sonido del juego.
- **Imágenes repetidas que quedan:** 3 de 1465 en el original (una en la oficina, una en el tejado y una en el mapa). Son tirones del propio juego o de la captura, de 1/30 s, y no se tocaron.
- **Texto del juego visible:** la ficha del mapa dice en inglés que la banda tiene «a pill operation». Es texto del juego; la narración no lo repite.
- **Publicación:** no puedo subir el Short a YouTube, fijar el comentario ni marcar el contenido sintético. Son pasos de YouTube Studio y están descritos en TITULO_Y_DESCRIPCION.txt.
