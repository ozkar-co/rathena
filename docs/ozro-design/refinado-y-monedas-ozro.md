# Refinado OzRo + monedas (WIP)

Estado: **WIP** — rama `feat/ozro-refine-monedas-da09`.

## Economía

| Pieza | Rol |
| --- | --- |
| **Blacksmith Blessing** (6635) | Sink: **2× Moneda de Bronce** (`35004`) vía barter de Sigrid (tras quest) |
| **Enriched** | Abrir farm/craft (slice posterior) |
| **HD** | Alternativa económica (soft fail −1); no junto con Blessing |
| **Einar** | Faucet diario de monedas en campos (pool acotado en script) |

Blessings oficiales por salto (arma típica): **1 → 2 → 4 → 7 → 11 → 16 → 22**.

## Lore (cerrado con matices)

- **No** “Cofradía de la Botella”. **No** “embotellar el anhelo”.
- Cast: **Sigrid** (forja, Geffen) + **Kael** (alquimista). Sin Nerí.
- Sigrid conoció a **Volundr** y aprendió sus técnicas; puede contar su historia si el jugador quiere oírla.
- Para fabricar bendiciones necesita una **ascua** (progreso espiritual / var de quest, no item de cliente por ahora) + poder usar el **taller / alambique** de un alquimista (Kael).

### Flujo de quest

1. **Sigrid** (Geffen) — historia de Volundr; necesita ascua + taller.
2. **Logi** (imp, `thor_v01`) — amigo de Volundr; quiz. Acierto → ascua. Fallo → cooldown (Sigrid avisa que se calme).
3. **Kael** (`alb2trea`) — investiga el naufragio; el jugador trae muestras → confianza / taller.
4. Vuelta a **Sigrid** → barter Blessing ↔ 2 bronces.

### Einar el Carretero (Alberta)

Visible solo en franjas alrededor de las ventanas. Rutas del día = pool de campos en el script (**autor:** no ampliar el pool sin decisión; no verbalizar esa regla en diálogo).

- **1 h antes** (14:00 / 18:00): llegó; revisa mercancía / carreta.
- **Evento** 15:00 y 19:00, **30 min**: monedas “regadas”; el jugador puede preguntar por dónde pasó.
- **1 h después**: lamenta que ya es tarde; monedas perdidas.
- **Resto del tiempo:** oculto.
- Anuncio global al abrir ventana: tono de chisme (sin marca de servidor).
- Drops en el mapa del día mientras dura la ventana:
  - Bronce `35004` **5%**
  - Plata `35003` **1%**
  - Oro `35002` **0.1%**

## Variables / scripts

| Var | Uso |
| --- | --- |
| `ozro_volund` | 0..5 progreso quest Sigrid |
| `ozro_brasa_cd` | `gettimetick(2)` hasta poder reintentar quiz |
| `$OzRo_CoinMap$` | mapa del día |
| `$OzRo_CoinUntil` | fin de la ventana activa |
| `$OzRo_CoinDay` | clave de fecha del mapa |

NPCs: `sigrid.txt`, `logi_imp.txt`, `kael_alquimista.txt`, `einar_carretero.txt`.

## API

Base: `https://ro.ozkr.net/api/…` (maps, items, mobs). Si Cloudflare vuelve a bloquear el agente, hace falta proxy.

## Fuera / después

Enriched craft, HD shop, cutins, item físico “Ascua eterna” (sprite cliente), ajustar TZ si el map-server no está en Bogota.
