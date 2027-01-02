# Sombreros de clase: fabricación y evolución

**Estado:** diseño en curso. No implementado.  
**Fecha:** 2027-01-02  
**Relacionado con:** [23-sombreros-clase-y-set-battle.md](./23-sombreros-clase-y-set-battle.md), [24-diseno-quests.md](./24-diseno-quests.md)

---

## 1. Propósito

Diseñar una vía de obtención para los sombreros de clase third que convierta su adquisición en un proceso de fabricación y mejora.

El sombrerero enseña al personaje a hacer un sombrero que resuene con su alma. El jugador no recibe el sombrero definitivo como premio de una quest, tienda, drop o gacha. Fabrica una pieza inicial, recorre dungeons para reunir reliquias y mejora el sombrero con materiales de costura.

La dificultad está en recorrer el contenido, reunir lo pedido y repetir bien el oficio. No hay prueba final independiente.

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

Ruta de lore: el sombrerero le enseña al personaje a hacer un sombrero que resuene con su alma. Cada fabricación o incrustación es un diálogo: él explica los pasos, el personaje los repite. El sombrerero guía, pide las reliquias y hace el trabajo. El personaje reúne materiales y recorre los dungeons.

### Fabricante de materiales

Está en **Hugel**. Es un artesano / talabartero: prepara cuero y otros restos de monstruo para oficios. Trabaja pieles, plumas, escamas y lo mismo de ese tipo.

Fabrica los **Materiales de Costura**. El curtido forma parte de esa receta: el personaje lleva las materias primas y el zeny, y el NPC entrega el kit ya armado.

El nombre, el sprite y la coordenada exacta en Hugel quedan por elegir. No se implementa todavía.

### NPCs de dungeon

Cada dungeon de la ruta tiene un NPC dentro, adecuado al lore. Puede ser humano o monstruo.

Puede haber dos, en sitios distintos del mismo dungeon. Eso no se anuncia: sirve para que sea más fácil encontrar a alguien y para dar más lore.

El NPC habla, hace **una** pregunta y comparte la reliquia. No entrega un objeto. El personaje recibe un diálogo y una actualización de la ventana de quests. En Thor se reutiliza a Logeson.

Basta con poder entrar al dungeon. Si el mapa está cerrado por quest, llave o permiso, hay que poder pisarlo. La quest de acceso no se pide como trámite extra de esta ruta.

## 5. Materiales de Costura

Es un etc. Se gasta en cada intento: fabricar el inicial, incrustar la primera mejora e incrustar la definitiva.

Hay dos tipos:

| Tipo | Uso | Zeny del artesano |
|---|---|---|
| Común | Sombrero inicial y paso a imperfecto | 100.000 |
| Avanzado | Paso a definitivo | 200.000 |

Se pueden fabricar varios. Se pueden comerciar.

El curtido lo hace el artesano de Hugel, dentro de la receta del kit.

No se usan accesorios temporales de drop para este sistema.

### Criterio de la receta

El personaje de nivel 100 que empieza esto todavía tiene poco equipo. En OzRo los drops comunes van a 5x y los monstruos tienen el doble de HP.

Animal Skin entra en cantidad alta a propósito: en este servidor cae siempre de Wolf, Roween y otros. Cien pieles son cien kills, un tramo molesto y simple. El resto de la receta pide materiales que, con el 5x, siguen sin caer en cada kill.

### Materiales de Costura comunes

| Material | Id | Cant. | De dónde sale |
|---|---|---|---|
| Animal Skin | 919 | 100 | Wolf, Roween y otros que sueltan piel |
| Antelope Skin | 7107 | 35 | Goat, campos de Juno |
| Anolian Skin | 7003 | 25 | Alligator, `cmd_fild03` |
| Snake Scale | 926 | 20 | Anacondaq, campos de Rachel |
| Zeny | — | 100.000 | Artesano de Hugel |

### Materiales de Costura avanzados

