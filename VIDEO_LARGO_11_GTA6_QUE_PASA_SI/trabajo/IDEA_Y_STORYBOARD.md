# Vídeo largo 11 · Idea, experiencia, progresión y storyboard

Este documento se escribió **antes** del guion, y el guion (`engine/videos/qp.py`) se escribió encima de este storyboard. El storyboard final, con los tiempos reales del montaje, lo genera el motor en `trabajo/STORYBOARD.md`.

---

## 1. La idea (decisión tomada)

**«¿Qué pasa si…? Puse a prueba GTA 6 con 4 experimentos»**

### Por qué este formato

Investigué 856 vídeos de GTA 6 del mercado hispano publicados desde el lanzamiento. Lo que más se ve es el experimento «¿qué pasa si…?»:

- **En Shorts:** los «ESTO PASA SI…» más vistos rondan los 7–9 millones de vistas cada uno.
- **En vídeos largos (sin contar los directos):** «¿QUÉ PASA SI TIENES 6 ESTRELLAS?» (3,3 M) y «+60 DETALLES REALISTAS» (3,1 M).

El formato funciona porque cada pregunta es una promesa concreta, y la respuesta solo se ve jugando.

### Las cuatro preguntas

Elegí cuatro experimentos **reales**, grabados y cronometrados por cuatro jugadores distintos, que el canal no había usado. Van ordenados como una escalera, del más inocente al que rompe el juego, y cada escalón cambia de tono:

| Escalón | Pregunta | Tono | Giro |
|---|---|---|---|
| 1 | ¿Cuánto dura un tanque de gasolina? | Curiosidad | El superauto robado tenía rastreador: sin gasolina, llega la policía |
| 2 | ¿Seis estrellas con una sola bala? | Comedia | Jason, escondido 45 min detrás de un refrigerador… y al final, una granada |
| 3 | ¿Cuánto tardan en llamar si dejas un cuerpo? | Humor negro y escándalo | Una hora sin que nadie llame, y cuando llaman, no es por el muerto |
| 4 | ¿Qué hay más allá del mapa? | Épica de fracasos | Lo consigue con un paracaídas… y muere afuera |

### Por qué esta y no otra

| Concepto | Motivo |
|---|---|
| **4 experimentos (elegido)** | El formato más visto en español; cuatro giros reales; partidas con sonido; cronómetros en pantalla que prueban los datos |
| «+60 detalles realistas» | Es una lista sin progresión, y el canal ya tiene vídeos de detalles |
| ¿Qué pasa si tienes 6 estrellas? (solo) | Ya está muy hecho; aquí va como un escalón, con un ángulo nuevo (una sola bala) |
| El cuerpo (solo) | Da para el Short (SHORT_22); en el largo es el escalón central |

---

## 2. Experiencia del espectador

1. **0:00 · Desconcierto.** Una mujer pasa junto a un cadáver y un helicóptero queda clavado en el cielo: «Esto es GTA 6… cuando le haces las preguntas equivocadas».
2. **0:10 · El mapa del viaje.** Cuatro preguntas, cada una con su imagen, y la portada «¿QUÉ PASA SI…?».
3. **La gasolina.** El precio del tanque (24 $), el indicador que pasa de verde a naranja y a rojo, y el motor que se apaga. Después, el duelo sedán contra Infernus, con un marcador propio. Remata con un castigo cómico: el rastreador y la policía.
4. **Seis estrellas.** La teoría de IGN, el único disparo, Jason detrás del refrigerador y el tropiezo (la sexta estrella no llega). Remata con la granada.
5. **El cuerpo** (escalón central y más largo). La regla y los cuatro lugares. El pueblo junto a la carretera es la referencia. El lago es el absurdo creciente:
   - los pájaros;
   - la policía arrestando a otro («¿arena para gatos?»);
   - 13 minutos;
   - una mujer que pasa;
   - un vecino provocado;
   - una hora.

   Llega el giro (la radio: llaman porque alguien movía el cuerpo), después el contraste (Vice City, el pantano) y la ironía (en Starfish Island, la única llamada es por una explosión). Cierra un ranking.
6. **Salir del mapa.** Cuatro intentos, cada uno más loco: lancha, hidroavión sin paracaídas, el glitch del teléfono y el helicóptero contra la pared invisible. El paracaídas la atraviesa, a Jason le da hambre en pleno récord, el marcador desaparece del mapa… y muere: «Escapar, sí se puede. Sobrevivir afuera… todavía no».
7. **Cierre.** «¿Qué experimento harías tú?», la invitación a suscribirse y la pantalla final.

## 3. Reglas de producción aplicadas

- **Solo partidas reales de GTA 6, con su sonido.**
  - Todas las fuentes llevan comentarista. Bajo la narración suena la pista sin voces (Demucs).
  - El original solo se oye donde comprobé, con reconocimiento de voz, que el autor calla: el arresto y la radio de la policía.
- **Primero se ve, luego se explica.**
  - Cada escalón abre con la imagen de la pregunta.
  - Los diálogos del juego se traducen abajo.
- **Nada repetido.** Ningún momento de la partida se usa dos veces; el gancho usa segundos que no vuelven a aparecer.
- **Sin rótulos ajenos:**
  - las tarjetas de resultados de MotiveGTA se sustituyen por gráficos propios;
  - se evita la pantalla partida de IGN;
  - la cámara de Frosher queda fuera con un recorte desde 4K (`qp_windows.json`).
- **Créditos:** solo en la descripción y en el comentario fijado.

## 4. Datos y de dónde salen

| Dato | Fuente | Se ve / se oye |
|---|---|---|
| Recargar cuesta 24 $ | MotiveGTA, 52 s | Menú «REFUEL ($24)» |
| Lista de gasolineras descubiertas | MotiveGTA, 184 s | Menú «Gas Stations» |
| Sedán: 28 min, 29,8 millas (vuelta + 5,4) | MotiveGTA (su narración y su tarjeta) | Marcador propio |
| Infernus: 18 min, 26,5 millas | MotiveGTA (su narración y su tarjeta) | Marcador propio; el nombre «PEGASSI '96 INFERNUS» en pantalla |
| Rastreador; policía junto al Infernus | MotiveGTA, 404–428 s | Icono del rastreador y patrullas |
| La pareja controlada por el juego no muere ni se queda sin balas | Teoría de IGN (atribuida) | — |
| 45 minutos detrás del refrigerador | IGN (su narración) | Planos fijos de la pelea |
| Cinco estrellas; la sexta llega con una granada | IGN, 149–168 s | Indicador de búsqueda; granada |
| Pueblo: llaman al minuto; el sheriff, en menos de 2 | jmwFILMS (cronómetro 02:05; «a minute and 47 seconds») | Binoculares |
| Lago: 13 min, 42 min, «1hr 52s» | jmwFILMS, cronómetro y rótulo | En pantalla |
| La radio: «agresión a un cadáver en Grayson» | jmwFILMS, 816 s | Se oye |
| Vice City: 2:50 encontrado; policía antes de 5 min | jmwFILMS (02:50:54; «four minutes fifty») | En pantalla |
| Starfish Island: 15 min sin nadie; llamada por una explosión | jmwFILMS (cronómetro; radio a 1350 s) | En pantalla / se oye |
| Pantano: llaman a los 30 s; la policía en unos 2 min | jmwFILMS (su comentario) | En pantalla |
| Techo de vuelo (línea roja); pared invisible | Frosher, 221–251 s | Altímetro; helicóptero quieto |
| «Hungry»; el marcador fuera del mapa | Frosher, 342 s y 358–364 s | En pantalla |
