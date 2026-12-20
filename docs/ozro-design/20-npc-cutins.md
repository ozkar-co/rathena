# Cutins de diálogo NPC

**Estado:** `en progreso` — objetivo: **todos** los NPCs custom de `npc/custom/ozro/` con cutin.  
Hoy tienen cutin: Garrett, Liora/Othman, Kael, Logi, Sigrid, Maretta, Lorenz/Renato, Banquero. El resto de custom (Einar, Ludovico, Heraldo, cambistas, caja, etc.) todavía habla sin retrato.

Playbook: generar el BMP → meterlo en el cliente → cablear el NPC sin dejar el cutin pegado ni romper acentos.

Referencia viva: Garrett (`npc/custom/ozro/trasher.txt`) + BMP `ozro_garrett` en `ozro-cli/patch/ozro_cutins.grf`.

---

## 1. Generar (Genkit)

Herramienta externa en el repo `genkit/` (multi-juego). Para cutins RO usá el perfil **`ro-npc-cutin`**.

| Pieza | Valor |
|---|---|
| Perfil | `genkit/profiles/image/ro-npc-cutin.yaml` |
| Modelo / LoRA | `ozkar-co/rocutin-flux` (estilo; trigger `rocutin`) |
| Prompt | Solo el **personaje** (pelo, ropa, pose, expresión). El wrapper ya mete estilo + fondo magenta |
| Canvas | `aspect_ratio: custom`, **768×960** (sin `custom` el modelo ignora W×H y sale 1:1) |
| LoRA | `lora_scale: 0.9` (override permitido) |
| Seed | `--seed` para fijar un candidato |
| Post | `ro_cutin_bmp` → **320×480** BMP 24bpp, chroma `#FF00FF` |

No uses el perfil `rocutin-flux` para el asset final del cliente: ese es preview/PNG de estilo. El BMP de illust sale de `ro-npc-cutin`.

### Postproceso Flux (no pelearle al framing)

Defaults afinados (no “arreglar” cropeando laterales):

- `edge_mode: chroma` (implícito si el PNG es opaco)
- `fit: contain` (no `cover_height`: recorta a los costados)
- fondo: detecta hot-pink de Flux ≈ `(252,5,128)` además de `#FF00FF`
- `content_pad: 0`, `side_pad: 4`, `top_pad: 8`, alineado abajo
- `hard_outline: false` + `repaint_outline: true` (evita migas magenta / halo)
- fringe cleanup (`fringe_tolerance` / `fringe_green_max`)

### Comando típico

Desde `genkit/`:

```bash
./run.sh image --profile ro-npc-cutin \
  --prompt "middle-aged merchant, short brown hair, leather vest, sly smile, looking at viewer" \
  --seed 691379520 \
  --out /tmp/ozro_garrett.bmp
```

Varias semillas → elegir a ojo → un solo BMP final. Nombre del archivo = stem del cutin (`ozro_garrett.bmp` → `cutin "ozro_garrett",2`).

Barrido opcional en genkit: `scripts/cutin_framing_sweep.py` (siempre con `aspect_ratio: custom`). Catálogo de perfiles: `genkit/docs/usage.md`.

---

## 1b. Pregenerados (Gemini / PSD / JPEG) — path distinto

**No** pases estas imágenes por el path chroma de `ro-npc-cutin`. Ese path asume fondo hot-pink de Flux y hace paste con alpha suave tras Lanczos → halo magenta moteado, grises de estudio y blancos residuales.

| Entrada | Qué trae | `matte` |
|---|---|---|
| PNG con transparencia real | Alpha útil (aunque el RGB bajo el alpha sea gris) | `alpha` |
| JPEG / PNG opaco fondo plano | Blanco / negro / gris de estudio | `flat` (flood desde bordes) |
| PNG sheet lado a lado | Dos bustos en un canvas | `--split` en el script |

### Qué hace el path hard

Perfil: `genkit/profiles/post/ro-cutin-pregen.yaml` (`edge_mode: hard`).

