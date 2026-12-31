# Diseño de quests y pruebas

**Estado:** insumo. Nada de esto cierra un diseño ni pide implementación.  
**Fecha:** 2026-12-31  
**Uso:** releer al armar quests, eventos o premios nuevos. Los sombreros de clase y el set Battle ([23](./23-sombreros-clase-y-set-battle.md)) son un caso, no el centro.

En OzRo el refine es fácil y casi no hay mercado. Las dos palancas clásicas de Ragnarok (el equipo se rompe; el drop raro se vende) ya no regulan el acceso. Hay que merecer las cosas de otra forma, sin caer en más kills encima del farm que ya existe.

---

## 1. Qué ya funciona en el servidor

| Sistema | Qué pide | Por qué se siente distinto |
|---------|----------|----------------------------|
| Einar | Estar en la ventana | Urgencia. Si no llegaste, esa tanda se fue. |
| Mina de Einbech | Ventana + picar 8 s sin que te interrumpan | Reloj y ejecución. Los mobs no dan EXP: no es farm. |
| Crimson / Marcus | Investigar, cruzar versiones, acusar | El lore es la prueba. |
| Othman + sombrerero | Gacha con salida | El fallo no deja basura: el sombrero se recicla en bronce. |
| Crimson craft | Juntar, intentar, romper lo fallido en fragmento | Progreso lento; el error vuelve al circuito. |
| Almas de MVP | Contenido limitado | Sello de pelea, mientras no se vuelva un contador de 50. |
| Liora | Cupo de kills + CD de cuenta | Faucet. Cumple otro rol. |
| Mirei | 100+100+100 kills y 1000 fresas | Casi nadie la hace. El diálogo no cambia el trabajo. |

Liora y Mirei pueden seguir existiendo como faucet o sabor. Un premio que tiene que sentirse ganado pide otra prueba.

La prueba de Espadachín pre-renewal (`trash_bin/npc/pre-re/jobs/1-1/swordman.txt`, mapa `job_sword1`) sigue en archivo: tres tramos, 10 minutos, si caés vas a un sótano y perdés tiempo, no el inventario. El 1-1 renewal se queda en un paso; esa prueba no se reactiva tal cual. Sirve como referencia de diseño espacial.

El evento “Poring con nombre correcto” está en [16](./16-eventos-automaticos.md) como `revisar`: no hay script. La destreza sería leer el nombre y no pegarle al Poring de al lado.

---

## 2. Familias de gate

Un gate separa “lo quiero” de “ya lo tengo”. Familias útiles acá:

| Familia | Qué pone a prueba | Ejemplo OzRo |
|---------|-------------------|--------------|
| Tiempo | Atención, calendario | Einar, mina |
| Conocimiento | Observar, recordar, decidir | Crimson |
| Ejecución | Manos, timing, lectura del combate o del mapa | Mina; pasarela del Swordman |
| Decisión | Elegir con costo | Casi no hay: la mayoría de quests tienen un solo camino |
| Recurso escaso | Qué se gasta y qué se guarda | Monedas, almas, fragmentos |
| Riesgo acotado | Apostar sabiendo qué se pierde | Craft Crimson, rama, Othman |
| Presencia | Estar en el lugar correcto | Einar visible 30 min |
| Precisión | No equivocarse de clic o de paso | Poring por nombre; no caer de la pasarela |

Una decisión es interesante cuando hay más de una opción razonable y cada una cuesta algo. “Matá 100 Spore” es un contador.

El flow aparece cuando el desafío sigue de cerca a la habilidad. El farm de kills suele quedar debajo: el jugador ya sabe matar Spore.

Regla práctica: si al sacar el diálogo la quest sigue siendo “trae N de X”, el lore no está haciendo de mecánica.

---

## 3. Castigo: qué se pierde

El castigo hace que valga la pena prestar atención. Tiene que ser legible **antes** de empezar.

### Qué se puede perder

| Qué se pierde | Sensación | Ejemplo |
|---------------|-----------|---------|
| Tiempo de la corrida | “Me equivoqué y se me fue el reloj” | Caer en `job_sword1`; se acaba la ventana de la mina |
| El intento, hasta mañana | “Hoy ya no. Mañana lo hago mejor” | Fallar una prueba diaria |
| Un recurso de intento | Moneda, alma, kit, carga | Entrar a Ecos Tejidos |
| Parte del progreso de esa corrida | Hay que rehacer un tramo | Receta a medias que se arruina |
| El premio ya ganado | Vuelve el modelo de rotura | Casi nunca: sin mercado duele de más |

