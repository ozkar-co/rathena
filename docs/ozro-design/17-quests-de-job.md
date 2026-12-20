# Quests de cambio de job

**Última revisión:** 2026-12-20
**Estado:** `pendiente` (traducción de jobs hecha; residuales EN; balance y prueba SE/SR in-game)

Objetivo: que el cambio de job sea parte de la progresión, con las quests oficiales en español y dificultad ajustada a un servidor de 3 jugadores sin mercado.

El 1-1 renewal **se queda en un paso**. Las pruebas de primer job de pre-renewal **quedan descartadas** (los archivos viven en `trash_bin/` y no se reactivan).

---

## Estado técnico (2026-12-20)

### Primer job (1-1)

| Versión | Archivos | Comportamiento | Estado |
|---------|----------|----------------|--------|
| Renewal | `npc/re/jobs/1-1/*.txt` (6) | Hablar con el NPC y cambio inmediato | **Activos** y en español |
| Pre-renewal | `trash_bin/npc/pre-re/jobs/1-1/*.txt` | Quest con pruebas | **Descartado** — no se porta a renewal |

Tutoriales `npc/quests/first_class/*.txt` y `npc/re/quests/first_class/tu_archer.txt` siguen **activos** y traducidos.

### Resto de jobs

| Grupo | Archivos | Estado |
|-------|----------|--------|
| 1-1 expandido | `npc/jobs/1-1e/{gunslinger,ninja,taekwon}.txt`, `npc/re/jobs/1-1e/taekwon.txt` | **Activos**, ES |
| 2-1 / 2-2 | 13 archivos en `npc/jobs/2-1/` y `npc/jobs/2-2/` | **Activos**, ES |
| Transcendidos 2-1a / 2-2a | 13 archivos | **Activos**, ES |
| 2-1e / 2-2e | `StarGladiator.txt`, `SoulLinker.txt` | **Activos**, ES |
| 2e | `npc/re/jobs/2e/{kagerou_oboro,rebellion}.txt` | **Activos**, ES |
| 3-1 / 3-2 | 13 archivos en `npc/re/jobs/3-1/` y `npc/re/jobs/3-2/` | **Activos**, ES |
| Doram | `npc/re/jobs/doram/spirit_handler.txt` | **Archivado** (mapas RSW>2.1; cliente 2019-06-05) |
| Star Emperor / Soul Reaper | `npc/re/jobs/2e/star_emperor.txt`, `soul_reaper.txt` | **Activos** (pack comunidad, ES Latin-1) |
| Novice / Super Novice | `npc/jobs/novice/supernovice.txt`, `npc/re/jobs/novice/supernovice_ex.txt` | **Activos**, ES |
| Valkyrie (rebirth) | `npc/jobs/valkyrie.txt` | **Activo**, ES |
| Novice Academy | `npc/re/jobs/novice/academy.txt` | **Desactivado** |
| Quest de Novice | `npc/re/jobs/novice/novice.txt` | **Desactivado** |
| Jobmaster | `npc/custom/jobmaster.txt` | **Desactivado** |

Consecuencias:

- El Jobmaster está apagado: el cambio de job depende de las quests.
- El 1-1 renewal es de un solo paso, a propósito.
- La traducción se hizo **in-place** (opción A). Hay que aceptar divergencia con upstream.

---

## Lo que sigue pendiente

### Residuales de traducción

La oleada del 17 dic cubrió jobs, tutoriales `first_class` y skills. Quedan líneas sueltas en inglés o mal partidas, entre ellas:

- `npc/jobs/2-2/monk.txt` (variantes de la prueba de ítems)
- `npc/jobs/2-1e/StarGladiator.txt` (frases rotas / calcos)
- `npc/re/jobs/2e/kagerou_oboro.txt`, `npc/re/jobs/3-1/guillotine_cross.txt`, `npc/re/jobs/3-2/minstrel.txt`, `npc/re/jobs/novice/supernovice_ex.txt`

Reglas de voz: [traduccion-npc.md](./traduccion-npc.md).

### Balance ("más fáciles")

No hay pasada de balance documentada después de la traducción. Revisar por archivo cuando se retome:

