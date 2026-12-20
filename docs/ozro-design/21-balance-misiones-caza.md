# Balance EXP de misiones de caza

**Estado:** estabilización suave aplicada el 2026-12-20 (huecos y picos). La alineación global a la curva **no** se aplicó: el cambio habría sido demasiado grande. **Rastreadores** siguen en tier premium (2026-12-11).
**Fecha del análisis:** 2026-12-10 (curva); Rastreadores actualizados 2026-12-11.  
**Referencia visual:** canvas `hunt-missions-balance` (sesión de diseño)

Sistemas con EXP de caza: **Bounty boards**, **repetibles OzRo**, **Sociedad de Monstruos (Juno)**, **Eden Group**, **Rastreadores** (Liora).

---

## Objetivo de diseño

- Que levelear con misiones sea **menos aburrido**.
- A **mayor nivel**, más difícil subir (misma misión larga aporta menos % de un nivel).
- Comportamiento **similar entre sistemas**: a más tiempo (más kills) → más recompensa total; **%/kill comparable**, con variación para que no se sientan clones.
- Apoyarse en **datos** (bounty como referencia de “misión larga”); las anclas personales son guía, no dogma.

### Anclas adoptadas (misión larga = 150 kills)

| Nivel | % de un nivel (misión 150 kills) | Lectura |
|------:|----------------------------------:|---------|
| ~25 | **150%** | Early generoso (banda 20–30) |
| ~90 | **55%** | Mid-alto; ancla del “medio nivel” |
| ~150 | **5%** | Late casi irrelevante como farm de nivel |

**Nota L80–100:** si se quiere ~5% en 150, no se puede sostener 50–60% hasta el 100 con una curva suave. Con interpolación log-lineal, **L100 ≈ 33%**. Usar **55% cerca de L90**, no como piso hasta L100.

---

## Método del snapshot

- **% de nivel** = Base EXP de la misión / EXP-to-next del nivel de referencia.
- Nivel **medio** = `(min+max)/2` del bracket; **tope** = max (o min+30 si el bracket es abierto).
- Tablas: `base_99` (1ª/2ª) si medio ≤99; `base_175` si ≥100 (mismo criterio que Enciclopedia / `playerExpTables`).
- **%/kill** = (% medio) / kills → proxy de eficiencia vs tiempo.
- Kills: bounty **150** (`quest_db` import); repetibles **50**/tramo; Juno **80**; Eden variable (suma multi-target).
- Los % son relativos a **EXP escrita en scripts/datos**, no a kills de mob ni a party. Al implementar, contrastar con `quest_exp` del servidor (`300` = 3× en `conf/import`) para no duplicar o infra-compensar rates.

### Kills por sistema

| Sistema | Kills típicos |
|---------|---------------|
| Bounty | 150 (todas las activas del import) |
| Repetibles OzRo | 50 por tramo (cadenas 50/100/150, misma EXP por tramo) |
| Sociedad Juno | 80 por examinador (diario) |
| Eden caza | Variable; moda 30; rango observado 10–90 |
| Rastreadores | 60 / 80 / 100 según banda (molestia / seria / desafío) |

---

## Rastreadores (implementado — tier premium)

Script: `npc/custom/ozro/hunting_rastreadores.txt`. Espíritu Euphy (misión dura, paga gorda, cooldown), sin portar el script viejo.

| Pieza | Valor |
|-------|--------|
| Pool | ~75 mobs RE (fields/dungeons, spawn ≥5), filtrados en runtime a ~BL−10…BL+15 |
| Kills | 60 / 80 / 100 |
| Zeny | ~700k–1.2M (centro ~0.75M / 1.0M / 1.15M × ruido 80–120%) |
| Plata (35003) | 0–2 según banda (fácil a menudo 0; desafío hasta 2). Diálogo **no** enumera: solo *«algo extra por tus molestias»* si >0 |
| EXP | **2×** la curva unificada: `pct = 2 × (pct_curva(L_mob)/150) × kills × mult(±25%)` vía `getexp` (aplica `quest_exp` 3×) |
| Job EXP | ~75% del Base |
| CD cuenta | **8h** al completar y al abandonar (`#ozro_hunt_cd`). Diálogo vago: *«Aún no tengo misiones nuevas…»* — sin horas |
| Gacha Othman | Sin cambios (sigue gastando plata) |