Conviene conservar el progreso largo (materiales reciclables, lo ya aprendido del mapa o del caso) y cobrar el intento.

### Castigos que enseñan

Un fallo útil deja una lección: en la mina, si te pegan, había que limpiar alrededor de la veta. Un gacha fallido no enseña nada.

Esperar hasta el día siguiente es un castigo de **tiempo de calendario**. Funciona si:

- el jugador sabía que había un solo intento ese día;
- el fallo fue por una decisión o un error propio, no por un dado opaco;
- al día siguiente puede jugar distinto, no solo repetir el mismo clic.

Si el fallo es solo RNG, el día de espera se siente a multa.

### Reciclar

Othman, el sombrerero y los fragmentos Crimson evitan que el error borre la sesión. El recurso cambia de forma. Eso permite un riesgo suave: salió otro sombrero, se recicla, se vuelve a intentar.

La rama sangrienta consume materiales al 70% y no recicla: el fallo duele más y no abre una decisión nueva.

---

## 4. Herramientas del juego

rAthena alcanza para más que diálogo + `getitem`.

**Reloj.** `OnClock`, NPCs que se ocultan, ventanas. Einar y la mina.

**Espacio propio.** Instancias: reglas distintas adentro (sin teleport, sin EXP, un cupo por visita).

**Cuerpo.** `progressbar` que se corta al perder HP. Mapas con `pvp`, `nobranch`, `noteleport`. Pasarelas y celdas `OnTouch` que warpean si pisás mal. Temporizador de mapa, como los 10 minutos del Swordman.

**Atención.** Varios mobs iguales con un nombre distinto. El error es pegarle al que no era. Hace falta anunciar el nombre, spawnear el grupo y detectar el kill correcto (`OnNPCKillEvent` / label de muerte).

**Memoria.** Variables de personaje y cuenta, quest log, máscaras de entrevistas. Crimson.

**Texto.** `mes`, `select` / `prompt`, `menu`. El cliente de RO es un parser de opciones. Casi no hay quests que pidan escribir (`input`). Se puede pedir una palabra, un nombre, un número, con el riesgo de typos y de clientes distintos.

**Economía cerrada.** NPCs que compran o reciclan. Sin mercado, el NPC es la salida.

**Mundo.** Cutins, warps, NPCs que caminan, announce. El escondite y el cofre de [16](./16-eventos-automaticos.md) usan presencia y búsqueda.

Límite real: las interacciones siguen siendo texto y opciones. No hay física de plataformas. “No caer” en RO es no pisar la celda mala, o un warp invisible. La destreza es de cámara, clic y ruta.

---

## 5. Aventuras conversacionales y juegos de texto

Los NPC de RO ya son un juego de texto: habitación (el mapa), interlocutor, opciones. Las aventuras clásicas enseñan qué hace que eso no sea un peaje.

**Parser vs menú.** Zork pedía escribir `abrir buzón`. El parser castiga la frase mal dicha y premia probar verbos. En RO el menú es más amable y más fácil de spoilear: se ven todas las opciones. Un `input` recupera un poco de parser (hay que saber qué decir) y mete fricción de tipeo.

**Estado del mundo.** En una buena aventura, hablar con alguien cambia lo que otro dice después. Crimson hace eso con las entrevistas. Un NPC que siempre suelta el mismo párrafo es un cartel.

**Información incompleta.** El jugador no ve el inventario de pistas si el diseño no se lo muestra. Un diario, un quest log o un NPC que resume lo dicho evitan que el misterio sea “olvidé el diálogo de hace tres mapas”.

**Preguntas limitadas.** Cada pregunta cuesta tiempo o cierra una rama. Acusar antes de tiempo es una decisión. Preguntar todo y después elegir sin costo es un cuestionario.

**Mentira y punto de vista.** Un sospechoso puede equivocarse. El jugador cruza versiones. Eso es Crimson. Trivia de lore del propio servidor (Einar, la mina, Marcus) usa conocimiento de haber jugado. Trivia de Wikipedia usa otra habilidad.

**Objetos con uso.** En una aventura de texto, el ítem se combina o se muestra. En RO: entregar el arma correcta, enseñar un fragmento, llevar el kit al banco de trabajo.

