# Sombreros de clase: fabricación y evolución

**Estado:** diseño en curso. No implementado.  
**Fecha:** 2027-01-01  
**Relacionado con:** [23-sombreros-clase-y-set-battle.md](./23-sombreros-clase-y-set-battle.md), [24-diseno-quests.md](./24-diseno-quests.md)

---

## 1. Propósito

Diseñar una vía de obtención para los sombreros de clase third que convierta su adquisición en un proceso de fabricación y mejora.

El sombrerero enseña al personaje a hacer un sombrero que resuene con su alma. El jugador no recibe el sombrero definitivo como premio de una quest, tienda, drop o gacha. Fabrica una pieza inicial, recorre dungeons para reunir reliquias y mejora el sombrero con materiales de costura.

La dificultad está en recorrer el contenido y reunir lo pedido. No hay prueba final independiente.

La quest es individual, por personaje.

## 2. Catálogo y alcance

Se aplica a los doce sombreros de clase third de [23](./23-sombreros-clase-y-set-battle.md).

Cada línea de job tiene su sombrero y sus efectos. La ruta es la misma para las doce clases. Lo que cambia de verdad entre personajes es el tipo de sombrero y los dungeons que le tocan en cada intento.

Acceso:

- Job third de la línea correspondiente.
- Nivel 100 desde el primer diálogo.
- El sombrerero no ofrece **háblame de tu arte** por debajo de nivel 100.
- El personaje que habla es el que fabrica.

No entra el set Battle ni otros headgear.

## 3. Tres etapas del objeto

1. **Inicial:** pieza fabricada. Da un efecto chico de la clase. No se refina y no tiene slot.
2. **Imperfecto:** primera mejora. Da casi todo el sombrero, más débil. Se refina. No tiene slot, para no arrastrar cartas.
3. **Definitivo:** el ítem original del catálogo, sin modificaciones. Trae refine, slot y efectos originales.

### Convención de nombres

- Las versiones inicial e intermedia se llaman `X imperfecto`, donde `X` es el nombre del sombrero.
- La definitiva se llama `X`, con el nombre del objeto original.
- El nombre no revela cuántas etapas existen ni cuáles faltan.
- No usar nombres como “I”, “II”, “despertado” o “resonante”.

La apariencia se mantiene entre etapas, si el cliente lo permite. Inicial e imperfecto usan IDs custom. El definitivo es el ID original.

| Etapa | Efectos | Refine | Slot |
|---|---|---|---|
| Inicial | Efecto chico de la clase | No | No |
| Imperfecto | Casi el completo, recortado | Sí | No |
| Definitivo | El ítem original | El del ítem original | El del ítem original |

Ejemplos de recorte del imperfecto, a definir sombrero por sombrero:

- Si el completo da un bono de 15%, el imperfecto da 10%.
- Si el completo es indestructible, el imperfecto no lo es.
- Si el completo da +5 de un stat, el imperfecto da +3.

Los números exactos de cada sombrero quedan pendientes. El inicial no debe ser inútil. El imperfecto tiene que servir mientras el jugador busca la versión definitiva.

Al pasar de imperfecto a definitivo hay que transferir el refine del imperfecto al original. No hay cartas que transferir: el imperfecto no tiene slot.

## 4. NPCs

### Sombrerero

Un solo NPC para todas las clases: el sombrerero que ya está en Alberta (`alberta 108,168`, `npc/custom/ozro/sombrerero.txt`), el de la quest de Liora y Othman.

Hoy ese NPC compra sombreros del gacha. La quest de clase se suma a ese diálogo, sin reemplazar la compra.

Ruta de lore: el sombrerero le enseña al personaje a hacer un sombrero que resuene con su alma. El sombrerero guía, pide las reliquias y hace la incrustación. El personaje reúne materiales y recorre los dungeons.

### Fabricante de materiales

Está en **Hugel**. Es un artesano / talabartero: prepara cuero y otros restos de monstruo para oficios. Trabaja pieles, plumas, escamas y lo mismo de ese tipo.

