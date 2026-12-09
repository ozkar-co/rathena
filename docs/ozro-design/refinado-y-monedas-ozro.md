# Refinado OzRo + monedas (WIP)

Estado: **WIP** — rama `feat/ozro-refine-monedas-da09`.

## Economía

| Pieza | Rol |
| --- | --- |
| **Blacksmith Blessing** (6635) | Sink: **2× Moneda de Bronce** (`35004`) vía barter de Sigrid (tras quest) |
| **Enriched** | Abrir farm/craft (slice posterior) |
| **HD** | Alternativa económica (soft fail −1); no junto con Blessing |
| **Einar** | Faucet diario de monedas en campos de **Rune-Midgard** |

Blessings oficiales por salto (arma típica): **1 → 2 → 4 → 7 → 11 → 16 → 22**.

## Lore (cerrado con matices)

- **No** “Cofradía de la Botella”. **No** “embotellar el anhelo”.
- Cast: **Sigrid** (forja, Geffen) + **Kael** (alquimista). Sin Nerí.
- Sigrid conoció a **Volundr** y aprendió sus técnicas; puede contar su historia si el jugador quiere oírla.
- Para fabricar bendiciones necesita una **ascua** (progreso espiritual / var de quest, no item de cliente por ahora) + poder usar el **taller / alambique** de un alquimista (Kael).

### Flujo de quest

1. **Sigrid** (Geffen) — ofrece historia de Volundr; pide la ascua para poder trabajar a su modo.
2. **Brasa** (imp, `thor_v01`) — quiz sobre Volundr. Acierto → concede la ascua. Fallo → **cooldown**.
3. **Kael** (`alb2trea`, isla de Alberta; barco desde Alberta) — investiga muestras; el jugador le ayuda → Kael debe un favor: **permiso de usar su taller**.
4. Vuelta a **Sigrid** → desbloquea **barter** Blessing ↔ 2 bronces.

### Einar el Carretero (Alberta)

Al llegar a Alberta ve la carreta rota. Cada día sigue una **ruta distinta** solo por campos de **Rune-Midgard** (sin Schwartzvald, Arunafeltz, islas ni zonas lejanas).

- Ventanas de “fin de ruta”: **15:00 y 19:00** (reloj del map-server; objetivo **America/Bogota**), **30 min** cada una.
- Ese día, un mapa fijo (seed por fecha). Hablar con Einar = saber **por dónde pasó hoy**.
- Durante la ventana, kills en ese mapa:
  - Bronce `35004` **5%**
  - Plata `35003` **1%**
  - Oro `35002` **0.1%**

Mapas elegidos vía API `ro.ozkr.net` (`category=Field`, `isAccessible`, filtros RM).

## Variables / scripts

| Var | Uso |
| --- | --- |
| `ozro_volund` | 0..5 progreso quest Sigrid |
| `ozro_brasa_cd` | `gettimetick(2)` hasta poder reintentar quiz |
| `$OzRo_CoinMap$` | mapa del día |
| `$OzRo_CoinUntil` | fin de la ventana activa |
| `$OzRo_CoinDay` | clave de fecha del mapa |

NPCs: `sigrid_yunque.txt`, `brasa_imp.txt`, `kael_alquimista.txt`, `einar_carretero.txt`.

## API

Base: `https://ro.ozkr.net/api/…` (maps, items, mobs). Si Cloudflare vuelve a bloquear el agente, hace falta proxy.

## Fuera / después

Enriched craft, HD shop, cutins, item físico “Ascua eterna” (sprite cliente), ajustar TZ si el map-server no está en Bogota.