**Tono.** Instrucciones precisas, dichas una vez, como el Swordman que avisa que no va a repetir. Si el texto se puede saltar sin costo, nadie lee.

**80 Days / Sorcery** (elige tu camino) se parecen más a RO que Zork: opciones visibles, estado oculto, consecuencias. El mapa de RO añade caminar, lo que el texto puro no tiene.

Pistas para NPCs custom:

- pocas opciones, cada una con consecuencia;
- un dato que solo aparece si fuiste a otro lado;
- un límite (preguntas, tiempo, un intento);
- un resumen para no depender de la memoria del chat;
- fallar cierra esa ronda, sin borrar el conocimiento del jugador.

---

## 6. Pruebas de destreza y atención

### Espacio (pasarela)

La prueba pre-re de Espadachín: tres cursos, caer al sótano, volver, el reloj sigue. El castigo es tiempo dentro del intento. Rendirse o quedarse sin minutos: no pasás. Se puede reintentar.

Para OzRo: un mapa o instancia corta, celdas trampa, un objetivo al otro lado. Sirve como examen de atención espacial. El 1-1 de job no vuelve a esto; una quest custom sí puede tomar la idea.

### Nombre correcto (Poring)

Varios Porings, un nombre anunciado. Pegarle a otro es el fallo: se pierde el intento, o se acaba el evento, o hay que esperar. La habilidad es leer y apuntar, no el DPS.

Riesgo: lag, clic en área, mascotas o skills de área. Hay que definir si un AoE que mata al Poring correcto vale, y si matar al incorrecto falla la ronda.

### Tiempo límite con instrucciones

“Hacé exactamente esto, en este orden, antes de que cierre.” Lee una vez, ejecutá. El Swordman avisaba que no repetía las reglas. Encaja con un craft de sombrero: el NPC da la receta, el jugador la sigue en un banco con reloj.

### Combate con reglas

La mina ya corta el picado si baja el HP. Una instancia puede pedir no usar pociones, no morir, o matar en cierto orden. Ecos Tejidos hoy es más “pagar almas y pelear” que un examen.

---

## 7. Sombreros: vías que vale la pena rumiar

Ninguna está elegida. Sirven para ver tensiones.

### A. Kit difícil + elección

Un “kit de sombrerero” (nombre tentativo) cuesta de conseguir. Puede fallar al fabricarlo. Hacen falta varios. Con el kit, el jugador elige qué sombrero quiere.

El riesgo suave: a veces sale otro; ese otro se recicla (bronce, fragmento, parte del kit). El fallo no borra la semana.

Abierto: ¿el kit es por clase o genérico? ¿cuántos kits por sombrero? ¿el reciclaje devuelve kit o solo moneda?

### B. Hacerlo uno mismo, con receta y reloj

El jugador sigue instrucciones precisas en tiempo límite: orden de materiales, un paso en la ventana de Einar, un clic correcto. Fallar arruina esa tanda; el día siguiente hay otra. Encaja con el castigo de “esperar a mañana”.

Abierto: ¿las instrucciones se pueden releer? ¿el reloj es de la ventana del mundo o de un timer propio?

### C. El mismo sombrero, por capas

El básico (casi solo DEF) es fácil. Los efectos se agregan en pasos. Cada paso deja un sombrero usable. Cambia el script y la descripción.

Tres formas técnicas, distintas en cliente y servidor:

| Forma | Qué ve el jugador | Costo |
|-------|-------------------|--------|
| Varios IDs, mismo View | Ítems distintos, misma apariencia; la desc del cliente cambia | Hay que cargar IDs nuevos o huecos |
| Un ID, script según variable del personaje | El ítem es el mismo; el bonus depende de flags | La desc del cliente no cambia sola |
| Un ID, opciones / enchant en el ítem | El progreso viaja en el objeto | Encaja con comercio si no está atado |

Si el premio es de clase y atado, la variable de personaje alcanza para el bonus. La descripción del cliente solo cambia si hay IDs o un parche de `itemInfo`.

Abierto: ¿el básico se puede farmear en cantidad? ¿cada capa pide una prueba distinta? ¿se puede fallar una capa y quedarse con la anterior?

### D. Quest por clase, estilo Mirei

Lo que hoy dice [23](./23-sombreros-clase-y-set-battle.md): caza temática larga. Con lo visto de Mirei y Liora, esa vía sola probablemente no se juegue.

Puede quedar como un paso de materiales, no como la prueba.

---