| Material | Id | Cant. | De dónde sale |
|---|---|---|---|
| Animal Skin | 919 | 100 | Wolf, Roween y otros que sueltan piel |
| Soft Silk | 7166 | 35 | Evil Nymph, `gon_dun03` |
| Soft Feather | 7063 | 25 | Owl Duke: Glast Heim, Clock Tower con llave, Thanatos |
| Dragon Scale | 1036 | 20 | Novus, campos de Hugel y orilla del Abismo |
| Zeny | — | 200.000 | Artesano de Hugel |

La seda va en 35 porque el drop es el más alto de los tres materiales duros. La escama de dragón va en 20 porque cae poco y el mapa está al lado del artesano.

No usar Ferus ni Acidus del Abismo para el kit.

## 6. Dungeons y reliquias

Las reliquias no son ítems. Son diálogo y quest log.

Un dungeon entra solo si su historia puede explicar lo que el NPC comparte. Biolaboratorio de Lighthalzen sigue fuera.

Los pools de abajo son propuesta. Fácil: un third 100 con poco equipo puede entrar y salir. Difícil: lejos, cerrado, o con monstruos que ya pegan de verdad.

Clock Tower se parte en dos: los pisos abiertos van a fácil; la zona de la llave va a difícil.

### Pool fácil

| Lugar | Mapas | Reliquia | NPC | Por qué encaja |
|---|---|---|---|---|
| Cueva de Payon | `pay_dun00`–`pay_dun04` | La memoria de un nombre olvidado | Un espíritu del osario | El sombrero tiene que recordar a quién pertenece. |
| Esfinge | `in_sphinx1`–`in_sphinx5` | Un secreto tallado en la roca | Un sacerdote o una esfinge menor | El oficio pide guardar lo que la piedra ya sabía. |
| Pirámide | `moc_pryd01`–`moc_pryd04` | Un trozo de un antiguo lino funerario | Un saqueador o un guardia de tumba | El lino cubría a alguien. El sombrero también cubre. |
| Byalan | `iz_dun00`–`iz_dun02` | Un extraño huevo de una criatura marina | Un buzo o una marina | El huevo guarda una vida que todavía no sale. |
| Mazmorra orca | `orcsdun01`–`orcsdun02` | El emblema que solo se da a los más bravos guerreros | Un orco viejo | Los orcos marcan al que resiste. El sombrero de clase también marca. |
| Torre de Geffen | `gef_dun00`–`gef_dun01` | Una reliquia muy antigua | Un aprendiz o un mago escondido | Geffen guarda magia vieja bajo la torre. |
| Torre del Reloj, pisos abiertos | `c_tower1`–`c_tower3`, `alde_dun01` | Un antiguo artefacto mecánico | Un aprendiz relojero | El sombrero tiene que latir con quien lo lleva. |
| Mina de Einbroch | `ein_dun01`–`ein_dun02` | Un extraño mineral brillante | Un minero o un Pitman | Einbroch entiende de oficio sucio. El mineral prueba que la pieza se trabajó. |
| Santuario de Ayothaya | `ayo_dun01`–`ayo_dun02` | Una flor que no se marchita | Un monje o un Leaf Cat | El santuario pide respeto. La flor no se rinde. |
| Foso de Mjolnir | `mjo_dun01`–`mjo_dun03` | Un extraño y fino polvo | Un minero perdido | Bajo la montaña queda lo que el pico no se llevó. |
| Barco hundido | `treasure01`–`treasure02` | Una extraña moneda oxidada | Un marinero o un pirata | Alberta vive del mar. La moneda todavía pesa. |
| Isla Tortuga | `tur_dun01`–`tur_dun02` | Una brillante escama del caparazón de una tortuga | Un ermitaño o un soldado | La isla crece despacio. La escama también. |

### Pool difícil

