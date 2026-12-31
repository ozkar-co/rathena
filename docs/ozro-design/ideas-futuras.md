# Ideas futuras (pequeñas / más adelante)

Parking único. Nada de esto es roadmap todavía.  
Si una idea crece, se mueve a su propio archivo y se borra de aquí.

---

## Entre sesiones / web

| Idea | Notas |
|------|--------|
| Fishing | Diseñar balance antes; no urgente |
| Minijuego diario web | Login + tarea corta → reward in-game; no solo un click; anti-alt |
| Revisar rankings web | Hoy pesan zeny/MVP/EXP (tiempo de farm). Opcional: bajarles prioridad frente a colección u otras metas. **No** confundir con el álbum de cartas in-game (ya hecho). |

---

## Progresión / combate (sin diseño largo aún)

| Idea | Notas |
|------|--------|
| Challenges por cuenta | Restricciones de build + hitos; reward cosmético/prestigio |
| Treasure Hunter semanal | Examen + llave + cofre en mapa random |
| NPC errante | “¿Dónde está esta semana?” |
| Club de la pelea (tu sombra) | Clone 1v1; detalle técnico ya discutido una vez — reabrir solo si prioriza |
| Piedra que bloquea EXP | Controlar nivel / farmers |
| Champion mobs → gemas | Encantamiento |
| Hungry / armas que evolucionan | Reformular si algún día interesa |
| Sombreros de clase third | Serie `5898`–`5907`, `18791`, `18793` (el 5902 sí; Cylinder Hairband 19125 no). Hoy no hay vía. El refine es fácil, así que obtenerlos tiene que costar. Catálogo en [23](./23-sombreros-clase-y-set-battle.md); pruebas y castigo en [24](./24-diseno-quests-pruebas.md). |
| Set Battle third | Armaduras `15075`–`15085`, Cape `20719`, botas `22020`–`22030`. Hoy no hay vía. Quest por piezas, más larga que el sombrero; el set completo no sale de un evento. Detalle en [23](./23-sombreros-clase-y-set-battle.md). |

---

## QoL / economía menor

| Idea | Notas |
|------|--------|
| Resurrect con costo de item | Caro, no prohibitivo |
| Blessed Ores / lore extra de minerals | Opcional; el eje vivo es Blessing por monedas + Enriched pendiente ([refinado](./refinado-y-monedas-ozro.md)) |
| Pergaminos de skill craftables | Reducir doble cuenta |
| Simplificar UI (quitar barter, etc.) | Evaluar sin tocar client si se puede |
| Wet Card Album en quest repetible | Ruleta de álbumes: 30% Old Card Album, 10% Mystical, 10% cada álbum de slot salvo arma, 0.01% Golden Seal. No va a la tienda de tickets; queda como faucet extra de álbumes. |
| Pergamino antimagia de Ludovico | 2–3 s de inmunidad a magia (`bonus_script` `bNoMagicDamage,100`). Objeto de timing contra Earthquake y otras magias. Quest propia, aparte de la bendición de Kaizel. |
| Cartas y álbumes sellados | Sealed Seal Card I/II/III, Sealed Boss Card Album, Sealed Wet Card, álbumes sellados de Dracula/Beelzebub. Dan cartas selladas, fuera del archivo. Reservados para quests custom. |
| Manuales fuera de la tienda de tickets | La tienda de Juno vende solo 30 min: novato +200% (7803, nv<=40), combate +25/+50/+100 (14532, 12208, 35007) y oficio +25/+50/+100 (14606, 14592, 35008). El porcentaje es el bonus del servidor (`SC_EXPBOOST` / `SC_JEXPBOOST` val1), no el “150%” o “3x” del cliente viejo. Para quests futuras, estas variantes ya existen y no se venden: 15 min +100% (100351) y +200% (12411); 60 min +50% (12312), +60% (12872), +100% (14533, 100352 con velocidad 10 min, 101474) y +200% (100081, 101475); 30 min +300% (14545); oficio +35% 60 min (14765). Copias del +50% 30 min: 12263, 12439, 12495. Cajas fuera de tienda: 13696 (10x 14533), 13758 (20x 14545). No hay oficio de 15 min, ni oficio +100% de 15/60 min, ni combate +200% de 30 min salvo el de novato, ni combate +150% de bonus (el +50% es el antiguo “150% EXP”). `Job_Manual25_24h` (22929) no tiene script. |

---

## Descartado (no reabrir)

| Idea | Motivo |
|------|--------|
| Gambler | Muerto; ver refine + monedas |
| Arcos de lore por NPCs / expandir Cronista | Kaz queda como está; lore de arcos → **web** |
| Portar NPCs Hercules | Solo inspiración vía `trash_bin/` |
| Stock Market NPC | Eliminado |
| Chef / cocina custom | Eliminado |
| Navi / RODEX “arreglar” | Ya quedó como se quería |
| Mercado bots / ragnabots | Deprecado |
| Hunting Missions (rescate trash_bin) | Reescrito in-game (Liora/Othman); no portar el script viejo |
| Pruebas de primer job pre-re | Descartado. El 1-1 renewal se queda en un paso; los archivos pre-re siguen en `trash_bin/` |
| Amuleto de recovery de Ludovico | Descartado. No se implementa. |

---

## Comentarios

<!-- Apuntar aquí; luego ordenar en las tablas -->