Fabrica los **Materiales de Costura**. El curtido forma parte de esa receta: el personaje lleva las materias primas y el NPC entrega el kit ya armado. No hay una cadena aparte de subrecetas.

El nombre, el sprite y la coordenada exacta en Hugel quedan por elegir. No se implementa todavía.

### NPCs de dungeon

Cada dungeon de la ruta tiene un NPC dentro, adecuado al lore. Puede ser humano o monstruo.

Puede haber dos, en sitios distintos del mismo dungeon. Eso no se anuncia: sirve para que sea más fácil encontrar a alguien y para dar más lore.

El NPC habla, hace un par de preguntas y comparte la reliquia, la bendición, el alma o lo que el lore de ese lugar pida. No entrega un objeto. El personaje recibe un diálogo y una actualización de la ventana de quests.

Basta con poder entrar al dungeon. La quest de acceso oficial, la llave o el permiso no son requisito de esta ruta, salvo que sin ellos el mapa no se pueda pisar.

## 5. Materiales de Costura

El kit ya no es una herramienta reusable. Se llama **Materiales de Costura**. Es un etc. Se gasta en cada intento: fabricar el inicial, incrustar la primera mejora e incrustar la definitiva.

Hay dos tipos:

| Tipo | Uso |
|---|---|
| Común | Sombrero inicial y paso a imperfecto |
| Avanzado | Paso a definitivo |

Se pueden fabricar varios. Se pueden comerciar.

El curtido lo hace el artesano de Hugel, dentro de la receta del kit. No es una cadena aparte de subrecetas.

No se usan accesorios temporales de drop para este sistema.

### Criterio de la receta

El personaje de nivel 100 que empieza esto todavía tiene poco equipo. En OzRo los drops comunes van a 5x y los monstruos tienen el doble de HP. Una receta de pieles de lobo o de Savage se llena casi sola: en este servidor esas pieles caen siempre. El muro tiene que estar en materiales que, con el 5x, sigan sin caer en cada kill, en mapas abiertos o dungeons que un 100 mal equipado pueda aguantar.

Objetivo de tiempo, a ojo, para ese personaje:

- Kit común: unas 2 horas la primera vez, contando viaje entre mapas.
- Kit avanzado: unas 3 horas. Duele si falla el paso a definitivo, y aun así se puede repetir en otra sesión.
- Un reintento no debería pedir otra tarde entera si ya conoce los mapas.

Las cantidades de abajo son **propuesta**. No están cerradas.

### Propuesta: Materiales de Costura comunes

| Material | Id | Cant. | De dónde sale | Drop OzRo | Kills aprox. |
|---|---|---|---|---|---|
| Antelope Skin | 7107 | 35 | Goat, campos de Juno | 62.5% | ~56 |
| Anolian Skin | 7003 | 25 | Alligator, `cmd_fild03` | 50% | ~50 |
| Snake Scale | 926 | 20 | Anacondaq, campos de Rachel | 37.5% | ~53 |

Tres mapas abiertos. Ninguno pide quest. El Anacondaq es el tramo más pesado para un 100 con poco equipo: nivel 100 y HP alto con el doble del servidor. Si ese tramo resulta demasiado, se baja a 15 escamas antes de tocar los otros dos.

Zeny del curtido: pendiente. Un costo chico, del orden de unos miles, alcanza para que no sea solo drop.

### Propuesta: Materiales de Costura avanzados

| Material | Id | Cant. | De dónde sale | Drop OzRo | Kills aprox. |
|---|---|---|---|---|---|
| Dragon Scale | 1036 | 15 | Novus, campos de Hugel y orilla del Abismo | 14.8% | ~101 |
| Soft Feather | 7063 | 12 | Owl Duke: Glast Heim (`gl_cas01`), Clock Tower con llave, Thanatos | 37.5% | ~32 |
| Soft Silk | 7166 | 12 | Evil Nymph, `gon_dun03` | 34.5% | ~35 |