---

## Curva objetivo

Interpolación **log-lineal** entre anclas 25 → 150%, 90 → 55%, 150 → 5%.  
Misión larga de referencia = 150 kills.  
`%/kill centro = pct_ancla / 150`.  
`misiones largas por nivel ≈ 100 / pct`.

| L | % misión 150k | %/kill centro | Misiones 150k / nivel |
|--:|-------------:|-------------:|----------------------:|
| 20 | 178.6 | 1.191 | 0.56 |
| 25 | 150.0 | 1.000 | 0.67 |
| 30 | 130.0 | 0.867 | 0.77 |
| 40 | 103.8 | 0.692 | 0.96 |
| 50 | 87.2 | 0.581 | 1.15 |
| 60 | 75.6 | 0.504 | 1.32 |
| 70 | 67.0 | 0.446 | 1.49 |
| 80 | 60.3 | 0.402 | 1.66 |
| 90 | 55.0 | 0.367 | 1.82 |
| 100 | 33.5 | 0.224 | 2.98 |
| 110 | 21.4 | 0.143 | 4.66 |
| 120 | 14.3 | 0.095 | 7.02 |
| 130 | 9.8 | 0.065 | 10.22 |
| 140 | 6.9 | 0.046 | 14.47 |
| 150 | 5.0 | 0.033 | 20.0 |
| 160 | 3.7 | 0.025 | 27.08 |

### Política unificada (cuando se alinee)

```
EXP ≈ (%/kill_centro) × kills × EXP_to_next(nivel_ref)
```

- Variación **±25%** en el %/kill para ruido entre misiones del mismo bracket.
- Misma banda de eficiencia; distinto kill-count → distinta % total (corta vs larga).
- Roles típicos: Eden corta (~10–30), repetible (~50), Juno (~80), bounty (~150).

Ejemplos en el centro (sin ruido ±25%):

| Nivel | %/kill | 30k | 50k | 80k | 150k |
|------:|-------:|----:|----:|----:|-----:|
| ~25 | 1.000 | 30% | 50% | 80% | 150% |
| ~90 | 0.367 | 11% | 18% | 29% | 55% |
| ~150 | 0.033 | 1.0% | 1.7% | 2.7% | 5.0% |

---

## Estado actual — resumen global

| Sistema | n | Mediana % nivel | p25–p75 | min–max | Kills (med) | Mediana %/kill |
|---------|--:|----------------:|---------|---------|------------:|---------------:|
| Bounty (por misión) | 279 | 26.8 | 7.1–103.1 | 0.4–727.5 | 150 | **0.179** |
| Repetibles OzRo | 18 | 56.8 | 30.6–121.8 | 6.6–336.3 | 50 | **1.136** |
| Sociedad Juno | 22 | 50.0 | 40.3–73.1 | 22.8–117.0 | 80 | **0.624** |
| Eden caza | 142 | 15.9 | 9.5–20.4 | 5.0–72.0 | 30 | **0.607** |

Lectura: repetibles están ~**3×** más eficientes por kill que la política ~L50 (centro ~0.58). Eden/Juno ~0.60%/kill se parecen entre sí pero **no siguen la curva por nivel**. Bounty es la referencia de forma (cae con el nivel) pero con valle en 91–120 y outliers extremos.

### Alberta Wormtail (1–20, bounty)

Referencia early “hot”: 150 kills, Base 17550 → **~329%** @10 / **~192%** @20 (1ª/2ª). Encaja con early generoso; no hace falta buff temprano de bounty.

---

## Bounty actual vs curva objetivo

Mediana de % de nivel por banda agregada (misión completa, 150 kills). Objetivo = valor de la curva en el medio de la banda.

