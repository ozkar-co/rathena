# Almacenamiento de aeropuerto

**Estado:** `diseño` — aún no arrancado.  
**Sustituye** la nota suelta de extra storage en [ideas-futuras.md](./ideas-futuras.md).

Depósito extra (`openstorage2`), aparte del de Kafra. Se abre en las terminales de Einbroch, Juno y Lighthalzen. La quest la da Lorenz, un viajero de las aeronaves.

---

## Piezas

| Pieza | Sprite | Dónde |
|-------|--------|--------|
| Lorenz | `4_EP16_WOLF` (`10128`) | Una posición a la vez, en `airplane` o `airplane_01`. Visible para todo el servidor. |
| Maleta | `4_EP19_SUITCASE` (`10459`) | Aeropuertos. Siempre visibles. Colores extra: sprites nuevos, pendientes. |
| Depósito | `4_STEELBOX` (`10249`) | `airport` / `y_airport` / `lhz_airport`, `16,53` y `52,53`, mirando al sureste (dir. 5). |
| Cerrajero | por definir | `lhz_airport` `120,43`. Siempre está. |

`y_airport` y `lhz_airport` son alias de `airport`. `airplane_01` es alias de `airplane`. Las celdas `16,53` y `52,53` pisan suelo transitable, contra el muro norte de cada sala.

Capacidad inicial: **200**. Más adelante **400** y **800**, con otras quests. Eso no se menciona ahora.

Progreso por **cuenta**.

Siguiente paso de arte: elegir sprites de maletas y NPCs, extraerlos para editarlos, y generar cutins de Lorenz y del cerrajero.

---

## Lore

Lorenz viaja mucho y siempre pierde la maleta. No se retira. Gracias al almacenamiento del aeropuerto nunca pierde lo importante: sabe que lo encontrará en su destino.

El jugador no sabe que ese almacenamiento existe. Lorenz se lo explica y le da una de sus llaves para que lo compruebe.

Si la pierde o necesita más, el cerrajero está siempre en el aeropuerto de Lighthalzen.

En diálogo **no** se mencionan precios, ni que la llave se gasta, ni jerga de sistema. Voz: [traduccion-npc.md](./traduccion-npc.md).

---

## Quest

1. Hay que encontrar a Lorenz en una aeronave. Se mueve; puede tocar viajar, o estar de suerte y hallarlo donde se le dejó.
2. Pide ayuda con la maleta perdida. No sabe en qué vuelo se la llevaron.
3. En los aeropuertos hay varias maletas. Una, al azar, es la suya. El color puede servir de pista cuando existan variantes.
4. Sin quest activa, la maleta responde con un diálogo simple (equipaje ajeno).
5. Al encontrar la correcta, se oculta para ese jugador y se la lleva.
6. Si vuelve al mapa, esa celda muestra otra vez una maleta y se comporta como las demás. Sin diálogo que lo explique.
7. Se la entrega a Lorenz, otra vez en alguna aeronave.
8. Lorenz agradece, explica el almacenamiento y entrega una llave.
9. El jugador agradece. Lorenz indica que el cerrajero de Lighthalzen tiene más, si hace falta.

La quest no se repite: una vez hecha, la cuenta compra llaves al precio de quest. El soborno abre el mismo derecho a comprar; esa ruta está abajo.

---

## Reloj de Lorenz

Visible para todo el servidor. Un solo Lorenz activo. Reloj interno: alterna nave y celda. El horario no se muestra.

Siempre está en **alguna** aeronave. Cambia de sitio, también dentro de la misma nave, para obligar a recorrer.

Duración de cada estancia: pendiente.

Al implementar: duplicados ocultos en cada celda candidata; el reloj muestra uno. Eso es hide global, no cloak por personaje.

---

## Maletas

Siempre visibles. Interacción útil solo con la quest activa.

La correcta se elige al azar al empezar la búsqueda, por cuenta.

Ocultar solo esa maleta, y solo para quien la encontró. Al salir y volver al mapa, el cloak por personaje se cae solo: encaja con “ahora es otra maleta”. No usar cloak para el resto del diseño.

Posiciones: lista aprobada abajo.

---

## Storage y llaves

Notas de autor. No van al diálogo.

| Regla | Valor |
|-------|--------|
| Apertura | Consume 1 llave |
| Precio quest | 10.000 zeny |
| Precio soborno | 20.000 zeny |
| Stock | Se pueden comprar varias; se pueden guardar |
| Si no hay llave | El depósito no abre; se compra otra en Lighthalzen |
| Storage Kafra | Sigue en 800; este es otro depósito |
| Tope técnico | 800 por storage (`MAX_STORAGE`) |

Ítems nuevos: llave y, si hace falta, maleta de quest. Hueco libre desde `35009`. Nombre en español. Sin marca de servidor en boca del NPC.

Hace falta tabla SQL propia, ID en `inter_server.yml` y NPC con `openstorage2`. Hoy el extra no está configurado.

---

## Posiciones

`@warp airplane x y` y `@warp airplane_01 x y`. Las dos naves usan las mismas celdas de Lorenz.

### Lorenz — aprobadas en cliente

Mismas celdas en `airplane` y `airplane_01`. El reloj elige una de esta lista.

Cabina: `57,78` `70,78` `52,84` `75,84` `45,66` `54,66` `60,60` `60,66` `51,48` `55,45` `72,48` `75,60` `84,54` `42,42` `63,36` `78,45` `79,39`

Paso y proa: `104,76` `226,40` `237,45` `231,60`

### Maletas — aprobadas en `airport`

Celdas tomadas en cliente. Mismo plano en `y_airport` y `lhz_airport`; el personal no coincide.

Salas: `10,47` `18,38` `24,43` `32,47` `39,42` `36,33` `30,23` `49,33` `57,37` `23,25` `36,18`

Hall: `164,41` `191,33` `170,42` `154,43` `142,29` `138,34` `118,43` `96,42` `85,32` `113,34` `126,22` `138,45`

`138,34` salió dos veces en el cliente; queda una sola.

No usar `16,53` ni `52,53`: ahí van los `steelbox`.

### Cerrajero — `lhz_airport`

Aprobado en cliente: `120,43`.

---

## Cerrajero

Vende llaves del almacenamiento aeroportuario. El servicio es solo para **clientes distinguidos**: quien ya hizo la quest de Lorenz, o quien recorrió el soborno.

Sin ese derecho, el diálogo se niega. No menciona precios, ni que la llave se gasta, ni el reloj interno.

### Soborno

Progreso por cuenta.

1. Hablar **10** veces. Siempre la misma negativa: el servicio es solo para clientes distinguidos.
2. Tras la décima, el diálogo cambia apenas: *quizás podamos hacer algo*. Así durante **6 horas**. No dice nada del plazo ni del soborno.
3. Pasadas esas 6 horas, ofrece ayudar a cambio de **1 moneda de oro**.
4. Si acepta y entrega la moneda, la cuenta puede comprar llaves. Ese camino cobra el doble.

Si mientras tanto se completa la quest de Lorenz, esa ruta tiene prioridad y cancela el soborno.

Si ya recorrió el soborno y después completa la quest, pasa al precio de quest.

---

## Pendiente

- Revisar si las maletas de `airport` sirven igual en `y_airport` y `lhz_airport`.
- Dirección del cerrajero.
- Duración del reloj de Lorenz.
- Nombre y sprite del cerrajero.
- Sprites de maletas y NPCs: elegirlos, extraerlos y editarlos.
- Cuántas maletas visibles a la vez, y si habrá colores distintos.
- IDs de quest e ítems.
- Cutins de Lorenz y del cerrajero.