La escama de dragón es el cuello de botella y queda al lado del artesano. El jugador puede farmear en Hugel sin otra quest. Owl Duke y Evil Nymph piden entrar a contenido más duro, sin pedir la reliquia de esos dungeons: son solo materia prima.

No usar Ferus ni Acidus del Abismo para el kit. Esos mapas piden la columna y un 100 mal equipado no los limpia bien.

Tampoco usar drops que en OzRo ya caen al 100% (Animal Skin de Wolf, Mane de Savage, Soft Feather de Cendrawasih). Subir la cantidad de esos solo alarga el clic.

### Lo que el kit no debe pedir

- Drops de MVP.
- Materiales de tienda como único muro.
- Cantidades de 80 o 100 de un drop que ya cae siempre.
- Mapas que un third 100 con equipo pobre no pueda recorrer, aunque sea lento.

## 6. Dungeons y reliquias

Las reliquias no son ítems. Son diálogo y quest log.

La ruta usa los dungeons con lore usable de la lista anterior y también dungeons que no piden quest de acceso, si son lejanos o retadores. Biolaboratorio de Lighthalzen sigue fuera: el lugar habla de experimentos, no de oficio de sombrero.

### Pools

Hay dos pools: **fáciles** y **difíciles**.

| Pool | Quién entra | Estado |
|---|---|---|
| Difícil | Lejanos o retadores: Ice Cave, Brasilis, Clock Tower en la parte que pide la llave, Glast Heim, Gonryou, Juperos, Lou Yang, y el mismo criterio para el resto | Parcial. Falta cerrar la lista |
| Difícil o fácil | Rachel, Kiel, Moscovia, Nameless, Amatsu, Lago del Abismo, Thanatos | Entran a la ruta. Falta asignar pool |
| Fácil | Dungeons más cercanos o menos duros, con lore de reliquia | Lista por armar |

Clock Tower, en esta ruta, es la zona que pide `Key of Clock Tower` / `Key of Underground` (`c_tower4` y `alde_dun04`), no el piso abierto de la torre.

La asignación fácil/difícil de cada dungeon queda pendiente. Un dungeon entra solo si su historia puede explicar la reliquia.

### Sorteo por intento

Cada vez que el personaje va a mejorar el sombrero, se sortean dungeons:

| Paso | Sorteo |
|---|---|
| Inicial → Imperfecto | 2 fáciles y 1 difícil, al azar |
| Imperfecto → Definitivo | 3 difíciles, al azar |

En el paso a definitivo hay que traer **al menos una** reliquia de esos tres. Bonus interno, no se dice: cuantas más reliquias lleve, mayor chance de éxito.

El mínimo de reliquias del primer paso no quedó dicho. Mientras no se decida otra cosa, se usa la misma regla: al menos una de las tres, y más reliquias suben la chance. Eso es lectura de diseño, no una frase del usuario.

Tras un fallo hay que conseguir reliquias nuevas. Las marcas de quest de ese intento se limpian.

El sorteo de dungeons es lo único que cambia entre intentos, además del sombrero de la clase.

### Lore de candidatos ya mirados

| Lugar | Acceso en OzRo | Por qué puede dar una reliquia |
|---|---|---|
| Santuario de Rachel | Quest del templo; llave pequeña y puerta del suelo santo | Tela, sello o resto de un recinto sagrado |
| Academia de Kiel | Quest de Kiel Hyre; fábrica | Oficio, mecanismos, un objeto hecho a mano |
| Moscovia | Quest de Moscovia; bosque y cueva | Piel, amuleto o resto de un rito del bosque |
| Isla Nameless | Quest de acceso a la isla y al monasterio | Tela o reliquia de un monasterio |
| Calabozo de Amatsu | Permiso del señor; puerta de Jyuro | Hilo, papel ritual o resto de las muñecas Miyabi |
| Lago del Abismo | Columna en Hugel | Escama, fragmento o algo que el lago guardó |
| Torre de Thanatos | Gatei, cuota y pisos altos | Piedra de encanto o resto de esa magia |
| Ice Cave | Entrada abierta, lejos | Hielo, silencio, un resto del frío |
| Brasilis | Viaje a Brasilis | Reliquia de la cascada o del interior |
| Clock Tower (llave) | Llave del piso alto o del sótano | Engranaje, tiempo, un resto del mecanismo |
| Glast Heim | Entrada abierta, contenido duro | Reliquia de la abadía o de los caballeros |
| Gonryou | Viaje | Reliquia del palacio o del sello |
| Juperos | Viaje, robots | Pieza o memoria de la máquina |
| Lou Yang | Viaje | Reliquia del interior o del sello |