| Lugar | Mapas | Reliquia | NPC | Por qué encaja |
|---|---|---|---|---|
| Cueva de hielo | `ice_dun01`–`ice_dun03` | Un copo de nieve que no se derrite | Un Siroma o un explorador | El frío detiene el tiempo. |
| Cascada de Brasilis | `bra_dun01`–`bra_dun02` | Una botella con un agua extrañamente ligera | Un guía, un ermitaño o una Iara | Brasilis esconde el interior detrás del agua. |
| Torre del Reloj, zona de llave | `c_tower4`, `alde_dun04` | Una extraña cajita mecánica que hace tic-tac | El portero de adentro o un administrador | Hace falta la llave para pisar el mapa. |
| Glast Heim | `glast_01`, `gl_cas01`, `gl_knt01` | Artilugios antiguos de una ciudad olvidada | Un caballero o un criado | Glast Heim es una ciudad que no terminó de morir. |
| Santuario de Gonryun | `gon_dun01`–`gon_dun03` | Un misterioso hilo rojo | Una sacerdotisa o una ninfa | Gonryun sella. El hilo cierra. |
| Juperos | `juperos_01`, `jupe_core` | Una pieza metálica con runas talladas | Un robot o un investigador | Juperos todavía espera una orden. |
| Cueva de Louyang | `lou_dun01`–`lou_dun03` | Un trozo de papel con un ritual escrito | Un monje o un soldado | Louyang guarda un linaje. |
| Torre de Thanatos | `tha_t01`–`tha_t05` | Una extraña gema trapezoidal con un brillo negro | Un recuerdo o un encargado de piso | Thanatos junta dolor y destino. |
| Lago del Abismo | `abyss_01` | Una escama de un dragón primigenio | Un Ferus o un vigía | El lago guarda lo que no devolvió. |
| Santuario de Rachel | `ra_san01`–`ra_san05` | Un trozo de tela manchado de sangre | Un sacerdote o un fiel | El sombrero se consagra al cerrarse. |
| Fábrica de Kiel | `kh_dun01`–`kh_dun02` | Una bonita marioneta que parece moverse cuando nadie la ve | Un robot o un técnico | Kiel es fábrica y oficio. |
| Abadía de Nameless | `abbey01`–`abbey03` | Una reliquia corrompida | Una monja o un monje | La abadía pide un voto. |
| Palacio de Amatsu | `ama_dun01`–`ama_dun03` | El corazón de una muñeca Miyabi | Una muñeca o un sirviente | Amatsu es papel, tela y oficio. |
| Bosque de Moscovia | `mosk_dun01`–`mosk_dun02` | Un antiguo peine de madera con una inscripción | Un cazador o un espíritu | Moscovia habla de rito. |
| Mazmorra de magma | `mag_dun01`–`mag_dun02` | Un trozo de carbón que arde pero no se consume | Un herrero o un Deleter | El fuego prueba la pieza. |
| Volcán de Thor | `thor_v01`–`thor_v02` | La chispa del hijo de Loge | Logeson, en `thor_v01 49,137` | Se reutiliza el NPC que ya está. |
| Templo de Odin | `odin_tem01`–`odin_tem02` | Una brillante pluma extrañamente ligera | Un Skeggiold o un cuervo | Odin mira desde arriba. |

La pregunta de cada NPC queda por escribir. Es una sola, y sale de la reliquia de esa fila.

`O` oeste, `E` este, `N` norte, `S` sur. Diagonales: `NE`, `NO`, `SE`, `SO`.

### NPC fáciles, ubicaciones definidas

| Mapa | Coord | Mira | Sprite / nota |
|---|---|---|---|
| `pay_dun03` | 221, 221 | S | Espiritista |
| `in_sphinx5` | 113, 73 | N | Arqueólogo |
| `moc_pryd03` | 181, 84 | O | Arqueólogo |
| `iz_dun03` | 265, 208 | O | Marina sphere. La pregunta es cómo agarrar el huevo sin romperlo. |
| `orcsdun01` | 74, 31 | NE | Orco guerrero muerto. La pregunta es qué tomar del cuerpo. |
| `gef_dun03` | 179, 77 | O | Sacerdote que mira al vacío |
| `c_tower3` | 118, 96 | S | Montón de piezas y engranajes. La pregunta es qué piezas tomar. |
| `ein_dun02` | 177, 207 | S | Minero |
| `ayo_dun02` | 150, 238 | S | Místico o sacerdote |
| `mjo_dun03` | 86, 220 | S | Minero |
| `treasure02` | 21, 146 | N | Invisible, sobre un cofre. La pregunta es un minijuego para abrir el cofre. |
| `tur_dun04` | 99, 111 | S | Arqueólogo Leiphen |

