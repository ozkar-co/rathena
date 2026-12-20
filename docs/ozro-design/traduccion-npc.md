# Traducción / voz de NPCs OzRo (nota de proyecto)

Estado: **en curso** — reglas + residuales. La oleada por paquete de ciudad, jobs, quests e instancias **ya está en juego**.  
**No** es inventario de lo hecho: no listar ciudades/archivos “ya / falta”. Quedan líneas sueltas en inglés o mal partidas; se corrigen en el archivo, no aquí.

## Estrategia

### Unidad de trabajo: paquete de ciudad

Un PR = **una ciudad** (o un hub chico tipo Prontera+Izlude si conviene).  
El paquete es lo que el jugador lee **estando en esa ciudad**:

| Pieza | Path típico |
|-------|-------------|
| NPCs de pueblo | `npc/cities/<ciudad>.txt` |
| Overrides RE | `npc/re/cities/<ciudad>.txt` (si existe) |
| Guías | `npc/re/guides/guides_<ciudad>.txt` |
| Quests ancladas | `npc/quests/quests_<ciudad>.txt` y/o `npc/re/quests/quests_<ciudad>.txt` |
| Aeropuerto local | `npc/airports/<ciudad>.txt` / `npc/re/airports/…` si aplica |

**Fuera del paquete:** `warps/`, `mobs/`, `mapflag/`, `trash_bin/` (sin diálogo jugable o fuera de alcance).

Cómo saber si falta algo **sin checklist:** abrís el paquete; si el diálogo ya está en español, no se toca. La verdad es el archivo + el juego.

### Orden de oleadas (exposición, no backlog)

No tachar ciudades aquí. El orden es por **dónde pasa el jugador primero**:

1. **Hubs de arranque** — Prontera, Izlude, Payon, Geffen, Morocc, Alberta  
2. **Mid clásico** — Aldebaran, Juno, Comodo, Lutie, Umbala, Niflheim, …  
3. **Quest-heavy** — Lighthalzen, Einbroch/Einbech, Rachel, Veins, Hugel, Moscovia, …  
4. **RE late** — Malaya, Mora, Dewata, Dicastes, Eclage, Malangdo, Rockridge, …

Si un paquete se dispara (p. ej. Lighthalzen / Eclage / Moscovia: miles de `mes` en quests), **partir el PR**:

1. ambiente: `cities` + `guides` (+ airport)  
2. `quests_*` de esa ciudad

### Después: sueltos

Cuando los hubs y el mid estén cubiertos (o en PRs aparte si urge), revisar lo que **no** cuelga de un `quests_<ciudad>`:

| Cubo | Ejemplos |
|------|----------|
| Servicios globales | `kafras/`, airports multi-ciudad, inns/refine en `merchants/` |
| Other | `npc/other/`, `npc/re/other/` (carteles/Eden ya van por su propio PR cuando toque) |
| Jobs | `npc/jobs/`, `npc/re/jobs/` (+ residuales y balance en [17](./17-quests-de-job.md)). El 1-1 renewal se queda en un paso |
| Quests episódicas | seals, Sign, Kiel, `quests_13_*`, arcos sin ciudad dueña |
| Instances | `npc/instances/`, `npc/re/instances/` |
| Custom OzRo | `npc/custom/ozro/` — casi todo ya ES; solo nuevos |

### Volumen (orden de magnitud)

Para dimensionar PRs, no para llevar cuenta:

- Paquetes de ciudad (cities + guides + quests ancladas): del orden de **~10⁵** líneas `mes` en total.  
- Hubs chicos (Izlude / Payon / Geffen): cientos–~1k `mes`. Prontera ~3k.  
- Monstruos (LHZ, Eclage, Moscovia, Hugel, Ein*): varios miles a ~10k `mes` → partir.  
- Sueltos gordos: jobs ~25k, episódicas ~30k, other ~10k, instances ~10k, merchants ~8k.

## Voz

- Español **neutro latinoamericano**.
- **Tuteo** (`tú` / `tu` / `te`): nunca voseo (`vos`, `tenés`, `querés`, `andá`).
- El trato (cercano, frío, hostil, ceremonial) lo fija la **ficha del personaje**, no esta guía.
- Evitar anglicismos innecesarios cuando exista equivalente claro.

