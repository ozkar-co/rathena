# Refinado OzRo + monedas (WIP)

Estado: **WIP** — implementación en rama `feat/ozro-refine-monedas-da09`.

## Piezas oficiales

| Tipo | Rate | Si falla | Rol OzRo |
| --- | --- | --- | --- |
| **Normal** | base | rompe | vía riesgosa |
| **Enriched** | más alta | rompe | farmeable/craft (abrir supply) |
| **HD** | = Normal | baja 1 | alternativa económica (no + Blessing) |
| **Blacksmith Blessing** (6635) | igual | nivel intacto | sink: **2× Moneda de Bronce** (`35004`) c/u |

Blessings oficiales por salto (arma típica): **1 → 2 → 4 → 7 → 11 → 16 → 22**. Eso escala el costo sin tickets por tramo.

## Lore oficial (base)

Texto de cliente / iRO: *“The earnest hearts of every blacksmith in this world are contained within this bottle.”*  
Es item de **cash/eventos**: no hay quest, dios ni NPC canónico detrás. Solo la metáfora de la botella con el anhelo de los herreros. **Sirve de semilla**; lo demás lo inventamos.

## Brainstorm de lore (mini-quest + viaje)

Objetivo: 2–3 NPCs que **obliguen a moverse** (Alberta/barcos, dungeons calientes, items raros), den sentido a Blessings y al faucet de monedas.

### Opción A — Cofradía de la Botella (recomendada)

Tres oficios, una mentira piadosa que se volvió oficio:

1. **Sigrid del Yunque** (forjadora errante, raíces Geffen/Einbroch) — vende Blessings; cuenta que cada frasco guarda el *anhelo* de un herrero que no pudo terminar su obra.
2. **Kael Vidriería** (alquimista, pasa por Al De Baran / Alberta) — sopla y sella las botellas; necesita vidrio de marea, sales y catalizadores.
3. **Nerí de la Chispa** (chamán) — “encierra” en el frasco una chispa de forja antigua. No hace falta nombrarla como dios cash: en Midgard puede ser eco de **Völundr / el Forjador Encadenado** (leyenda nórdica de herrero, no Thor). Las chispas “vivas” salen de lugares donde el metal aún grita: Magma Dungeon, Thor Volcano, forjas de Einbroch, etc.

**Faucet:** **Einar el Carretero** (Alberta) — la carroza de la cofradía volcó en ruta; monedas OzRo de la caja de viaje las están recogiendo los monstruos. Activa drop temporal en **mapa aleatorio**.

**Mini-quests que empujan viaje:**

| Paso | Qué pide | Dónde (ej.) | Para qué |
| --- | --- | --- | --- |
| 1 | Frascos vacíos / Glass Bottle | Alberta muelle / farm simple | “sin vaso no hay bendición” |
| 2 | Vidrio de marea / coral / perlas | barco → Byalan / Sunken Ship | sello de Kael |
| 3 | Ascua viva / Flame Heart / Burn_Stone | Magma / Thor / Einbroch | chispa de Nerí |
| 4 | Reliquia rara de herrero (item medio-raro) | dungeon más duro o MVP menor | “anhelo” que llena el frasco |

Recompensa: Blessings, monedas, o descuento one-shot. Repeatable semanal o por “viaje de la cofradía”.

### Opción B — Un solo legendario

Un blacksmith maldito/bendito (Völundr light) que deja botellas a cambio de que el jugador complete encargos en cada puerto de Alberta. Menos cast, más monólogo. Más fácil de codear; menos “compañía”.

### Opción C — Solo sink + faucet, quest después

Tienda Blessing + Einar/drop ya. Lore corto en mes. Mini-quest cuando haya tiempo. Menos rico, ship más rápido.

### Por qué A encaja

- Respeta el texto oficial de la botella.
- Tres voces = tres hubs (Geffen forja, Alberta mar, Al De Baran/Juno alquimia).
- Barcos de Alberta salen naturalmente en el paso 2.
- HD puede venderlo Sigrid como “temple barato” (baja 1) frente a la botella cara en anhelo/monedas.

## Economía acordada

```
Blessing (6635)  ←  2× Ozro_Bronze_Coin (35004)   // se gastan a montones
Monedas          ←  Einar + drop temporal mapa RNG
Enriched         ←  farm/craft (siguiente slice)
HD               ←  supply barato opcional (slice posterior)
```

Sin +N garantizado, sin cooldown, sin tickets por tramo (aparcados).

## Implementación (esta rama)

| Pieza | Estado |
| --- | --- |
| Doc traducción | `traduccion-npc.md` |
| Tienda Blessing (2 bronce) | NPC Sigrid |
| Faucet monedas (Einar + OnNPCKillEvent) | NPC Alberta |
| Mini-quest cadena A | pendiente (lore cerrado → script) |
| Enriched craft/farm | pendiente |
| HD shop | pendiente |

## API database

`https://ro.ozkr.net/database` (y su API) tienen el item_db vivo del server. Desde el agente cloud a veces Cloudflare bloquea; si hace falta validar drops/names, usar la web en local o el YAML del repo (`db/import/item_db.yml`, `db/re/…`).

## Fuera de este doc

Cutins de estos NPCs (ver cutins WIP), tickets gacha por tramo, +N garantizado.
