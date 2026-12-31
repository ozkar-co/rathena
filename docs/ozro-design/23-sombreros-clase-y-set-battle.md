# Sombreros de clase y set Battle

**Estado:** idea. Nada de esto está en juego.  
**Fecha:** 2026-12-31

Dos vías de equipo third “normalito pero útil”, distintas de los sombreros de Othman ([22](./22-othman-sombreros-quests.md)) y de los sombreros que ya da el cambio de job (`5746`–`5760`).

En este servidor el refinado es fácil y el equipo se rompe poco, así que el muro tiene que ser **obtener** la pieza. El `+7` / `+9` / `+10` llega después, y ahí el ítem ya rinde.

Hoy ningún script ni drop entrega estos IDs.

La vía de obtención de abajo (quest larga por clase, estilo Mirei) queda como primer borrador. El criterio de pruebas, castigo y progreso parcial se está repensando en [24](./24-diseno-quests-pruebas.md).

---

## 1. Sombreros de clase

Hueco superior, ranura 1, nv. ~100, exclusivos de la línea de job. Útiles desde `+0`; varios picos de skill en `+7` o `+9`.

| Id | Sombrero | Línea |
|----|----------|-------|
| 5899 | Black Ribbon | Rune Knight |
| 5903 | Deadman Bandana | Warlock |
| 5898 | Autumn Headband | Ranger |
| 18791 | Shrine Maiden Hat | Archbishop |
| 5907 | Sea Captain Hat | Mechanic |
| 5906 | Oni Horns | Guillotine Cross |
| 5900 | Divine Guard Hat | Royal Guard |
| 18793 | Sorcerer's Night Cap | Sorcerer |
| 5905 | Lyrica Hat | Minstrel (mujer) |
| 5901 | Focus Beret | Sura |
| 5904 | Inconspicuous Hat | Shadow Chaser |
| 5902 | Harvester Hat | Genetic |

Fuera de esta idea:

| Id | Qué | Motivo |
|----|-----|--------|
| 5746–5760 | Circlet / Mitra / etc. del cambio de job | Ya se entregan en la quest de 3rd |
| 19125 | Cylinder Hairband | Posterior y más fuerte (el “este no” de 5902) |
| 18794 | Plain Black Magician Hat | En el cliente (Warlock); **no está** en `item_db` |
| 18795 | Night Sparrow Hat | En el cliente (Wanderer); **no está** en `item_db`. Lyrica pide género mujer |

`5898`, `5899`, `18791` y `18793` hoy se pueden comerciar. El resto de la serie ya viene atado.

---

## 2. Set Battle

Armadura de clase + Battle Cape + botas de clase. Nv. 99. Armadura y botas tienen ranura 1. Todo el set se puede comerciar hoy.

| Pieza | Ids |
|-------|-----|
| Armadura | `15075`–`15085` (GC, RA, LG, RK, NC, SC, SR, AB, WL, WA, GN) |
| Cape | `20719` Battle Cape (`BF_Hood`), compartida |
| Botas | `22020`–`22030`, mismas clases |

El set de 3 baja 10% el daño de demi-humanos y de jugadores, y suma un bono de skill de clase. Cape + botas ya dan un combo parcial. Muchas piezas escalan con el refine (stats, HP/SP, ASPD o skill en `+10`/`+13`/`+14`). Con refine fácil, completar el set es un salto de poder.

---

## Cómo obtenerlos

Criterio: una pieza por personaje; entrega a `+0`; sin tienda, sin drop suelto, sin gacha, sin viajero ni tickets. El tiempo de juego es el costo.

### Sombreros: una quest por clase

Al estilo de Mirei: caza y materiales del mismo tema, pedido por el NPC de la clase o por un maestro que recorra el oficio.

- Gate: job 3rd de esa línea y nv. 100.
- Un capítulo largo (varios días de farm solo), no un recado de una hora.
- El material clave no se compra. Si hace falta un drop raro, tasa baja y el resto de la quest sigue pidiendo trabajo, para que el RNG no sea el único muro.
- Entrega atada al personaje (`getitembound`), también en los cuatro que hoy se comercian.
- Si el sombrero se pierde, no se vuelve a entregar en caliente: hay que repetir la quest o un recado más corto definido al implementar. Hasta decidir eso, no se reentrega.

Un evento semanal **puede** dar un token atado, con tope por cuenta, que acorta un paso de la quest. El token no entrega el sombrero.

### Set Battle: quest por piezas, más larga que el sombrero

Tres entregas, en este orden, para que el combo completo tarde:

1. **Botas** de la clase.
2. **Armadura** de la clase.
3. **Cape** (sirve a cualquier 3rd; una sola por personaje).

Cada paso pide job 3rd, nv. 99+ y una campaña de caza/materiales más larga que la del sombrero. El paso de la cape puede pedir haber cerrado al menos una pieza de clase, para que no circule sola.

Mismo cierre: `+0`, atado al personaje, sin reentrega inmediata.

Un evento **no** da piezas del set. Como mucho, un token atado que sustituye un material de un solo paso, con tope semanal por cuenta.

---

## Balance (por qué tiene que costar obtenerlos)

| Palanca | Sombreros | Set Battle |
|---------|-----------|------------|
| Refine | Muchos saltan en `+7`/`+9`. En OzRo eso se alcanza. El costo es la quest. | Armadura y botas escalan casi todo el tramo. El set completo con refine alto es late. |
| Piezas | Una. | Tres, y el combo de 3 es el premio. |
| Comercio | Atar al entregar. | Atar al entregar (hoy las 23 piezas se comercian). |
| Alts | Quest por personaje. Token de evento, si existe, por cuenta. | Igual. |
| Atajo | Sin zeny, cash, tickets ni gacha. | Igual. Tampoco las tres piezas de un saque. |
| Evento diario ([16](./16-eventos-automaticos.md)) | Premio chico o token parcial. | Ni pieza ni set. |

Con pocos jugadores no hay mercado que frene el precio: el freno es el tiempo y el atado.

Fuera de alcance por ahora: meter `18794`/`18795` al DB, Cylinder Hairband y el resto de headgear third posterior, y armar los NPC.
