# Refinado OzRo + monedas (WIP)

Estado: **WIP** — dirección simplificada. Sin tickets por tramo como eje; el costo alto sale de la suerte + Blessings que escalan.

## Piezas oficiales que reutilizamos

| Tipo | Rate | Si falla | Rol en OzRo |
| --- | --- | --- | --- |
| **Normal** | base | rompe | vía barata / riesgosa |
| **Enriched** | más alta (sigue rompiendo) | rompe | mats farmeables/craft → menos frustración |
| **HD** | = Normal | baja 1 (no rompe) | alternativa **económica** al Blessing |
| **Blacksmith Blessing** (6635) | no cambia rate | nivel intacto; se gasta N blessings | sink principal de monedas |

Cantidades oficiales de Blessing por salto (arma típica, desde el tramo donde aplica): **1 → 2 → 4 → 7 → 11 → 16 → 22**. Eso ya es el “rango”: +alto = más blessings por intento = más monedas, sin items custom por salto.

HD + Blessing **no se usan juntos** (no tiene sentido: Blessing ya evita bajar). El jugador elige:

- **Enriched** (más chance, puede romper) ± **Blessing** (caro, equipo intacto), o
- **HD** (barato, soft fail −1), o
- **Normal** puro (apuesta).

## Dirección acordada

### Sí

- **Enriched** farmeable y/o fabricable (abrir supply; hoy están trade-locked en item_db).
- **Blessings comprables con monedas OzRo** (tienda NPC). El gate caro son los niveles altos: rate baja + más blessings por intento.
- **HD** como vía económica opcional (no favorita, pero útil).
- Refinado accesible/casual: llegar alto en días/semana OK si se farmea; sigue habiendo suerte y grind.
- **Faucet de monedas**: NPC con lore + evento temporal de drop en mapa aleatorio (ver abajo).
- Sin **+N garantizado**, sin **cooldown**.

### No (o aparcado)

- Tickets anti-break / gacha **por tramo** como sistema principal (se “pierden los rangos” custom; el escalado oficial de Blessing basta). Se puede retomar luego si hace falta otro sink/gacha.
- Safe try que cobre monedas *en el momento del refine* además de comprar Blessings (redundante si Blessing ya se paga en monedas).

### Aún abierto (números / implementación)

- Precio en monedas por Blessing (¿1 coin? ¿tier de coin según pack?).
- Receta/drop de Enriched (cuántos Oridecon/Elunium, qué mobs, craft NPC).
- Supply de HD (¿mismo faucet craft barato? ¿drop menor?).
- Cuántas monedas I–IV existen en el drop event (¿solo Coin I al inicio?).
- Si hay que relajar `Trade:` de Enriched/HD/Blessing para economía de jugadores.

## Faucet: “bolsa / carroza perdida”

Lore (borrador): un NPC perdió la bolsa de monedas OzRo / se le rompió la carroza; las monedas se esparcieron y los monstruos las están recogiendo. Pide ayuda.

Loop:

1. Hablar con el NPC → activa (o informa) un **mapa aleatorio** por un tiempo.
2. En ese mapa, los mobs tienen **drop adicional temporal** de monedas OzRo.
3. Al acabar el timer → otro mapa / cooldown global / “vuelve mañana”.
4. Opcional: el NPC vende Blessings a cambio de monedas (mismo hub = lore + sink).

Encaja con eventos y no requiere quests largas al día 1. Cacería/exploración/eventos mayores pueden sumar después.

## Economía (borrador)

```
Enriched     ← farm / craft (abrir supply)
HD           ← supply barato (opcional; soft fail)
Blessing     ← tienda por monedas OzRo  ←── sink
Monedas      ← NPC lore + drop temporal en mapa RNG
Intento      → mineral (Normal|Enriched|HD) + zeny
             + Blessings si el jugador las equipa al intento (oficial)
```

## Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Blessing muy barata → +20 trivial | Subir precio coin; el N oficial ya escala 1…22 |
| Enriched abundante + Blessing barata | Empezar Enriched “molesto de craftar”, no free |
| Drop event farmeable AFK | Cap de tiempo, mapa con mobs activos, rate baja |
| Inflación de monedas sin sink | Tienda Blessing primero; luego otros sinks |
| HD + Blessing confusion | UI/NPC: explicar exclusión; no bundlear |

## Fuera de este doc

Cutins, roadmap cerrado, +N garantizado, cooldowns, tickets por tramo (aparcados).