### NPC difíciles, ubicaciones definidas

| Mapa | Coord | Mira | Sprite / nota |
|---|---|---|---|
| `ice_dun03` | 269, 35 | NO | NPC o personaje con efecto Frost Diver permanente, si se puede. |
| `bra_dun02` | 30, 91 | NE | Alquimista |
| `c_tower4` | 118, 111 | — | Técnico o mecánico. Mira sin definir. |
| `gl_cas02` | 105, 180 | — | Invisible, sobre la silla del rey. Diálogo corto: se activa un mecanismo y se encuentra un compartimento secreto detrás de la silla. |
| `gon_dun03` | 124, 272 | SO | Taoist Hermit. Pregunta filosófica taoísta; cualquier respuesta es correcta. |
| `jupe_core` | 150, 130 | S | Arqueólogo o sabio de Juno |
| `lou_dun03` | 32, 256 | S | `4_M_CHNMONK` |
| `tha_t12` | 164, 86 | SO | `PURPLESTONE` recoloreado a gris o negro |
| `abyss_03` | 55, 140 | SE | `4_M_CRU_CRUA`, experto en dragones |
| `ra_san05` | 156, 156 | S | `4_F_MASK1`, cultista sospechoso |
| `kh_dun02` | 226, 145 | — | Artesano. Mira sin definir. |
| `abbey03` | 78, 155 | N | Dark Priest |
| `ama_dun03` | 120, 178 | S | Muñeca Miyabi |
| `mosk_dun02` | 202, 162 | O | Niño de Moscovia. Cuenta la casa ambulante de Baba Yaga y pregunta si quiere ver lo que se encontró allá. |
| `mag_dun02` | 247, 63 | — | Mismo sprite que el guardia cercano, `4_M_EIN_SOLDIER`. Mira sin definir. |
| `thor_v01` | 49, 137 | S | Se reutiliza Logeson. El diálogo de la chispa se suma al que ya tiene. |
| `odin_tem03` | 277, 26 | S | Valkiria. Habla del Valhalla y del renacer; al reconocer que el personaje pasó por allá, da una de sus plumas. |

El efecto de Frost Diver en la cueva de hielo: el destello del skill no queda fijo. El cuerpo congelado sí se puede dejar permanente en un NPC con sprite de persona. Falta probar en el cliente que se pueda hablar con él.

`PURPLESTONE` es sprite de monstruo. El color de ropa del servidor pinta jobs de jugador. Gris o negro en esa piedra pide paleta en el cliente.

Clock Tower difícil queda en `c_tower4`. Moscovia queda en `mosk_dun02`. Magma queda en `mag_dun02`. Thor sigue en Logeson, en el primer piso.

### Sorteo por intento

| Paso | Sorteo |
|---|---|
| Inicial → Imperfecto | 2 fáciles y 1 difícil, al azar |
| Imperfecto → Definitivo | 3 difíciles, al azar |

En ambos pasos hay que traer **al menos una** reliquia de los tres dungeons sorteados. Bonus interno, no se dice: cuantas más reliquias lleve, mayor chance de éxito.

Tras un fallo hay que conseguir reliquias nuevas. Las marcas de quest de ese intento se limpian.

### Lo que oye el jugador

Prima el lore. El NPC habla del lugar y de lo que hay que ir a buscar. No explica chances, porcentajes, pools, el mínimo de reliquias ni el bonus secreto.

Puede advertir en el mundo: el hilo puede ceder, la reliquia a veces se resiste. El jugador tiene que entender el riesgo. No hace falta el número.

Tampoco se le dice que puede reintentar apenas junte otra vez los materiales. Simplemente puede.

Tampoco se le dice cuántos errores tolera el sombrerero.

## 7. El oficio: explicar y repetir

Cada fabricación o incrustación ocurre en diálogo con el sombrerero.

