# Sombreros de clase y set Battle

**Estado:** idea. Nada de esto está en juego.  
**Fecha:** 2026-12-31

Dos vías de equipo third “normalito pero útil”, distintas de los sombreros de Othman ([22](./22-othman-sombreros-quests.md)) y de los sombreros que ya da el cambio de job (`5746`–`5760`).

En este servidor el refinado es fácil y el equipo se rompe poco, así que el muro tiene que ser **obtener** la pieza. El `+7` / `+9` / `+10` llega después, y ahí el ítem ya rinde.

Hoy ningún script ni drop entrega estos IDs.

La vía de obtención de abajo (quest larga por clase, estilo Mirei) queda como primer borrador. El diseño vigente de los sombreros está en [25](./25-quest-sombreros-clase.md): fabricación en tres etapas, reliquias de dungeon, Materiales de Costura. El marco general está en [24](./24-diseno-quests.md).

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

Los doce sombreros de la serie se pueden comerciar. A `5900`–`5907` se les quitó el atado en el `item_db`.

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

El muro es obtener la pieza: sin tienda, sin drop suelto, sin gacha, sin viajero ni tickets. Los sombreros siguen [25](./25-quest-sombreros-clase.md). El set Battle sigue atado y de a una pieza por personaje.

### Sombreros: fabricación en tres etapas

El diseño vigente está en [25](./25-quest-sombreros-clase.md). Resumen:

- Gate: job 3rd de esa línea y nv. 100. El sombrerero de Alberta no abre el diálogo por debajo de 100.
- El personaje fabrica un sombrero inicial, lo mejora a imperfecto y cierra en el ítem original.
- Las reliquias salen de hablar con NPCs dentro de dungeons sorteados. No son ítems.
- Materiales de Costura: etc. comerciable, se gasta en cada intento. El común cuesta 100.000z; el avanzado, 200.000z.
- Se pueden fabricar varios y venderlos. Si se pierde el sombrero, se empieza de nuevo.
- Un evento no entrega el sombrero.

El borrador Mirei (una quest de caza por clase, entrega atada, una pieza) queda sustituido.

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
| Refine | El inicial no se refina. El imperfecto sí. El definitivo es el original, y muchos saltan en `+7`/`+9`. El costo es fabricar y recorrer dungeons. | Armadura y botas escalan casi todo el tramo. El set completo con refine alto es late. |
| Piezas | Tres etapas. Se pueden fabricar varios. | Tres, y el combo de 3 es el premio. |
| Comercio | Materiales y sombreros se pueden comerciar. Los doce originales ya no están atados. | Atar al entregar (hoy las 23 piezas se comercian). |
| Alts | Quest por personaje. | Igual. |
| Atajo | Sin zeny de tienda, cash, tickets ni gacha. Los materiales sí se pueden comprar a otro jugador. | Sin zeny, cash, tickets ni gacha. Tampoco las tres piezas de un saque. |
| Evento diario ([16](./16-eventos-automaticos.md)) | Premio chico. No entrega el sombrero. | Ni pieza ni set. |

Con pocos jugadores el mercado no frena solo. En los sombreros el freno es el recorrido y el riesgo de fallo. En el set Battle, el tiempo y el atado.

Fuera de alcance por ahora: meter `18794`/`18795` al DB, Cylinder Hairband y el resto de headgear third posterior, y armar los NPC.