- [ ] **Items requeridos:** obtenibles sin mercado
- [ ] **Cantidades:** bajar grind largo
- [ ] **RNG:** eliminar tiradas que puedan fallar o garantizar el resultado
- [ ] **Viajes:** acortar o dar pistas
- [ ] **Recompensas:** coherentes con el esfuerzo
- [ ] **Requisitos de nivel/skill:** alineados con rates 5x
- [ ] **Prueba en producción** al terminar cada quest

SE/SR ya bajó cacerías a solitario (ver abajo). El resto de jobs no.

### Decisiones abiertas

- Si los tutoriales `first_class` se mantienen junto al 1-1 de un paso.
- Si las skill quests entran en una pasada de residuales / balance.

---

## Star Emperor y Soul Reaper `activo` (comunidad, ES)

Upstream no trae el cambio. Adoptamos el pack de comunidad (Envoy, guía iRO + vídeo). Los scripts viven en `npc/re/jobs/2e/`, diálogo en español (tuteo, Latin-1) según [traduccion-npc.md](./traduccion-npc.md).

### Archivos

| Qué | Dónde |
|-----|--------|
| Star Emperor | `npc/re/jobs/2e/star_emperor.txt` (quests `11573`–`11585`, var `seq`) |
| Soul Reaper | `npc/re/jobs/2e/soul_reaper.txt` (quests `12442`–`12451`) |
| Cacerías | Mineral ×10 (`11579`); Nine Tail ×**15** (`11581`); SR pide `Fox_Tail` ×**15** (iRO era 50 / 44; bajado a solitario) |
| Instancia | Id **10002**, Name `Soul Reaper job change`, `1@soul`, modo **`IM_CHAR`** (sin party). Oleadas ~6/6/5/4 |
| Includes | `npc/re/scripts_jobs.conf` |

Requisitos: Base 99, Job 50, puntos en 0. Solo **Star Gladiator normal** (`Class == 4047`) y **Soul Linker normal**. Baby y `Star_Gladiator2` quedan fuera a propósito (ver abajo). Jobchange numérico `4239` / `4240`.

### Qué hizo mal el intento custom OzRo (lecciones de lore)

El custom anterior (borrado) acertó geografía y mecánicas reducidas, pero el **lore se inventó en el vacío**. La versión de comunidad (aunque cruda y con typos) sigue el hilo oficial:

| Tema | Custom OzRo (descartado) | Comunidad / iRO-like |
|------|--------------------------|----------------------|
| SE, tono | Ceremonia corta: cielo, peso, zorros que miden | Escena teatral: Nalson vanidoso, Butler Chung, bosque de meteorito, maestros del sol/luna/estrella |
| SR, tono | Banyak debe un ritual a un muerto; Nina completa; colas = permiso kitsune | Banyak debe dinero de taberna; bolsa robada; Soha hermana atrapada en el camino espiritual; 44 colas de materia prima |
| Nine Tail | Guardianes kitsune + arroz en la cueva | Material de uniforme / ofrenda de cacería; poco folklore |
| Longitud | ~500 líneas/script, un hilo oral | ~1100–1450 líneas: hide/show, cutins, `navigateto`, instancia con diálogo Banyak↔Soha |

**Aprendizajes para futuros lore custom:**

1. **Primero el guion oficial (o de comunidad fiel), después la ficha OzRo.** Si hay guía iRO + vídeo + script de comunidad, eso es la ficha de hechos. Inventar “kitsune / deuda del muerto” sin ese ancla aleja el beat del juego que el jugador espera.
2. **El tono oficial ya trae personajes.** Nalson es un fanfarrón; Banyak es un moroso nervioso con hermana en el más allá. No hace falta un maestro solemne genérico.
3. **Brief ≠ reescritura.** Se puede acortar cacerías (3 jugadores / 5x) **sin** reescribir el motivo: “44 colas” puede bajar a 15, pero el saco, la taberna y Soha se quedan.
4. **Una escena, un hilo** sigue valiendo al traducir: no meter poesía nueva; traducir el beat que ya existe.
5. **Folklore propio solo cuando no haya fuente.** Los kitsune pueden vivir en otra quest de Payon; aquí el pack ya define para qué sirven las colas.
6. **Traducir es el trabajo OzRo** en este caso: tuteo, Latin-1, nombres visibles ~23, cutins solo si el BMP existe ([20-npc-cutins.md](./20-npc-cutins.md)).

