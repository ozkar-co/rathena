# Ítems raros: entrada / salida (tasador + ecosistema)

**Estado:** `repensar`  
**Relacionado:** [15-vendedor-viajero.md](./15-vendedor-viajero.md), monedas en [refinado-y-monedas-ozro.md](./refinado-y-monedas-ozro.md)

> **Garrett** ya cubre chatarra / mesa diaria de compra. Esto **no** es Garrett.  
> El diseño viejo de “custodia asíncrona + SQL + tasación externa” **no se implementa tal cual**: hay que rediseñarlo.

## Problema

Con pocos jugadores no hay mercado P2P real para:

- ítems **raros / caros** que deberían venderse bien,
- ítems **difíciles de conseguir** que hacen de cuello de botella (keys de invocación, mats de alto valor, etc.).

Hace falta un par de **puntos de entrada y salida** controlados por NPCs, sin bots.

## Piezas del ecosistema (borrador)

| Pieza | Rol | Notas |
|-------|-----|--------|
| **Garrett** | Salida de basura / mid común | Ya en juego; no tocar en este doc |
| **Vendedor viajero** | **Entrada** (venta al jugador) de rarezas/keys con stock limitado | Ver [15](./15-vendedor-viajero.md) |
| **Tasador / casa de empeño** (a rediseñar) | **Salida** (compra al jugador) de rarezas que no deben ir a chatarra | Precio alto, lento o restringido |

Viajero y tasador son complementarios: uno mete rarezas al mundo con freno de stock; el otro saca rarezas del inventario con freno de precio/espera.

## Qué hay que repensar del tasador

El doc histórico proponía: entregar 1 ítem → custodia → proceso externo tasa → volver a aceptar/rechazar → zeny o devolución por mail.

Preguntas abiertas para el rediseño:

1. ¿Sigue haciendo falta la espera larga, o basta precio duro + stock de compra diario?
2. ¿Qué catálogo acepta? (refinados, cardeados, keys, mats de invocación — **no** overlap con Garrett)
3. ¿Precio anclado a `ozro-data` / simulador web, o tabla manual?
4. ¿Zeny puro, monedas OzRo, o mix?
5. ¿Cómo evita abuse con alts / flip viajero→tasador?

Hasta no cerrar eso, **no hay implementación**.

## Fuera de alcance

- Vending entre jugadores (aparte)
- Regenerar el mercado v2 / `data/market` / bots

## Comentarios

<!-- Decisiones del rediseño tasador ↔ viajero -->
