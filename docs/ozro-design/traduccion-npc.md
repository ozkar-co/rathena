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
- Lore sí; wall of text no. Si hay quest, decir **qué** y **dónde** sin spoilear de más.

## Items y sistemas

- Al nombrar items custom, preferir el `Name` del `item_db` en español si existe.
- Monedas OzRo: Platino / Oro / Plata / Bronce (`35001`–`35004`).
- No inventar mecánicas en el texto que el script no cumpla.

## Qué no hacer

- No mezclar EN/ES en el mismo NPC salvo nombres propios del juego (mapas, jobs oficiales, etc.).
- No documentar aquí “ya traducido / falta X”: esta nota solo fija el **cómo**.
- No copiar voseo de otras fuentes regionales.

## Relacionado

- Diseño refine + monedas: [refinado-y-monedas-ozro.md](./refinado-y-monedas-ozro.md)
- Cutins: [20-npc-cutins.md](./20-npc-cutins.md)