| Banda | Medio L | Actual (med) | Objetivo | Ratio act/obj | Lectura |
|-------|--------:|-------------:|---------:|--------------:|---------|
| 1–30 early | 15.5 | 189.7% | ~200% | 0.95 | Casi on-target |
| 31–60 mid-low | 45.5 | 109.2% | ~94% | 1.16 | Un poco alto |
| 61–90 mid | 75.5 | 47.6% | ~63% | 0.75 | Bajo vs ancla 55–60% |
| **91–120 high** | 105.5 | **13.9%** | **~26%** | **0.53** | **Zona aburrida** |
| 121–150 late | 135.5 | 4.6% | ~8% | 0.57 | Dirección OK, flojo |

### Medianas por bracket de bounty (detalle)

| Bracket | n | Med % mid | Med % top | Med %/kill | Med Base EXP |
|---------|--:|----------:|----------:|-----------:|-------------:|
| 1–20 | 26 | 189.7 | 110.8 | 1.265 | 10125 |
| 20–40 | 11 | 201.3 | 125.1 | 1.342 | 34950 |
| 21–50 | 23 | 93.7 | 48.0 | 0.625 | 20250 |
| 40–60 | 18 | 161.2 | 118.0 | 1.074 | 67950 |
| 40–100 | 4 | 84.4 | 6.5 | 0.563 | 87525 |
| 41–75 | 10 | 80.8 | 30.7 | 0.538 | 44100 |
| 41–70 | 4 | 100.1 | 48.2 | 0.667 | 50062 |
| 60–105 | 3 | 47.6 | 6.2 | 0.317 | 113850 |
| 60–80 | 6 | 102.7 | 54.8 | 0.684 | 106500 |
| 61–100 | 11 | 34.9 | 5.0 | 0.233 | 67950 |
| 70–+ | 6 | 99.7 | 7.7 | 0.664 | 103425 |
| 70–110 | 4 | 21.5 | 4.7 | 0.143 | 118068 |
| 75–95 | 2 | 71.4 | 25.4 | 0.476 | 233100 |
| 80–100 | 12 | 46.6 | 18.9 | 0.311 | 255300 |
| 81–120 | 9 | 11.1 | 3.2 | 0.074 | 150525 |
| 81–100 | 7 | 24.0 | 9.7 | 0.160 | 131625 |
| 100–150 | 6 | 3.9 | 0.6 | 0.026 | 271012 |
| 100–120 | 17 | 17.4 | 9.2 | 0.116 | 438000 |
| 101–140 | 4 | 8.2 | 1.8 | 0.055 | 391668 |
| 101–150 | 25 | 3.9 | 0.6 | 0.026 | 275400 |
| 120–+ | 4 | 14.3 | 1.4 | 0.096 | 681187 |
| 120–140 | 18 | 7.0 | 3.2 | 0.047 | 719400 |
| 121–160 | 6 | 2.2 | 0.5 | 0.015 | 495000 |
| 121–+ | 7 | 10.7 | 1.1 | 0.071 | 550575 |
| 140–+ | 5 | 5.9 | 0.6 | 0.039 | 1321650 |
| 140–160 | 7 | 1.6 | 0.7 | 0.011 | 783000 |
| 141–+ | 24 | 6.8 | 0.6 | 0.045 | 1626525 |

### Outliers bounty (muestra)

**Más % mid / eficiencia:** Lutie Marin 20–40 (~728%, 4.85%/kill); Comodo Grove 40–60 (~389%); early Wormtail/Mandragora/Scorpion ~250–330%.

**Menos % mid:** Lasagna 140–160 Jungle Madragora / Combat Basilisk (~0.4%, 0.003%/kill); Manuk Scaraba / Mora Petal ~1.6–2%.

Boards enteros más “gordos” (suma de misiones del board, no una sola): Lutie 20–40, Prontera 1–20, Comodo 40–60, etc. — útiles si se rebalancea por ciudad.

---

