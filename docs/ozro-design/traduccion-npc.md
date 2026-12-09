# Traducción / voz de NPCs OzRo (nota de proyecto)

Estado: **en curso** — reglas para escribir o revisar diálogos custom. No es inventario de lo hecho.

## Voz

- Español **neutro latinoamericano**.
- **Tuteo** (`tú` / `tu` / `te`): nunca voseo (`vos`, `tenés`, `querés`, `andá`).
- Trato cercano de aventura, no corporativo ni excesivamente arcaico salvo que el personaje lo pida.
- Evitar anglicismos innecesarios cuando exista equivalente claro (`refinar`, `forja`, `moneda`, no “cash” / “safe refine” en boca del NPC).

## Codificación y cliente

- Archivos `npc/**/*.txt` custom: **ISO-8859-1 (Latin-1)**, no UTF-8.
- Acentos y signos (`áéíóúñ¿¡ü`) en Latin-1; no usar comillas tipográficas ni emojis.
- Nombres visibles de NPC / labels: caben en el límite del cliente (`NAME_LENGTH`, ~23); acortar con gusto, no con códigos feos.
- Cutins: ver [20-npc-cutins.md](./20-npc-cutins.md); siempre limpiar `cutin "",255` al cerrar.

## Forma del diálogo

- Bloques cortos: una idea por `mes`; `next` entre beats.
- Cabecera estable: `mes "[Nombre]";`.
- Menús con `select` / `prompt` en español claro; opción de salir visible.
- Lore sí; wall of text no.

## Estilo de escritura (reglas para el autor)

Estas reglas orientan cómo redactar. **No son texto para el NPC.** No cites esta sección en el diálogo. No uses el contenido de estas reglas como tema, objeto o chiste del personaje.

1. **Instrucciones ≠ diálogo.** Notas de diseño, briefs y comentarios de review son para el autor. Nunca las pegues ni las parafrasees al jugador.
2. **No expliques el sistema.** El NPC no describe puertas, requisitos, tasas, cooldowns ni mecánicas en jerga de diseño.
3. **Implica; no tutorialices.** Una pista en personaje basta.
4. **El jugador entiende por contexto.** No digas que es inteligente, voluntario o “ya sabe”; actúa como si lo fuera.
5. **Asume buena fe.** Invitación o agradecimiento; no contrato ítem-por-misión declarado.
6. **Lore antes que instrucción.** Motivo y carácter primero.
7. **No filtres otras quests.** Cada NPC solo habla de su mundo.
8. **No copies plantillas de contenido** entre NPCs no relacionados.
9. **Una idea por beat.**
10. **Ítem requerido:** se pide o agradece en personaje; no se anuncia como condición de sistema.
11. **Nombres y epítetos:** solo los aprobados. No inventar apodos decorativos.
12. **Marca de servidor / meta de diseño:** nunca en boca del NPC ni en anuncios.

## Por qué se filtra el brief (causa, no “prompt mágico”)

Los modelos **demuestran que entendieron** verbalizando la restricción. Si el brief dice un límite de diseño, la tendencia es **convertir ese límite en frase del personaje**. Por eso pasa con agentes y modelos distintos: no es un bug de un prompt; es el mismo incentivo (mostrar comprensión + completar el pedido) chocando con “no digas esto en voz alta”.

Las guías con ejemplos empeoran el filtrado de *contenido*. Las guías solo-reglas ayudan poco si el **brief sigue entrando entero** al mismo paso que escribe `mes`.

## Flujo obligatorio al escribir NPCs

Separar tres artefactos. No mezclarlos en el mismo borrador.

| Artefacto | Quién lo lee | Qué contiene |
| --- | --- | --- |
| **Brief** | solo autor / agente | restricciones, “no hagas X”, tono deseado, alcance de mapas |
| **Ficha diegética** | quien escribe diálogo | solo hechos del mundo: quién es, qué quiere, qué puede decir, ítems/lugares permitidos |
| **Diálogo** | jugador | únicamente voz en personaje |

Pasos:

1. Del brief, **extraer** una ficha diegética. Tirar al brief las frases de restricción; no las copies a la ficha.
2. Escribir diálogo **solo** desde la ficha (sin el brief abierto en el mismo paso).
3. **Revisión anti-fuga:** si una línea podría haberse escrito para demostrarle algo al diseñador, bórrala y reescribe el beat. No “suavices” la fuga: elimínala.
4. **Nombres:** si no están en la ficha aprobada, no salen.
5. Comentarios de review = brief. Mismo tratamiento: entender → ficha → diálogo nuevo, no pegar el comentario.

## Items y sistemas

- Al nombrar items custom, preferir el `Name` del `item_db` en español si existe.
- Monedas (autor: economía OzRo): Platino / Oro / Plata / Bronce (`35001`–`35004`). En diálogo: **monedas** / bronce / plata / oro — sin marca de servidor.
- No inventar mecánicas en el texto que el script no cumpla.

## Qué no hacer

- No mezclar EN/ES en el mismo NPC salvo nombres propios del juego (mapas, jobs oficiales, etc.).
- No documentar aquí “ya traducido / falta X”: esta nota solo fija el **cómo**.
- No copiar voseo de otras fuentes regionales.
- No añadir ejemplos narrativos a esta guía: las reglas bastan.

## Relacionado

- Diseño refine + monedas: [refinado-y-monedas-ozro.md](./refinado-y-monedas-ozro.md)
- Cutins: [20-npc-cutins.md](./20-npc-cutins.md)
