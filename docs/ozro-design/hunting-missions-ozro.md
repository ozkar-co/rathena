# Hunting Missions OzRo (WIP)

Estado: **brainstorm / diseño** — rehacer desde cero (inspiración en Euphy/Hercules en `trash_bin/`, **sin reusar código**).

Fuera de scope ahora: cutins, refine.

## Objetivo

Loop diario/semanal de cacería casual:

1. Un **tablero viajero** aparece en **1 de 7 ciudades** según el día.
2. Misión: cazar N mobs (lista armada con mapa + dificultad real, no solo level).
3. Paga **zeny** (escala con dificultad) + **1× Moneda de Plata OzRo** (`35003`).
4. La plata alimenta un **gacha de sombreros / vanity “pro pero no tanto”** (tiers por rareza/precio viejo).

## Ciudades (1 por día)

Propuesta Rune-Midgard clásica:

| Día (`gettime(4)`) | Ciudad | Mapa |
| --- | --- | --- |
| 0 Domingo | Prontera | `prontera` |
| 1 Lunes | Izlude | `izlude` |
| 2 Martes | Geffen | `geffen` |
| 3 Miércoles | Payon | `payon` |
| 4 Jueves | Morocc | `morocc` |
| 5 Viernes | Alberta | `alberta` |
| 6 Sábado | Al De Baran | `aldebaran` |

Implementación: **7 duplicates** del mismo NPC + `enablenpc` / `disablenpc` en `OnClock0001` (y `OnInit`). Visible solo el del día.

## Dos NPCs o uno

| Opción | Pros | Contras |
| --- | --- | --- |
| **A. Pareja viajera** (recomendado): Cazador + Relicario en la misma ciudad del día | Sink y faucet juntos; obliga a visitar la ciudad | Si llegás tarde, no gacheás |
| **B. Cazador rota; gacha fijo** (p. ej. Prontera) | Siempre podés gachar | Menos “viaje”; plata se gasta sin ir al board |
| **C. Un solo NPC** con menú misión/gacha | Menos sprites | Mezcla roles; lore más floja |

**Recomendación:** A — misma “oficina móvil”, dos voces.

## Lore (borrador)

**Los Rastreadores de Midgard** (nombre ajustable): tras años de cacerías sin control, el reino quiere **censos** de monstruos: cuántos hay, dónde, qué tan peligrosos son. No son mercenarios de guild; son encuestadores armados.

- **Liora** (cazadora / tablero): asigna rutas del día.
- **Othman** (relicario / gacha): canjea plata por “trofeos de campaña” (sombreros de botín viejo, no endgame).

### Mini-quest gate (cuenta)

1. Hablar con Liora el día que esté en **Prontera** (o siempre hay un recluta estático en Prontera que te manda al tablero del día — por definir).
2. Prueba: llevar un informe + drop común de un mob fácil en un mapa concreto (ej. 10× Jellopy de `prt_fild08` / Poring) **o** matar N mobs marcados una sola vez.
3. Flag cuenta `#ozro_hunt_ok = 1` → misiones diarias desbloqueadas.
4. Othman solo gacha si `#ozro_hunt_ok`.

Corta, lore-friendly, sin Hercules.

## Misiones (pool)

### Qué no hacer

- SQL random del script Euphy (`ID < 2000` + card drop) tal cual.
- Contar solo `level` del mob.

### Qué sí

Curar un pool (generado offline desde la API + revisado a mano) con por cada entrada:

| Campo | Fuente |
| --- | --- |
| Mob ID / nombre | API `/api/mobs` |
| Mapas accesibles | `/api/maps/...` + `hasWorldSpawn` / spawns |
| Región | preferir RM; ampliar después |
| Score de dificultad | fórmula OzRo (abajo) |
| Banda | Fácil / Media / Dura / Élite |
| Cantidad a matar | según banda (ej. 60 / 40 / 25 / 15) |
| Zeny reward | f(score, cantidad) |

