# Hunting Missions OzRo (WIP → en implementación)

Estado: **scripts en repo** — `npc/custom/ozro/hunting_rastreadores.txt` (rewrite; sin código Euphy/Hercules).

## Cerrado

| Tema | Decisión |
| --- | --- |
| Ciudades | Dom Prt, Lun Izlude, Mar Geffen, Mié Payon, Jue Morocc, Vie Alberta, Sáb Al De Baran |
| Rotación | `enablenpc` / `disablenpc` en `OnClock0001` |
| NPCs | **Liora** (misiones) + **Othman** (gacha) viajan juntos |
| Pago misión | Zeny (escala score×kills) + **1× Moneda de Plata** (`35003`) |
| Gacha | Elige tier; costo **1 / 2 / 3 / 5 / 8 / 10** platas |
| Hats | Shop viejo + candidatos API aprobados (ver tabla) |
| Gate | 10× Jellopy → `#ozro_hunt_ok` (cuenta) |
| Scope | 1 misión activa por cuenta; pool RM fields vía API+score |

## Lore

**Rastreadores de Midgard** — censo de monstruos para el reino. Liora asigna rutas; Othman reparte trofeos de campaña (vanity headgear).

## Gacha tiers

| Tier | Platas | Pool (IDs) |
| --- | --- | --- |
| 1 | 1 | 5315, 5312, 5815, 5076, 5062, 5023, 5060 |
| 2 | 2 | 5476, 5388, 5447, 5182, 5064, 2259, 2283 |
| 3 | 3 | 5679, 5527, 18555, 5265, 5038, 5137, 5359 |
| 4 | 5 | 5383, 18600, 18534, 18572, 19171, 5033 |
| 5 | 8 | 18597, 18508, 5660, 5138 |
| 6 | 10 | 18522, 5565 |

Tirada uniforme dentro del tier.

## Vars cuenta

| Var | Uso |
| --- | --- |
| `#ozro_hunt_ok` | Gate pasado |
| `#ozro_hunt_gate` | 0/1/2 progreso Jellopy |
| `#ozro_hunt_mob` / `_need` / `_have` / `_zeny` / `_map$` | Misión activa |

## Pendiente / ajustar en juego

- Números de zeny y kills tras playtest
- Ampliar pool band 0 / élite
- Pity o anuncio de rareza
- Cutins (aparte)
- Confirmar TZ del `OnClock0001` (medianoche del map-server)