## Eden — brackets y extremos

| Bracket | n | Med % mid | Med % top | Med kills | Rango kills | Med %/kill |
|---------|--:|----------:|----------:|----------:|-------------|-----------:|
| 11–25 | 10 | 36.6 | 23.5 | 20 | 10–30 | 1.710 |
| **26–40** | 5 | **5.0** | 3.6 | 10 | 10–10 | 0.500 |
| 41–55 | 16 | 28.7 | 22.1 | 17.5 | 15–30 | 1.578 |
| 56–70 | 8 | 25.1 | 15.4 | 30 | 30–30 | 0.837 |
| 71–85 | 19 | 15.8 | 7.7 | 15 | 10–20 | 1.053 |
| 86–90 | 14 | 17.3 | 14.1 | 30 | 30–30 | 0.577 |
| 91–99 | 16 | 11.4 | — | 30 | 30–30 | 0.382 |
| **100–110** | 15 | **5.7** | 4.2 | 30 | 20–30 | 0.203 |
| 111–120 | 14 | 20.4 | 14.7 | 30 | 20–90 | 0.680 |
| 121–130 | 12 | 12.9 | 8.7 | 30 | 30–60 | 0.430 |
| 131–140 | 13 | 7.2 | 4.9 | 30 | 30–30 | 0.240 |

Distribución de kills Eden: 10×14, 15×16, 20×16, 22×1, **30×90**, 40×2, 60×2, 90×1.

**Altos:** 11–25 Poison Spores / plumas (~65–72%); 41–55 Zenorc/Shellfish (~50–58%).  
**Bajos:** 26–40 (todas ~5%, 10 kills, 1000 Base); bloque 100–110 Medusa/Anubis/Deleter/etc. (~5.7%, 30 kills).

---

## Repetibles OzRo (50 kills)

| NPC / mob | Bracket | % mid | %/kill | Base EXP |
|-----------|---------|------:|-------:|---------:|
| Demon Pungus | 60–74 | 336.3 | 6.73 | 250266 |
| Dryad | 60–85 | 210.2 | 4.20 | 262485 |
| Goat | 70–84 | 167.1 | 3.34 | 258489 |
| Zhu Po Long | 50–90 | 145.9 | 2.92 | 151300 |
| Alligator | 45–80 | 113.8 | 2.28 | 68950 |
| Dokebi | 35–70 | 92.6 | 1.85 | 42000 |
| Frilldora | 30–65 | 82.3 | 1.65 | 30000 |
| Disguise | 60–98 | 80.1 | 1.60 | 140600 |
| Leaf Cat | 36–65 | 61.0 | 1.22 | 25740 |
| Hode | 25–60 | 52.6 | 1.05 | 15775 |
| Golem | 25–60 | 46.7 | 0.93 | 14000 |
| Peco Peco | 10–30 | 43.8 | 0.88 | 4000 |
| Mantis | 35–70 | 41.5 | 0.83 | 18818 |
| Caramel | 24–60 | 34.8 | 0.70 | 10425 |
| Creamy | 15–44 | 17.9 | 0.36 | 2950 |
| Coco | 18–59 | 13.9 | 0.28 | 3600 |
| Pupa | 2–20 | 6.6 | 0.13 | 385 |
| Fabre | 2–20 | 6.6 | 0.13 | 385 |

Hotspots claros mid: **Demon Pungus / Dryad / Goat** (y Zhu Po Long).

---

## Sociedad Juno (80 kills)