**Fórmula propuesta de score** (no viene lista en la API; se calcula):

```
score ≈ level*10
      + log10(hp+1)*20
      + (atk+atk2)/10
      + (aggressive ? 40 : 0)
      + (cast_sensor / detector bonuses)
```

Blacklist: MVPs, instancias, meta/E_, quest-only, maps no accesibles, densidades absurdas.

La lista vieja / query Euphy sirve de **semilla** de mobs “con card” clásicos; se revalida con API (mapa + score).

### Estructura de una misión

- 1 misión activa por cuenta (no por char, para no multi).
- 1–3 objetivos (sub-cazas) del mismo día / banda cercana al BaseLevel ± margen, o elección de banda.
- Abandonar: gratis con cooldown corto **o** costo zeny (definir).
- Party: contar kills en pantalla/mapa (como idea Euphy) — v1 puede ser solo kills del char.

## Recompensa

| Pieza | Valor |
| --- | --- |
| Zeny | escala con score × kills (números al implementar) |
| Moneda de Plata | **siempre 1** por misión completada |
| Exp | opcional; si rates ya son altas, quizás **no** |

Sin Mission Points. La plata **es** el token.

## Gacha (sink de plata)

### Modelo

- Costo: **1 plata = 1 tirada** (simple; subir a 2–3 si se infla).
- Tabla ponderada; pesos **inversos** al costo en points del shop viejo (más caro = más raro).
- Caps: soft pity opcional más adelante; v1 sin garantía.

### Tiers (desde shop original ≈ points)

| Tier | Points viejos | Peso relativo (borrador) | Items base |
| --- | --- | --- | --- |
| C | ≤70 | alto | Observer, Ayothaya King's Hat, Classic Hat |
| B | 71–150 | medio | Grand Peco, Snake Head, Frog Hat, Engineer Cap, Lunatic Hat |
| A | 151–220 | bajo | General Helm, Hunting Cap, Cat Ear Beret, Fancy Phantom, Judge Hat, Mercury Riser, Garuda, Gryphon |
| S | ≥260 | muy bajo | Evil Marching Hat, Dragon Arhat Mask |

Todos son headgear con **0 drops naturales** en la API del server → vanity / “pro light”. Ideal para gacha.

### Candidatos extra (API, **pendiente de tu OK**)

Misma idea (poco/no drop, headgear): p. ej. Apple of Archer (5265), Deviruchi Hat (5038), Alice Doll (5137), Magician Knit Hat, Puppy Hat, Party Hat, Captain's Hat, Beanie, Straw Hat, Parcel Hat, Fancy variants…  
**No se agregan sin tu aprobación.** Lista corta a curar en una pasada.

Excluir: Majestic Goat / Bone Helm “reales” de dungeon si tienen drop natural relevante; endgame serio; items sin sprite en el cliente.

## Técnico (rAthena, rewrite)

- Scripts nuevos en `npc/custom/ozro/` (Latin-1, tuteo).
- `OnNPCKillEvent` o `setquest`/`hunt` nativo si conviene.
- Pool de mobs: `setarray` o archivo generado; no depender de SQL mob_db en runtime si se puede evitar.
- Shop points → gacha `rand` ponderado; no `callshop` de Mission Points.
- Moneda: `35003` Ozro_Silver_Coin.

## Decisiones abiertas

1. ¿Ciudades OK (Izlude vs Comodo/Yuno)?
2. ¿Gacha viaja con el tablero (A) o fijo (B)?
3. ¿1 plata por tirada?
4. ¿Exp en la recompensa además de zeny?
5. ¿Cuáles candidatos extra entran al gacha?
6. ¿Gate solo en Prontera o el primer habla con Liora en cualquier ciudad?

## Fuera

Cutins, port del script Hercules/Euphy, Mission Points, top hunters SQL (puede volver después).