1. Máscara **binaria** desde alpha: `a > 0` = FG (no subir el threshold: lo opaco se queda opaco).
2. `contain` a 320×480; RGB con Lanczos, **máscara con NEAREST** (sin feather).
3. Paste **opaco** sobre `#FF00FF` exacto (sin blend → sin sombra magenta).
4. `cover_outline`: reborde sólido `(45,28,22)` **montado sobre** el anillo exterior del personaje (tapa el AA/transición del PNG). No usar solo stroke hacia el magenta.
5. QA: cero fringe rosa; todo píxel que toca magenta es outline o key exacto.

### Comandos

```bash
cd /home/oz/Code/genkit

# Un retrato (alpha PNG o JPEG fondo plano)
./run.sh post --profile ro-cutin-pregen \
  --ref ~/Descargas/kael.jpeg \
  --out /tmp/ozro_kael.bmp

# Sheet de dos (corta a la mitad y empaqueta)
python3 scripts/pack_pregenerated_cutin.py \
  --in ~/Descargas/sigrid_sheet.png --split \
  --out /tmp/ozro_sigrid.bmp \
  --out-b /tmp/ozro_sigrid_item.bmp \
  --preview-dir /tmp/cutin_preview
```

Overrides útiles del script: `--matte alpha|flat`, `--key-tolerance N`, `--split-x COL`.

Después del BMP: mismo empaque GRF / cableado NPC que abajo (§2–§3).

---

## 2. Empaquetar (ozro-cli)

### Path en el GRF

```
data/texture/유저인터페이스/illust/<stem>.bmp
```

El cliente resuelve cutins bajo `illust/`. Paths coreanos van en **CP949** dentro del GRF; `ozro-cli/tools/grf_pack.py` normaliza componentes.

### Formato BMP (obligatorio)

El Ragexe 2019 **no** carga BMP con header V4/V5 (GIMP/Photoshop/Pillow reciente). Tiene que ser BMP clásico:

| Campo | Valor |
|---|---|
| DIB | **40** (`BITMAPINFOHEADER`) |
| bpp | 24 |
| compresión | `BI_RGB` (0) |
| offset píxeles | **54** |
| tamaño 320×480 | **460854** bytes |

Si el archivo pesa `460938` (u otro) con DIB 124/`BGRs`, el cliente tira `Resource File Loading fail` aunque el path en el GRF sea correcto. Tras retocar en un editor, **re-guardar vía** `genkit` (`ro_cutin_bmp` / `pack_pregenerated_cutin.py`) o convertir a BMP clásico antes de empaquetar.

`@reloadscript` solo recarga el NPC en el server: hay que **actualizar `ozro_cutins.grf` en el cliente** (y reiniciar el cliente si ya estaba abierto).

### Stack first-wins

`ozro-cli/patch/data.ini` (clave menor gana):

```ini
[Data]
1=ozro_cutins.grf
2=ozro.grf
3=data.grf
```

Los cutins van en **`ozro_cutins.grf`** (overlay chico). No hinchar `ozro.grf` ni revivir un `ozro_fix.grf` redundante.

### Empaque

```bash
mkdir -p /tmp/cutin_stage/data/texture/유저인터페이스/illust
cp /tmp/ozro_garrett.bmp \
  /tmp/cutin_stage/data/texture/유저인터페이스/illust/ozro_garrett.bmp

cd /home/oz/Code/ozro-cli
python3 tools/grf_pack.py --out patch/ozro_cutins.grf \
  --root data=/tmp/cutin_stage/data
```

Si el GRF ya tiene otros cutins, mergeá sobre un extracto previo o re-empaquetá el set completo. Repartí el GRF (o el `dist/patch.zip`) a los clientes.

Más contexto: `ozro-cli/docs/ragexe-internals.md`, `ozro-cli/README.md`.

---

## 3. Cablear el NPC

### Comando

```
cutin "<stem>",2;   // 2 = esquina inferior izquierda (diálogo típico)
```

Sin `.bmp`. El stem debe coincidir con el archivo en `illust/`.

### Cerrar el cutin (obligatorio)

