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
| Cerrajero | por definir | Aeropuerto de Lighthalzen (`lhz_airport`). Siempre está. |

`y_airport` y `lhz_airport` son alias de `airport`. `airplane_01` es alias de `airplane`. Las celdas `16,53` y `52,53` pisan suelo transitable, contra el muro norte de cada sala.

Capacidad inicial: **200**. Más adelante **400** y **800**, con otras quests. Eso no se menciona ahora.

Progreso por **cuenta**.

Cutins: Lorenz y el cerrajero, cuando toque implementar. Ahora solo diseño.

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

Atajo ya hablado: sobornar al cerrajero con **1 moneda de oro** abre el mismo derecho a comprar, sin hacer la quest. Las llaves de ese camino cuestan el doble. El diálogo de juego no recita esas cifras.

La quest no se repite: una vez hecha, o sobornada, la cuenta ya puede comprar llaves.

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

Posiciones: lista provisional abajo. Afinar en juego.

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

## Posiciones candidatas (afinar con warp)

Celdas transitables en el GAT. Pueden chocar con el decorado 3D: hay que mirarlas en el cliente.

`@warp airplane x y` y `@warp airplane_01 x y`. Las dos naves comparten plano; no todos los NPC coinciden.

### Lorenz — cabina principal

| Celda | Nota |
|-------|------|
| `36,75` | Noroeste, pasillo |
| `57,78` | Centro-norte |
| `78,75` | Noreste; en el nacional queda cerca de Zerta |
| `40,78` | Norte, lado Kaci/Clarice |
| `70,78` | Norte, lado Zerta |
| `52,84` | Fondo norte |
| `75,84` | Fondo norte-este |
| `66,87` | Fondo norte; en el nacional cerca de la familia Umbala |
| `36,54` | Oeste medio |
| `42,66` | Oeste, pasillo |
| `45,66` | Pasillo oeste |
| `54,66` | Centro |
| `60,60` | Centro |
| `60,66` | Centro |
| `51,48` | Centro-sur |
| `55,45` | Centro-sur |
| `72,48` | Este medio |
| `75,60` | Este |
| `84,54` | Este, borde |
| `42,42` | Suroeste |
| `63,36` | Sur; cerca de Aanos / Shimizu |
| `75,39` | Sur-este |
| `78,45` | Sureste |

### Lorenz — paso y proa

| Celda | Mapa | Nota |
|-------|------|------|
| `96,60` | ambas | Pasillo hacia proa |
| `102,75` | ambas | Cerca del warp; en internacional el warp de cubierta está cerca |
| `228,48` | ambas | Proa, sala baja oeste |
| `237,45` | ambas | Proa, sala baja centro |
| `246,48` | ambas | Proa, sala baja este; en internacional cerca del capitán |
| `231,60` | ambas | Proa; en nacional cerca de Hallen |
| `228,156` | ambas | Cabina alta oeste, cerca del piloto |
| `231,150` | ambas | Cabina alta sur |
| `234,153` | nacional | Cabina alta centro; en internacional cerca del capitán |

Evitar: asientos de pasajeros ya puestos, personal, salidas y warps.

### Maletas — aeropuerto (mismo plano en las 3 terminales)

| Celda | Nota |
|-------|------|
| `14,50` | Sala izquierda, norte |
| `18,50` | Sala izquierda, norte-este |
| `13,45` | Sala izquierda, oeste |
| `14,28` | Sala izquierda, sur |
| `22,24` | Sala izquierda, junto a la salida |
| `50,50` | Sala derecha, norte |
| `54,50` | Sala derecha, norte-este |
| `48,45` | Sala derecha, oeste |
| `55,42` | Sala derecha, centro |
| `50,36` | Sala derecha, medio |
| `54,28` | Sala derecha, sur |
| `50,24` | Sala derecha, junto a la salida |
| `128,38` | Hall, oeste del mostrador |
| `156,38` | Hall, este del mostrador |
| `130,55` | Hall de llegadas, oeste |
| `156,55` | Hall de llegadas, este |

No usar `16,53` ni `52,53`: ahí van los `steelbox`.

### Cerrajero — `lhz_airport`

Candidatas de hall, lejos del personal: `120,36`, `164,36`, `135,28`, `151,28`.

---

## Pendiente

- Afinar celdas de Lorenz, maletas y cerrajero en el cliente.
- Duración del reloj.
- Nombre y sprite del cerrajero.
- Cuántas maletas y si habrá colores distintos.
- IDs de quest e ítems.
- Cutins, al implementar.
