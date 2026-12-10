# Traducción / voz de NPCs OzRo (nota de proyecto)

Estado: **en curso** — reglas para escribir o revisar diálogos custom. No es inventario de lo hecho.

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

## Items y sistemas

- Preferir el `Name` del `item_db` en español si existe.
- Monedas en diálogo: bronce / plata / oro / platino (o “monedas”); sin marca de servidor. IDs: `35001`–`35004`.

## Qué no hacer

- No mezclar EN/ES en el mismo NPC salvo nombres propios del juego.
- No documentar aquí “ya traducido / falta X”.
- No añadir ejemplos narrativos a esta guía.

## Relacionado

- Diseño refine + monedas: [refinado-y-monedas-ozro.md](./refinado-y-monedas-ozro.md)
- Cutins: [20-npc-cutins.md](./20-npc-cutins.md)