### Baby classes y `Star_Gladiator2` (qué hay que decidir)

No es lore: es **quién puede empezar** y **en qué job queda** al terminar.

| Clase actual | ID | ¿Entra hoy? | Si lo habilitamos, al cambiar debería quedar |
|--------------|-----|-------------|-----------------------------------------------|
| Star Gladiator | 4047 | Sí | Star Emperor `4239` |
| Star Gladiator2 (mismo job, look/montura alterna) | 4048 | **No** — el script exige `Class == 4047` | Star Emperor2 `4243` (o 4239 + look; hay que probar) |
| Baby Star Gladiator / 2 | 4226 / 4238 | **No** | Baby Star Emperor `4241` / `4244` |
| Soul Linker | 4049 | Sí | Soul Reaper `4240` |
| Baby Soul Linker | 4227 | **No** | Baby Soul Reaper `4242` |

El pack hace `jobchange 4239` / `4240` a pelo. Eso **no** usa `Job_Change` (que mira `Upper` baby). Si un baby entrara sin arreglar el cambio, podría salir como Emperador/Segador **normal** y romper la rama baby.

**Decisión OzRo (2026-12-11):** por ahora **solo jobs normales**. No se habilitan baby ni `Star_Gladiator2`. Si más adelante hay babies Taekwon (o alguien queda trabado en look 2), se reabre: ampliar el `if` de entrada y el `jobchange` al ID correcto.

### Verificación cliente/servidor (2026-12-10, máquina local)

Cruce con `ozro-cli` GRFs (`patch/ozro_cutins.grf`, `patch/ozro.grf`, `tmp/data.grf`) y reports de `ozro-data`.

| Pieza | Resultado |
|-------|-----------|
| Scripts enabled | `npc/re/scripts_jobs.conf` → `2e/star_emperor.txt`, `soul_reaper.txt` |
| Quests `11573`–`11585`, `12442`–`12451` | En `db/import/quest_db.yml`; sin colisión con `db/re` |
| Instancia Id 10002 `Soul Reaper job change` | En `db/import/instance_db.yml` (79 = Deep Forest, OK) |
| Mapas `star_frst`, `star_in`, `1@soul` (+ Payon/Mjolnir/Einbech) | Completos en cliente (`client_maps`) y en `maps_athena.conf` / mapflags |
| Sprites NPC `10295`–`10298`, `10043`, `10428`, clásicos | `has_spr`+`has_act` en `client_npc_sprites.jsonl` |
| Cutins `se_*` / `soul_van*` | Todos en `data.grf` `…/illust/<stem>.bmp` (casing unificado a minúsculas en script) |
| Mobs instancia / cacería + `Fox_Tail` 1022 | Presentes en `mob_db` / `item_db` |

### Pendiente OzRo

- [x] Traducir ambos `.txt` a ES (Latin-1).
- [x] Balance solitario: Nine Tail ×15, Fox_Tail ×15, oleadas bajas, instancia `IM_CHAR`.
- [x] Alcance de clases: solo jobs normales (baby / SG2 aplazado).
- [x] Verificar cutins / sprites / quests / mapas en máquina local.
- [ ] Prueba in-game del flujo completo + instancia.

### Prueba manual

1. Star Gladiator 99/50 en Payon 171,171 (uniforme / Nalson) → Guardián `mjolnir_03` → `star_frst` / `star_in`.
2. Mineral ×10, Nine Tail ×15, elegir maestro; `jobchange` a Star Emperor.
3. Soul Linker 99/50: Banyak en `pay_fild08`, taberna/Payon, Yaong, 15 `Fox_Tail`, instancia sin party (`IM_CHAR`).
4. Tras Soha, Banyak cierra el cambio a Soul Reaper. Oleadas cortas (~6/6/5/4).

## Comentarios

<!-- Borrador libre para notas de job quests; luego organizar arriba -->