1. El sombrerero explica los pasos, en orden, con lenguaje de oficio.
2. El personaje tiene que repetir esos pasos, también en diálogo, eligiendo qué va primero, qué va después, cómo se tensa el hilo, cuándo se asienta la reliquia.
3. Hay tolerancia: un error se puede corregir. El sombrerero lo marca en el mundo (“así no, vuelve a tensar”) sin hablar de chances.
4. Cuantas más equivocaciones, mayor la probabilidad de fallo.
5. Si el intento falla, el siguiente vuelve a ser explicar y repetir.

Los pasos cambian según la etapa. El inicial enseña el oficio. Las incrustaciones reutilizan esos pasos y suman la reliquia.

El diálogo concreto se escribe al implementar. Esta sección fija la regla.

## 8. Flujo

```text
Nivel 100 + job third
        |
        v
Hablar con el sombrerero ("háblame de tu arte")
        |
        v
Artesano de Hugel: Materiales de Costura comunes (100.000z)
        |
        v
Sombrerero explica el oficio; el personaje repite
        |
        +-- éxito --> Sombrero inicial
        +-- fallo --> se pierden los materiales; no hay sombrero
        |
        v
Sorteo: 2 dungeons fáciles + 1 difícil
        |
        v
Al menos una reliquia (más reliquias, más chance; no se dice)
        |
        v
Materiales comunes otra vez + diálogo de incrustar
        |
        +-- éxito --> Imperfecto
        +-- fallo normal --> inicial sigue; reliquias y materiales se pierden
        +-- catastrófico --> se pierde el sombrero inicial
        |
        v
Sorteo: 3 dungeons difíciles
        |
        v
Al menos una reliquia
        |
        v
Materiales avanzados (200.000z) + diálogo de incrustar
        |
        +-- éxito --> Definitivo (ítem original)
        +-- fallo normal --> imperfecto sigue
        +-- catastrófico --> vuelve al inicial
```

Si el sombrero se pierde, se vende o se quiere otro, se habla otra vez con el sombrerero y se empieza el mismo flujo. Un personaje puede fabricar todos los que quiera. Los sombreros se pueden vender.

## 9. Chances propuestas

Números internos. No van al diálogo.

Hay tolerancia de **un** error. El primero no baja la chance. Desde el segundo, cada error resta.

### Chance de éxito, con 0 o 1 error y una sola reliquia

| Intento | Éxito |
|---|---|
| Fabricar inicial | 80% |
| Inicial → Imperfecto | 65% |
| Imperfecto → Definitivo | 50% |

### Reliquias extra

| Reliquias traídas | Suma al éxito |
|---|---|
| 1 | +0 |
| 2 | +10 |
| 3 | +20 |

Tope de éxito: 90%. Aunque traiga las tres y no se equivoque, puede fallar.

### Errores al repetir

| Errores | Efecto |
|---|---|
| 0 | Chance de la tabla |
| 1 | Igual: entra en la tolerancia |
| 2 | −15 |
| 3 | −30 |
| 4 o más | El intento falla |

### Catastrófico

Solo existe cuando ya hay sombrero.

| Intento | Si el intento falla, chance de que sea catastrófico |
|---|---|
| Fabricar inicial | 0. El fallo pierde materiales. |
| Inicial → Imperfecto | 8%. Se pierde el sombrero inicial. |
| Imperfecto → Definitivo | 8%. Vuelve al inicial. |

Un catastrófico del paso a definitivo se lleva el refine del imperfecto.

Siempre que se falla hay que conseguir reliquias nuevas, salvo el fallo del inicial, que todavía no pide reliquia.

No hay tope diario.

## 10. Fallos, qué se pierde

| Operación | Fallo normal | Fallo catastrófico |
|---|---|---|
| Fabricar inicial | No hay sombrero. Se pierden los Materiales de Costura comunes. | No aplica |
| Inicial → Imperfecto | Conserva el inicial. Pierde reliquias y materiales comunes. | Se pierde el sombrero inicial |
| Imperfecto → Definitivo | Conserva el imperfecto. Pierde reliquias y materiales avanzados. | Vuelve al inicial |