El cliente **no** limpia el cutin solo porque se cerró el diálogo.

| Situación | Qué pasa | Qué hacer |
|---|---|---|
| `select(...)` + Cancel/ESC | El engine hace `END` **sin** `cutin "",255` | Usar **`prompt(...)`**; si retorna `255`, limpiar y `end` |
| `close3` sin `mes` activo | Warning + `END`; el flag `clear_cutin` no corre el path de cierre | No depender de `close3` como único exit |
| Salida normal con diálogo | Hay que limpiar al cerrar | Patrón Kafra: **`close2;` + `cutin "",255;` + `end;`** |

Patrón canónico OzRo:

```
	cutin "ozro_ejemplo",2;
	mes .npc_name$;
	mes "…";
	next;

	.@choice = prompt("Opción A:Opción B:Me voy.");
	if (.@choice == 255) {
		cutin "",255;
		end;
	}
	switch (.@choice) {
	// …
	}
	close2;
	cutin "",255;
	end;
```

Todo menú cancelable del mismo NPC: `prompt`, no `select`. Mismo check `== 255` en callsubs (un `end` ahí corta el script entero y libera el cutin).

Referencia del patrón: `npc/kafras/kafras.txt` (`close2` + `cutin "",255`).

### Encoding del `.txt`: Latin-1

Los scripts en `npc/custom/ozro/` van en **ISO-8859-1 (Latin-1)**, no UTF-8.

- Acentos (`é`, `¿`, `á`) en UTF-8 se ven mal en el cliente 2019.
- Tras editar en un editor UTF-8, reconvertir antes de commit/reload:

```bash
python3 - <<'PY'
from pathlib import Path
p = Path('npc/custom/ozro/trasher.txt')
text = p.read_text(encoding='utf-8')  # o latin-1 si ya lo era
p.write_bytes(text.encode('latin-1'))
PY
file -bi npc/custom/ozro/trasher.txt   # charset=iso-8859-1
```

`tools/npc_textwidth.py` también lee en latin-1.

**Ancho de diálogo (cliente 2019-06-05):** ~34 caracteres visibles por línea de `mes` (colores `^RRGGBB` no cuentan). Máximo **8 líneas** por página entre `next`/`close` o aparece scrollbar. Útil:

```bash
python3 tools/npc_textwidth.py npc/custom/ozro/trasher.txt
```

---

## 4. Checklist rápido

1. Origen: ¿Flux (`ro-npc-cutin`) o pregenerado (`ro-cutin-pregen` / `pack_pregenerated_cutin.py`)? No mezclar paths.
2. Revisar BMP 320×480: fondo **exacto** `#FF00FF`, reborde sólido, sin halo rosa ni restos de blanco/gris.
3. Meter en `illust/<stem>.bmp` → `ozro_cutins.grf` → clave 1 en `data.ini`.
4. NPC: `cutin "<stem>",2` al abrir.
5. Menús con `prompt` + cancel → `cutin "",255; end;`.
6. Salida: `close2; cutin "",255; end;` (no confiar solo en `close3` / `select`).
7. Guardar el script en **Latin-1**.
8. `@reloadscript`, probar: abrir, Cancel, “Me voy”, trato cancelado — el cutin debe desaparecer siempre.

---

## 5. Piezas relacionadas

| Dónde | Path |
|---|---|
| Perfil Genkit (Flux) | `genkit/profiles/image/ro-npc-cutin.yaml` |
| Perfil post (pregenerados) | `genkit/profiles/post/ro-cutin-pregen.yaml` |
| Script sheet/QA | `genkit/scripts/pack_pregenerated_cutin.py` |
| LoRA meta | `genkit/data/loras/rocutin-flux.yaml` |
| Post Genkit | `ro_cutin_bmp` (`edge_mode` chroma\|hard) |
| Catálogo perfiles | `genkit/docs/usage.md` |
| GRF / stack | `ozro-cli/patch/data.ini`, `ozro-cli/tools/grf_pack.py` |
| Ejemplo | `npc/custom/ozro/trasher.txt` |