| Examinador | Bracket | % mid | %/kill | Base EXP |
|------------|---------|------:|-------:|---------:|
| Bast | 70+ | 117.0 | 1.46 | 121320 |
| Tailing | 76+ | 97.9 | 1.22 | 146520 |
| Modaka | 77+ | 96.0 | 1.20 | 148560 |
| Chakari | 80+ | 79.7 | 1.00 | 155040 |
| Huf | 75+ | 77.1 | 0.96 | 110760 |
| Lipiri | 71+ | 71.7 | 0.90 | 81120 |
| Mother One | 75+ | 63.2 | 0.79 | 90880 |
| Tural | 75+ | 60.5 | 0.76 | 86920 |
| Gefil | 71+ | 56.7 | 0.71 | 64133 |
| Tsensor | 80+ | 52.6 | 0.66 | 102260 |
| Lucia | 85+ | 51.0 | 0.64 | 166440 |
| Tidun | 80+ | 48.9 | 0.61 | 95240 |
| Sukumari | 86+ | 47.4 | 0.59 | 171420 |
| Valenzela | 87+ | 46.7 | 0.58 | 187410 |
| Lauren | 86+ | 45.7 | 0.57 | 165480 |
| Dove | 85+ | 43.0 | 0.54 | 140296 |
| Shevko | 86+ | 41.0 | 0.51 | 148560 |
| Yirun Seo | 90+ | 38.3 | 0.48 | 209440 |
| Ciara | 88+ | 37.5 | 0.47 | 166760 |
| Rana | 90+ | 34.4 | 0.43 | 188600 |
| Kantu | 93+ | 26.1 | 0.33 | 194712 |
| Dew | 95+ | 22.8 | 0.28 | 209440 |

Juno mid (~70–80+) está alto vs curva si se toma el mínimo del bracket como “nivel de uso”; al subir de nivel el % cae. Al alinear, fijar nivel de referencia explícito (p.ej. min+10 o media de uso real).

---

## Prioridad sugerida (cuando se haga la alineación)

1. **Bounty 91–120** (ratio ~0.53): subir EXP o bajar kills — mayor impacto en “aburrido”.
2. **Repetibles mid** (Demon Pungus / Dryad / Goat / Zhu Po Long): bajar eficiencia hacia la banda ±25% del centro.
3. **Eden 26–40 y 100–110**: subir al centro de su banda (hoy ~5%).
4. Early bounty: **no buff**; como mucho recortar outliers (Marin, Grove) si molestan en juego.
5. Late 150+: ya cerca del ~5%; ajustes finos, no rediseño.

Contrato de diseño a adoptar: anclas 25/90/150 → derivar %/kill → escalar por kills con ±25%.

---

## Fuentes de datos en repo

| Qué | Dónde |
|-----|--------|
| Bounty boards | `npc/custom/ozro/bounty/` + `quest_db` import |
| Repetibles | scripts OzRo de hunters locales (Enciclopedia) |
| Juno | scripts Sociedad de Monstruos |
| Eden | `npc/re/quests/eden/` → extract `ozro-site/tools/extract_eden_group.py` → `edenGroup.ts` |
| Tablas EXP web | `ozro-site` `playerExpTables` / Enciclopedia |
| Rates quest | `conf/import/battle_conf.txt` → `quest_exp: 300` |

---

## Comentarios

- Snapshot 2026-12-10; regenerar números si cambian rewards o tablas EXP antes de tocar scripts.
- Rastreadores (2026-12-11): tier premium 2× curva + ~1M zeny + CD 8h; validar en juego con 5× base / 3× quest.
- Alineación global bounty/Eden/repetibles a la curva sigue pendiente. El 2026-12-20 solo se corrigió lo roto: Eden 26–40 (todo el tablón pagaba ~1.000), Pupa/Fabre, Demon Pungus, Marin, Grove y Lasagna 140–160. El resto se dejó como estaba para poder comparar.
- El mismo día, los rangos Eden que pagaban plano se separaron por dificultad (HP, DEF y cantidad de kills), dejando el centro de cada rango cerca del pago anterior. 11–25 y 41–55 ya variaban y no se tocaron. En 71–85 la variación queda dentro de la banda que ya tenía cada zona, para no recentrar el rango entero.
- Desde 2026-12-20 cada bounty cobrada da además **1–10 cash points** según BaseLevel (1 al nv. 1, 10 desde nv. 175). Eso no cambia la curva de EXP; regenerar el snapshot si se tocan BaseExp de bounty.