El NPC advierte el riesgo con lenguaje de oficio, sin porcentajes.

## 11. Comercio, pérdida y varios sombreros

- Materiales de Costura: se fabrican varios y se comercian.
- Sombreros fabricados: se pueden vender. Un personaje puede tener o hacer más de uno.
- Perder el sombrero equivale a fabricar uno nuevo.
- Completar la quest con un personaje no desbloquea el sombrero de otro.

Los doce originales (`5898`–`5907`, `18791`, `18793`) ya no tienen restricción de comercio en el `item_db`. Inicial e imperfecto, cuando existan, también se podrán vender.

## 12. Alcance por personaje

- Cada personaje inicia y desarrolla su fabricación.
- Materiales, reliquias de quest log y etapa pertenecen a ese personaje.
- El sombrero y los dungeons sorteados pueden diferir entre personajes.
- No se comparte el progreso de fabricación en la cuenta.
- El acceso a un dungeon, si otro personaje de la cuenta ya lo abrió, no se exige de nuevo: basta poder entrar.

## 13. Reglas de diseño

1. La dificultad es recorrer dungeons, reunir materiales y repetir el oficio.
2. Basta poder entrar al dungeon. La reliquia sale de hablar con un NPC de adentro.
3. La reliquia es diálogo y quest log, no un objeto.
4. Un solo sombrerero enseña a hacer un sombrero que resuene con el alma.
5. El sombrerero explica, el personaje repite. Más errores, más fallo.
6. Materiales de Costura: etc., se gasta en cada intento, dos tipos.
7. Todos siguen la misma ruta. Varía el sombrero y el sorteo de dungeons.
8. Ambos pasos de mejora piden al menos una reliquia.
9. El inicial puede fallar. El fallo pierde los materiales.
10. El catastrófico del paso inicial destruye el sombrero inicial.
11. Inicial: sin refine y sin slot. Imperfecto: refine, sin slot. Definitivo: ítem original.
12. Perder el sombrero o querer otro es empezar de nuevo.
13. Se puede vender. Se pueden fabricar varios.
14. Nivel 100 desde el primer diálogo.
15. Un dungeon entra solo si su lore explica la reliquia.
16. Al jugador se le habla del mundo. Chances, pools y bonus secreto quedan fuera del diálogo.

## 14. Pendiente antes de implementar

### Recetas y NPCs

- Nombre, sprite y coordenada del artesano en Hugel.
- Diálogo de “háblame de tu arte”.
- Los pasos de cada etapa y las opciones para repetirlos.
- Diálogo del artesano.

### Dungeons

- Cerrar o ajustar los pools propuestos.
- La pregunta de cada NPC de dungeon. Algunas ya tienen el tipo de pregunta.
- Mira de `c_tower4`, `gl_cas02`, `kh_dun02` y `mag_dun02`.
- Probar en el cliente el NPC congelado de `ice_dun03` y el recolor de `PURPLESTONE`.
- Ajustar las chances si el diálogo resulta demasiado duro o demasiado blando.

### Etapas e ítems

- Efectos exactos de inicial e imperfecto para los doce sombreros.
- IDs custom de inicial e imperfecto, comerciables.
- Transferencia de refine al crear el original.
- Inventario lleno, desconexión y pérdida o duplicado.

## 15. Resumen

La quest es una fabricación individual en tres etapas: **Inicial → Imperfecto → Definitivo.**

A nivel 100 el sombrerero de Alberta enseña a hacer un sombrero que resuene con el alma. El artesano de Hugel fabrica los Materiales de Costura: 100.000z el común, 200.000z el avanzado. Cada intento es un diálogo: el sombrerero explica, el personaje repite. Un error se tolera. Más errores suben el fallo. El inicial puede fallar.

Las mejoras sortean dungeons. Hace falta al menos una reliquia. Cada NPC de dungeon hace una sola pregunta. Más reliquias ayudan, y eso no se dice.

El inicial da un efecto chico, sin refine ni slot. El imperfecto da casi todo, se refina y no tiene slot. El definitivo es el ítem original.
