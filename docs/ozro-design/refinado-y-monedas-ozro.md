# Refinado OzRo + monedas (WIP)

Estado: **WIP** — diseño cerrado en dirección; falta implementar faucets y tickets. No es roadmap.

## Qué ya existe en el servidor

| Pieza | Estado |
| --- | --- |
| Monedas OzRo (`OzRo_Coin` … `OzRo_Coin_IV`, 35001–35004) | Definidas en `item_db_ozro.yml`; **sin faucet** aún |
| Refinado oficial RE | Activo vía `db/re/refine.yml` + NPCs (Normal / HD / Enriched + Blessing) |
| Tickets anti-break / gacha por tramo | **No existen** (hay que crearlos) |
| Quests/eventos que den monedas | **Pendiente** |

## Auditoría: Normal vs HD vs Enriched vs Blessing

Fuente: `db/re/refine.yml` (grupo arma típico LV1; patrón similar en armadura).

| Tipo | Probabilidad vs Normal | Si falla | Material típico |
| --- | --- | --- | --- |
| **Normal** | Base | **Rompe** el equipo (`BreakBonus` / rate de destroy) | Oridecon / Phracon / Bradium… |
| **HD** | **Misma** rate que Normal | **No rompe**: baja **1** nivel (`DowngradeAmount: 1`) | `HD_*` (más caro / raro) |
| **Enriched** | **Más alta** que Normal (ej. +8: 90% vs 60%; +9: 70% vs 40%; +10: 30% vs 19%) | **Rompe** igual que Normal | `Enriched_*` |
| **Blacksmith Blessing** (6635) | No cambia la rate | En fail: **mantiene el nivel** (no rompe ni baja); se consume la cantidad pedida por tramo (`BlacksmithBlessingAmount`) | Item aparte + el mineral del intento |

Resumen práctico:

- **HD** = mismo riesgo de fail, **soft fail** (bajas 1).
- **Enriched** = más chance de éxito, **hard fail** (rompes).
- **Blessing** = “escudo” oficial: el equipo **no pierde nivel** en fail; el blessing se gasta.

### ¿Item que “absorbe el daño” y se rompe en lugar del equipo?

Sí, el sistema actual lo permite de dos formas:

1. **Reusar Blessing** (6635 o copia custom): ya es exactamente “falla → equipo intacto, se consume el escudo”.
2. **Item sacrificial custom** en un NPC OzRo: en script, si fail → `delitem` el escudo / no tocar refine del equipo. No hace falta tocar el core si el flujo pasa por NPC custom.

HD ya cubre “no quiero perder el item, acepto bajar 1”. Blessing/sacrificio cubre “no quiero ni bajar”. Para OzRo casual, el “safe try costoso” encaja mejor como **Blessing-like + monedas por tramo** (o ticket de tramo), no como HD puro (HD no gasta monedas y la rate no mejora).

## Dirección acordada (sesión diseño)

### Sí

- Refinado **más accesible / menos frustrante / más barato** (aceptable llegar alto en poco tiempo si se farmea).
- **Safe try costoso** que gaste **monedas OzRo** (+ zeny / mats), **más valiosas por rango**.
- El jugador elige: farmear **muchos items fáciles** (ej. katana) vs farmear **monedas** para proteger un item raro (ej. Orc Archer Bow).
- **Tickets gacha custom por tramo** (anti-break +6→+7 solo sirve en ese salto; lo mismo para otros rangos).
- Misión/quest da tickets **random** → acumular → **duplicados canjeables** por más tiradas gacha.
- Faucet de monedas: **quests de cacería/exploración**, recompensas de **eventos**, etc. (hoy no hay fuentes).
- Seguir habiendo dificultad y necesidad de farmear (costo escala; no hay garantía de techo).

### No

- **Salto a +N garantizado** (rompe economía / sensación de progreso).
- **Cooldown** entre intentos (el loop deseado es juntar mats y “ver hasta dónde llega”).

### Aún abierto (implementación)

- Costos exactos por tramo (monedas I–IV × nivel de refine).
- Si el safe try es: solo anti-break, anti-break+rate, o menú (Normal / HD-like / Blessing-like / ticket).
- Tabla de tickets: IDs, tramos (+7, +8, +9…), rate de drop en gacha, tasa de canje de dupes.
- Dónde vive el NPC (¿junto a refinadores oficiales o hub OzRo?).
- Si Blacksmith Blessing oficial queda disponible en paralelo o se sustituye en el flujo OzRo.

## Borrador de economía (sin números finales)

```
Intento normal     → mats + zeny (oficial o OzRo wrapper)
Safe try           → mats + zeny + N monedas del tier del tramo
                     (fail: no rompe; ¿baja 1 o se queda? → preferencia casual: Blessing-like)
Ticket anti-break  → obligatorio en gacha de ese tramo; no sirve en otro salto
Monedas            ← quests cacería / exploración / eventos (faucet a crear)
Tickets            ← gacha de quest; dupes → más gacha
```

Tramos sugeridos (ajustables):

| Salto | Moneda sugerida | Ticket |
| --- | --- | --- |
| … → +7 | Coin I | Anti-break +7 |
| → +8 / +9 | Coin II | Anti-break +8 / +9 |
| → +10 / +11 | Coin III | Anti-break +10 / +11 |
| → +12+ | Coin IV | Anti-break por tramo |

## Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Safe demasiado barato → +20 trivial | Escalar fuerte monedas/tickets por tramo; tickets no transferibles entre saltos |
| Safe demasiado caro → nadie lo usa | Empezar barato (servidor casual); subir si sobra supply |
| Monedas sin sink → inflación | Safe refine + (luego) shops/otros sinks |
| Blessing oficial + OzRo safe = doble vía | Decidir si el NPC OzRo es la única vía “protegida” o conviven |

## Fuera de este doc

Cutins, roadmap cerrado, tiendas de monedas sin faucet, +N garantizado, cooldowns.