El nombre concreto de cada reliquia, el NPC y sus preguntas quedan por escribir.

### Lo que oye el jugador

Prima el lore. El NPC habla del lugar y de lo que hay que ir a buscar. No explica chances, porcentajes, pools, el mínimo de reliquias ni el bonus secreto.

Puede advertir en el mundo: el hilo puede ceder, la reliquia a veces se resiste. El jugador tiene que entender el riesgo. No hace falta el número.

Tampoco se le dice que puede reintentar apenas junte otra vez los materiales. Simplemente puede.

## 7. Flujo

```text
Nivel 100 + job third
        |
        v
Hablar con el sombrerero ("háblame de tu arte")
        |
        v
Fabricar Materiales de Costura comunes
        |
        v
Fabricar sombrero inicial
        |
        v
Sorteo: 2 dungeons fáciles + 1 difícil
        |
        v
Entrar, hablar con el NPC del dungeon, anotar la reliquia
        |
        v
Incrustar con materiales comunes
        |
        +-- éxito --> Imperfecto
        +-- fallo normal --> se pierden reliquias y materiales; el inicial sigue
        +-- catastrófico --> se pierde el sombrero inicial
        |
        v
Sorteo: 3 dungeons difíciles
        |
        v
Traer al menos una reliquia (más reliquias, más chance; no se dice)
        |
        v
Incrustar con materiales avanzados
        |
        +-- éxito --> Definitivo (ítem original)
        +-- fallo --> reliquias nuevas; ver sección 8
```

Si el sombrero se pierde, se vende o se quiere otro, se habla otra vez con el sombrerero y se empieza el mismo flujo. No hay reentrega. Un personaje puede fabricar todos los que quiera. Los sombreros se pueden vender.

## 8. Fallos

Dos resultados:

- **Fallo normal:** el sombrero conserva su etapa. Se pierden la reliquia (las marcas de quest de ese intento) y los Materiales de Costura.
- **Fallo catastrófico:** muy poco frecuente.

| Operación | Fallo normal | Fallo catastrófico |
|---|---|---|
| Fabricar inicial | Pendiente si la primera fabricación puede fallar | No aplica como pérdida de sombrero previo |
| Inicial → Imperfecto | Conserva el inicial. Pierde reliquias y materiales | Se pierde el sombrero inicial |
| Imperfecto → Definitivo | Conserva el imperfecto. Pierde reliquias y materiales | El diseño anterior decía volver una etapa. Esta ronda no lo reconfirmó |

Siempre que se falla hay que conseguir una reliquia nueva.

No hay tope diario. Se reintenta cuando hay materiales otra vez. Eso no se anuncia.

El NPC advierte el riesgo con lenguaje de oficio, sin porcentajes.

El refine del imperfecto se pierde si un catastrófico destruye o baja esa pieza. No hay cartas en inicial ni en imperfecto.

## 9. Comercio, pérdida y varios sombreros

- Materiales de Costura: se fabrican varios y se comercian.
- Sombreros fabricados: se pueden vender. Un personaje puede tener o hacer más de uno.
- Perder el sombrero equivale a fabricar uno nuevo: hablar con el sombrerero y repetir el flujo.
- Completar la quest con un personaje no desbloquea el sombrero de otro.