## 8. Competencia con pocos jugadores

No hace falta un ranking grande.

- Contra el reloj y contra uno mismo: la ventana cierra; la mina tiene vetas finitas.
- Contra el contenido: un encuentro que se puede perder.
- Contra la información: cerrar un caso, acusar con menos entrevistas. Un caso del día compartido, sin PvP.
- Contra otros, un rato: La Purga, con aviso.

Si el único premio del mes sale de un 1v1, dos de tres jugadores quedan afuera. El que no gana puede llevarse progreso, fragmento o un reintento más barato.

---

## 9. Combinar palancas

Para un premio útil, una combinación típica:

1. Sello de entrada: nivel, job, pacto.
2. Prueba: combate, deducción, pasarela, receta con reloj, nombre correcto.
3. Costo de intento: ventana, moneda, kit, alma. Reciclable si falla.
4. Cierre: una entrega, atada, `+0`.
5. Reintento: mañana, o la próxima ventana. El progreso largo se conserva.

Einar funciona como gate de muchas quests porque el costo es estar presente. Hay que mirar zona horaria y hábitos reales del server.

---

## 10. Qué evitar

- Contadores de kills como prueba principal.
- Drop raro sin NPC de salida.
- RNG como único juez.
- Lore que no cambia lo que hay que hacer.
- Castigo que borra progreso largo.
- Premios de poder detrás de una quest que nadie abre.
- Un solo intento diario cuyo fallo es un dado opaco.
- Receta con reloj cuyas instrucciones no se pueden cumplir por lag o por un NPC que no responde.

---

## 11. Preguntas abiertas

Para seguir pensando, sin cerrar ahora.

### Castigo y reintento

- ¿El “hasta mañana” es por personaje o por cuenta?
- ¿Fallar gasta el kit / la moneda, o solo el intento del día?
- ¿Cuántos intentos por día son demasiados para que el castigo deje de importar?
- ¿Un fallo a mitad de receta devuelve materiales, fragmentos, o nada?
- ¿El premio ya obtenido se puede perder alguna vez, o nunca?

### Atención y habilidad

- ¿Qué pruebas se pueden hacer con lag y con el cliente actual sin que el fallo sea injusto?
- ¿Un AoE que mata al Poring correcto cuenta como acierto?
- ¿La pasarela se hace en mapa abierto o en instancia?
- ¿Las instrucciones de un craft se pueden releer, o el Swordman tenía razón en no repetirlas?

### Texto y NPCs

- ¿Alcanza el menú, o alguna quest debería pedir `input`?
- ¿El jugador necesita un diario de pistas, o el NPC que resume alcanza?
- ¿La trivia pregunta lore de OzRo, del RO oficial, o del ranking web?
- ¿Un caso compartido entre jugadores ayuda, o se spoilea en Discord igual?

### Progreso parcial

- ¿Un sombrero a medias (solo DEF) ya cambia el juego, o es solo un ticket hacia el bueno?
- ¿Las capas se ven en la descripción del cliente?
- ¿El set Battle también se arma por capas, o pide piezas enteras?

### Kits y elección

- ¿El kit es el premio difícil, y el sombrero es la elección fácil?
- ¿Elegir mal (sale otro sombrero) es aceptable si se recicla?
- ¿Un Genetic puede fabricar el sombrero de otra clase para un alt, si el kit es genérico?

### Encaje con lo que ya existe

- ¿Los sombreros de clase piden ventana de Einar, mina, almas, o ninguna de las tres?
- ¿Crimson ya cubre el cupo de “quest de misterio”, o hace falta otra?
- ¿Liora y Mirei se quedan como faucet, y las pruebas nuevas no las copian?
- ¿Qué horario de ventanas es jugable para quien entra de noche?

### Alcance

- ¿Esta caja de herramientas aplica igual al set Battle, a premios cosméticos y a llaves de instancia?
- ¿Qué se documenta acá cuando una idea se cierre, y qué pasa a un archivo propio?

---

## 12. Cinco preguntas para una quest nueva

1. ¿Qué tiene que **hacer** el jugador, además de acumular?
2. ¿Qué **decisión** toma, y qué le cuesta cada opción?
3. ¿Cómo **falla**, qué pierde, y qué conserva al reintentar?
4. ¿Dónde está la **habilidad**, para que la segunda vez le vaya mejor?
5. ¿Qué hace **escaso** el premio, ahora que no se rompe y no se vende?