## Codificación y cliente

- Archivos `npc/**/*.txt` custom: **ISO-8859-1 (Latin-1)**, no UTF-8.
- Acentos y signos (`áéíóúñ¿¡ü`) en Latin-1; no usar comillas tipográficas ni emojis.
- Nombres visibles de NPC / labels: caben en el límite del cliente (`NAME_LENGTH`, ~23); acortar con gusto, no con códigos feos.
- Cutins: ver [20-npc-cutins.md](./20-npc-cutins.md); siempre limpiar `cutin "",255` al cerrar.

## Forma del diálogo

- Bloques cortos: una idea por `mes`; `next` entre beats.
- Cabecera estable: `mes "[Nombre]";`.
- Menús con `select` / `prompt` en español claro; opción de salir visible.
- Las opciones de `select` son **acciones que toma el jugador** o **cosas que el jugador dice**.
- Lore sí; wall of text no.

## Estilo de escritura (invariantes)

Estas líneas son para quien escribe. **No son diálogo.** No las cites ni las dramatices en el NPC.

1. **Brief ≠ diálogo.** Notas de diseño y comentarios de review no se pegan ni se parafrasean al jugador.
2. **No verbalizar el sistema.** El NPC no explica puertas, requisitos, tasas, cooldowns ni desbloqueos en jerga de diseño.
3. **No verbalizar el brief.** Si una frase solo existe para demostrar que el autor entendió una restricción, no pertenece al diálogo.
4. **La personalidad manda.** Tono, cortesía, hostilidad o gratitud salen de la ficha del NPC; esta guía no impone un registro afectivo global.
5. **Correcciones locales.** Un comentario de review aplica a ese beat/NPC salvo que el diseño diga que es regla global.
6. **Sin filtrar otras quests.** No arrastrar objetos, ganchos ni frases de un diseño a otro no relacionado.
7. **Sin plantillas de contenido entre NPCs** no relacionados.
8. **Nombres y epítetos solo aprobados.**
9. **Sin marca de servidor** en boca del NPC ni en anuncios.
10. **El texto debe cumplir lo que el script hace**; no inventar mecánicas en el diálogo.
11. **Estado o deseo ≠ contraprestación.** La necesidad del NPC se expresa como estado o deseo en personaje, no como trueque declarado de sistema.
12. **Sutileza sobre justificación.** Una sugerencia en el mundo basta; no explicar por qué el jugador debería actuar.
13. **Dato de autor no se recita.** Descripciones de ítem, docs y notas sirven para decidir qué omitir; no para citarlas en el diálogo.
14. **Lore multi-beat cuando el diseño lo pide.** Recortar mecánica no autoriza vaciar el contexto del mundo.

## Flujo al escribir

Tres artefactos separados:

| Artefacto | Contenido |
| --- | --- |
| **Brief** | restricciones, tono deseado, alcance; solo autor |
| **Ficha** | hechos del mundo: quién, quiere qué, qué puede decir, ítems/lugares/nombres permitidos |
| **Diálogo** | solo desde la ficha |

1. Brief → ficha (las restricciones no pasan a la ficha como frases).
2. Diálogo solo desde la ficha.
3. Si una línea habla al diseñador, borrarla y reescribir el beat.
4. Review = brief: actualizar ficha, luego diálogo nuevo.

## Script

- `callsub` **no hereda** las variables `.@` del llamador. Dentro del sub, `.@` empieza vacío (0 / `""`).
- Si el sub necesita un valor, releerlo ahí o pasarlo como argumento y leerlo con `getarg`.
- No calcular un contador, fecha o flag en el cuerpo del NPC y usarlo después dentro de un `callsub`.
- `.@` asignadas **dentro** del mismo sub sí valen para ese sub.

## Items y sistemas

- Preferir el `Name` del `item_db` en español si existe.
- Monedas en diálogo: bronce / plata / oro / platino (o “monedas”); sin marca de servidor. IDs: `35001`–`35004`.

## Qué no hacer

- No mezclar EN/ES en el mismo NPC salvo nombres propios del juego.
- No documentar aquí “ya traducido / falta X”.
- No añadir ejemplos narrativos a esta guía.

## Relacionado

- Cutins: [20-npc-cutins.md](./20-npc-cutins.md)