Los doce originales (`5898`–`5907`, `18791`, `18793`) ya no tienen restricción de comercio en el `item_db`. El definitivo es ese ítem, y se puede vender. Inicial e imperfecto, cuando existan, también se podrán vender.

## 10. Alcance por personaje

- Cada personaje inicia y desarrolla su fabricación.
- Materiales, reliquias de quest log y etapa pertenecen a ese personaje.
- El sombrero y los dungeons sorteados pueden diferir entre personajes.
- No se comparte el progreso de fabricación en la cuenta.
- El acceso a un dungeon, si otro personaje de la cuenta ya lo abrió, no se exige de nuevo: basta poder entrar.

## 11. Reglas de diseño

1. La dificultad es recorrer dungeons y reunir materiales, no una rutina de kills.
2. Basta poder entrar al dungeon. La reliquia sale de hablar con un NPC de adentro.
3. La reliquia es diálogo y quest log, no un objeto.
4. Un solo sombrerero enseña a hacer un sombrero que resuene con el alma.
5. Materiales de Costura: etc., se gasta en cada intento, dos tipos.
6. Todos siguen la misma ruta. Varía el sombrero y el sorteo de dungeons.
7. No hay prueba final.
8. El fallo normal conserva la etapa y pierde reliquias y materiales.
9. El catastrófico del paso inicial destruye el sombrero inicial.
10. Inicial: sin refine y sin slot. Imperfecto: refine, sin slot. Definitivo: ítem original.
11. Perder el sombrero o querer otro es empezar de nuevo.
12. Se puede vender. Se pueden fabricar varios.
13. Nivel 100 desde el primer diálogo.
14. Un dungeon entra solo si su lore explica la reliquia.
15. Al jugador se le habla del mundo. Chances, pools y bonus secreto quedan fuera del diálogo.

## 12. Pendiente antes de implementar

### Recetas y NPCs

- Nombre, sprite y coordenada del artesano en Hugel.
- Cerrar o ajustar la receta propuesta de materiales comunes y avanzados.
- Zeny del curtido.
- Si la primera fabricación del sombrero puede fallar.
- Diálogo de “háblame de tu arte” y el resto de la guía del sombrerero.
- Diálogo del artesano.

### Dungeons

- Lista cerrada del pool fácil.
- Lista cerrada del pool difícil, más allá de los ejemplos dados.
- Pool de Rachel, Kiel, Moscovia, Nameless, Amatsu, Abismo y Thanatos.
- Nombre de cada reliquia, NPC (o pareja de NPCs) y las dos preguntas.
- Mínimo de reliquias en el paso a imperfecto, si no se usa la misma regla que el definitivo.
- Fórmula interna del bonus por reliquias extra.
- Probabilidades de fallo normal y catastrófico.

### Etapas e ítems

- Efectos exactos de inicial e imperfecto para los doce sombreros.
- IDs custom de inicial e imperfecto, comerciables.
- Fallo catastrófico del paso a definitivo.
- Transferencia de refine al crear el original.
- Inventario lleno, desconexión y pérdida o duplicado.

## 13. Resumen

La quest es una fabricación individual en tres etapas: **Inicial → Imperfecto → Definitivo.**

A nivel 100 el sombrerero de Alberta enseña a hacer un sombrero que resuene con el alma. El artesano de Hugel fabrica los Materiales de Costura. El personaje crea el sombrero inicial y recorre dungeons sorteados. Adentro habla con un NPC del lugar y anota la reliquia en el quest log. Luego incrusta.

La primera mejora sortea dos dungeons fáciles y uno difícil. El paso a definitivo sortea tres difíciles y pide al menos una reliquia. Más reliquias ayudan, y eso no se dice.

El inicial da un efecto chico, sin refine ni slot. El imperfecto da casi todo, se refina y no tiene slot. El definitivo es el ítem original.

Un fallo normal pierde reliquias y materiales. Un catastrófico al mejorar el inicial pierde el sombrero. Se puede reintentar al juntar materiales, fabricar varios y venderlos. Si se pierde el sombrero, se empieza de nuevo.
