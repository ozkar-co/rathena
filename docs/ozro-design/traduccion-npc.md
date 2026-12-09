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
2. **No expliques el sistema.** El NPC no describe puertas, requisitos, tasas, cooldowns ni “si haces X desbloqueas Y” en jerga de diseño.
3. **Implica; no tutorialices.** Una pista en personaje basta. No listes pasos de UI ni mecánicas repetidas en varias líneas.
4. **El jugador entiende por contexto.** No digas que es inteligente, voluntario o “ya sabe”; actúa como si lo fuera.
5. **Asume buena fe.** Tono de invitación o agradecimiento, no de contrato ni de trueque declarado ítem-por-misión.
6. **Lore antes que instrucción.** Motivo, lugar y carácter primero; el objeto o la acción se cuela en la voz del NPC, no como regla dicha en voz alta.
7. **No filtres otras quests.** No arrastres objetos, ganchos o frases de un diseño a otro no relacionado.
8. **No copies plantillas de contenido.** Cada NPC tiene su propio mundo; no reutilices ganchos ajenos solo porque aparecieron en una guía.
9. **Una idea por beat.** Evita empujar mecánica + lore + menú en el mismo `mes`.
10. **Si el script exige un ítem, el diálogo pide o agradece en personaje** — no anuncia la condición de sistema.

## Items y sistemas

- Al nombrar items custom, preferir el `Name` del `item_db` en español si existe.
- Monedas OzRo: Platino / Oro / Plata / Bronce (`35001`–`35004`).
- No inventar mecánicas en el texto que el script no cumpla.

## Qué no hacer

- No mezclar EN/ES en el mismo NPC salvo nombres propios del juego (mapas, jobs oficiales, etc.).
- No documentar aquí “ya traducido / falta X”: esta nota solo fija el **cómo**.
- No copiar voseo de otras fuentes regionales.
- No añadir ejemplos narrativos a esta guía: las reglas bastan.

## Relacionado

- Diseño refine + monedas: [refinado-y-monedas-ozro.md](./refinado-y-monedas-ozro.md)
- Cutins: [20-npc-cutins.md](./20-npc-cutins.md)
