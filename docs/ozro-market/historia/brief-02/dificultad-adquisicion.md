> **Implementado:** el motor vive en `ozro-data` (`analyzers/acquisition_difficulty.py`).  
> Genera `ozro_acq_mobs` / `ozro_acq_routes` / `ozro_acq_items` vía `pipeline.py analyze acquisition`.  
> El modelo cerrado (sin knobs) prioriza lo que el dataset permite medir de verdad: rareza efectiva, supply farm abierto, fricción desde Prontera, amenaza de combate proxy, rutas indirectas (craft/box/barter/shop) y `acquisition_value_zeny = horas × 100000`.  
> Este documento quedó como exploración; el contrato consumible está en `ozro-data/DATA.md` §3.6.1.

Mi conclusión inicial es que **tienes suficiente información para construir un modelo bastante sólido de dificultad de adquisición**, pero no para determinar todavía el valor económico real de los objetos.

Y creo que hay una distinción fundamental que debería orientar todo el diseño:

**No deberíamos intentar medir qué tan valioso es un objeto directamente. Deberíamos medir qué tan difícil es incorporarlo al inventario de un jugador, qué tan disponible está para el conjunto de jugadores y qué utilidad potencial tiene.** El valor económico se calcularía después, a partir de esas dimensiones.

Además, no utilizaría un único puntaje de dificultad. Mantendría varias dimensiones independientes y construiría indicadores agregados a partir de ellas.

Esto permite explicar por qué un objeto es caro, detectar errores y modificar una parte del modelo sin tener que recalibrarlo todo.

# 1. Qué tenemos realmente para trabajar

Revisando el brief y el schema, hay una cantidad importante de información que permite reconstruir las rutas de adquisición de los objetos.

El modelo tiene, entre otras cosas:

| Dimensión | Información disponible | Tablas relevantes |
|---|---|---|
| Existencia del objeto | Tipo, categoría, estadísticas, peso, slots, restricciones, scripts | `items`, `item_scripts`, `item_restrictions` |
| Rareza | Probabilidades de drop y ajustes de rates | `mob_drops`, `dataset_rates` |
| Dificultad del enemigo | HP, ataque, defensa, nivel, elemento, habilidades | `mobs`, `mob_skills` |
| Disponibilidad de enemigos | Cantidad, respawn, mapa, tipo de spawn, condiciones | `spawns` |
| Acceso geográfico | Conexiones, distancias, rutas, condiciones y costos | `maps`, `map_connections`, `map_distances`, `map_routes` |
| Acceso mediante NPCs | Funciones, scripts, quests, recompensas | `npcs`, `npc_functions`, `npc_quests`, `npc_script_rewards` |
| Progresión | Requisitos y objetivos de quests e instancias | `quests`, `quest_targets`, `instances`, `instance_maps` |
| Adquisición indirecta | Cajas, recetas, intercambios, transformaciones, encantamientos | `boxes`, `recipes`, `barters`, `enchantments`, etc. |
| Dependencias | Relaciones entre objetos y procesos | `item_dependencies` |
| Fuentes unificadas | Resultados y procedimientos de adquisición | `acquisition_outputs` |
| Trazabilidad | Origen de la información | `source_provenance` |

Lo particularmente interesante es que no tenemos solamente una colección de objetos, mobs y mapas. Tenemos buena parte de las relaciones necesarias para reconstruir cómo se obtiene un objeto.

Por ejemplo:

`Jugador → Acceso al mapa → Acceso al mob → Capacidad de matarlo → Probabilidad de drop → Obtención del objeto`.

Y también:

`Jugador → Obtención de materiales → Proceso de fabricación → Probabilidad de éxito → Objeto resultante`.

Esto es mucho más útil para nuestro propósito que intentar asignar rareza o valor directamente desde las propiedades de un ítem.

El brief ya establece que la información disponible describe el mundo, pero no constituye una taxonomía económica validada ni una fuente de precios. También reconoce que faltan datos de población, progresión y utilidad observada.  

# 2. Mi propuesta: separar las capas de dificultad y valor

Propongo trabajar con nueve dimensiones.

No todas tienen que terminar convertidas en horas. Algunas describen características del objeto o de sus fuentes; otras sí representan costos de adquisición.

| Dimensión | Qué mide | ¿Se puede calcular? |
|---|---|---|
| 1. Rareza | Qué tan improbable es obtenerlo por intento | Sí |
| 2. Accesibilidad | Qué tan difícil es llegar a sus fuentes | Sí, relativamente |
| 3. Dificultad de combate | Qué tan difícil es derrotar a sus fuentes | Parcialmente |
| 4. Disponibilidad | Cuántas oportunidades reales de obtención existen | Sí, con supuestos |
| 5. Restricción temporal | Cuánto limita el tiempo o frecuencia de acceso | Parcialmente |
| 6. Complejidad de adquisición | Cuántos pasos, materiales y procesos requiere | Sí |
| 7. Diversidad de fuentes | Cuántas alternativas independientes existen | Sí |
| 8. Utilidad | Qué función cumple y qué importancia potencial tiene | Parcialmente |
| 9. Evidencia | Qué tan confiables son los datos utilizados | Sí, como indicador de confianza |

La distinción importante es que **rareza, dificultad y escasez no son sinónimos**.

Consideremos tres objetos hipotéticos:

- Objeto A: 0.1% de drop de un monstruo muy débil que aparece abundantemente.
- Objeto B: 5% de drop de un MVP que aparece una vez cada varias horas.
- Objeto C: 1% de drop de un monstruo difícil, pero existen cinco fuentes alternativas.

A tiene una probabilidad individual de drop muy baja. Sin embargo, podría ser mucho más abundante que B.

B tiene una probabilidad de drop relativamente alta, pero su suministro puede estar severamente limitado.

C tiene una fuente individual poco generosa, pero su diversidad de fuentes puede facilitar considerablemente su adquisición.

Un único atributo `rarity` no representaría correctamente ninguno de estos escenarios.

# 3. Cómo medir cada dimensión

## 3.1. Rareza: probabilidad de obtención

Esta es la dimensión más sencilla de calcular porque disponemos de `mob_drops`.

Para cada fuente necesitamos:

- Identificador del mob.
- Objeto obtenido.
- Probabilidad base.
- Probabilidad efectiva.
- Ajuste de rate.
- Tipo de drop.
- Eventuales bonificaciones de mapa.
- Fuente de la información.

La magnitud fundamental sería:

\[
P_{drop}(i,s)
\]

Donde:
- \(i\): objeto.
- \(s\): fuente de adquisición.

Para un objeto obtenido de varias fuentes independientes, la probabilidad de obtenerlo al menos una vez después de una oportunidad en cada fuente sería:

\[
P(i)=1-\prod_{s=1}^{n}(1-P_{drop}(i,s))
\]

Esto sirve para medir la rareza, pero todavía no la disponibilidad real.

**Importante:** utilizaría `chance_effective` cuando su estado y unidad sean confiables. No volvería a aplicar los rates del servidor sobre una probabilidad que ya los incorpora. `chance_base`, `rate_adjust`, `rate_key` y `rate_status` permiten auditar esa operación.

Tampoco confundiría probabilidad de obtención con cantidad esperada de objetos. Para una simulación económica interesa especialmente esta última, porque algunos procesos pueden producir más de una unidad.

## 3.2. Accesibilidad: dificultad de llegar a la fuente

Aquí tenemos una ventaja importante: el modelo de mapas.

Las tablas `map_connections`, `map_distances` y `map_routes` permiten determinar:

- Si existe una ruta.
- Cuántas conexiones requiere.
- Cuánta fricción relativa tiene.
- Qué tipo de conexiones intervienen.
- Si requiere NPCs, objetos o zeny.
- Si existen condiciones para atravesarla.

Yo conservaría dos valores:

**A. Accesibilidad topológica**

Indica si el mapa es alcanzable y mediante cuántas conexiones.

**B. Fricción de acceso**

Representa la dificultad relativa del desplazamiento, considerando el peso de las conexiones y sus condiciones.

Aquí hay una consideración importante: el peso de una conexión representa una medida relativa de fricción o conveniencia, no necesariamente minutos de desplazamiento.

No lo convertiría directamente en tiempo de juego. Lo utilizaría como indicador de dificultad geográfica. Para transformarlo en minutos necesitaríamos calibrarlo contra tiempos reales.

También separaría el acceso geográfico del acceso por progresión.

Por ejemplo, un mapa puede estar a dos conexiones de Prontera, pero exigir una quest, un objeto o el acceso a una instancia.

El resultado sería algo parecido a:

```text
MAP ACCESS
    reachable: true
    hop_count: 4
    friction: 12.5
    zeny_cost: 0
    required_items: []
    progression_gate: true
    gate_type: quest
```

No todos los campos tienen que ser conocidos para todos los mapas. Los desconocidos deben permanecer como tales.

## 3.3. Dificultad del enemigo: capacidad de derrotarlo

Esta es probablemente la dimensión más importante para tu hipótesis de jugadores simulados.

Tenemos información considerable de los enemigos:

- Nivel.
- HP efectivo.
- Ataque.
- Defensa física y mágica.
- Elemento.
- Raza y tamaño.
- Habilidades.
- Invocaciones.
- Características especiales.

Con esto podemos construir un perfil de dificultad de cada mob.

Pero hay una limitación: **la dificultad de un mob no es una propiedad absoluta; depende del jugador que intenta derrotarlo.**

Un MVP puede ser trivial para un jugador optimizado y completamente imposible para un personaje de nivel medio.

Por eso no asignaría un único `mob_difficulty`.

Construiría una matriz:

| Mob | Novato | Intermedio | Equipado | Endgame |
|---|---:|---:|---:|---:|
| Poring | 1.00 | 1.00 | 1.00 | 1.00 |
| Orc Warrior | 0.95 | 1.00 | 1.00 | 1.00 |
| High Orc | 0.00 | 0.80 | 1.00 | 1.00 |
| MVP X | 0.00 | 0.00 | 0.35 | 1.00 |

Los números son ilustrativos, no resultados de tu base de datos.

La matriz representaría la **capacidad de farmear de manera viable**:

\[
C(t,m)\in[0,1]
\]

Donde:
- \(t\): tier del jugador.
- \(m\): mob.

Un valor de cero significa que ese perfil no puede farmearlo. Un valor cercano a uno representa una fuente viable.

Esto permite modelar algo que considero fundamental:

Un objeto puede ser prácticamente imposible de conseguir para el 80% de los jugadores, aunque tenga una probabilidad de drop relativamente generosa.

### Cómo construir los tiers

Los tiers deberían tener atributos propios, no ser simplemente rangos de nivel.

Por ejemplo:

| Parámetro | Novato | Intermedio | Equipado | Optimizado |
|---|---:|---:|---:|---:|
| Nivel | Configurable | Configurable | Configurable | Configurable |
| DPS estimado | Bajo | Medio | Alto | Muy alto |
| HP efectivo | Bajo | Medio | Alto | Muy alto |
| Reducción de daño | Baja | Media | Alta | Alta |
| Capacidad de curación | Baja | Media | Alta | Alta |
| Acceso a contenido | Limitado | Parcial | Amplio | Completo |

Estos atributos son decisiones de diseño.

Los datos actuales permiten construir la dificultad de los enemigos, pero no permiten deducir cuánto daño produce cada tipo de jugador, cuánto resiste o qué tan bien utiliza sus habilidades.

Para una primera versión utilizaría perfiles relativamente genéricos. Después podemos introducir especializaciones por clase o build.

## 3.4. Disponibilidad: cuántas oportunidades reales existen

Aquí entran las tablas `spawns`.

Hay que considerar:

- Cantidad de mobs.
- Cantidad de apariciones.
- Respawn mínimo y máximo.
- Tipo de spawn.
- Mapa.
- Condiciones.
- Clasificación del spawn.

La idea es distinguir dos situaciones:

**Fuente abundante:** muchos mobs disponibles, respawn rápido y posibilidad de farmear continuamente.

**Fuente limitada:** pocos mobs, respawn prolongado, condiciones especiales o disponibilidad restringida.

Podemos obtener una tasa potencial de apariciones:

\[
R_{spawn}(m,map)
\]

Expresada en apariciones por hora.

De ahí podemos estimar la capacidad máxima de suministro de una fuente.

Por ejemplo, si un grupo de diez monstruos reaparece cada dos minutos:

\[
R_{spawn}=10\times\frac{60}{2}=300
\]

Potencialmente existen 300 oportunidades de combate por hora.

Eso no significa que un jugador pueda matarlos todos. Significa que la disponibilidad de la fuente no sería el principal limitante.

El límite efectivo dependerá de la capacidad del jugador y de la competencia por la fuente.

**Advertencia:** los datos de spawn provienen de extracción de scripts. Además, el brief reconoce que parte de ellos todavía no está verificada. No asumiría que cada registro representa una aparición independiente y válida sin antes normalizarlo.

## 3.5. Restricción temporal: los time gates

La dificultad temporal debe ser independiente de la dificultad de combate.

Un jugador puede ser perfectamente capaz de matar un MVP, pero no puede obtener diez drops si solamente existe una oportunidad cada cierto tiempo.

Aquí utilizaría:

- `spawns.respawn_min`
- `spawns.respawn_max`
- `spawns.spawn_condition`
- `instances`
- `quests`
- Evidencia de scripts NPC.

No obstante, hay una distinción importante: `instances.time_limit_seconds` representa la duración límite de una instancia, no necesariamente su tiempo de espera para volver a entrar.

No asumiría cooldowns diarios o restricciones de acceso que no estén explícitamente demostradas.

En otras palabras, podemos detectar y modelar varios gates, pero no garantizar que todos estén documentados.

## 3.6. Complejidad de adquisición: rutas indirectas

Aquí es donde el schema resulta especialmente interesante.

Tenemos recetas, cajas, barters, encantamientos, transformaciones, recompensas de NPC y dependencias.

Esto permite modelar adquisiciones que no dependen directamente de matar un mob.

Por ejemplo:

```text
Objeto final
    └── Receta
         ├── Material A
         │    └── Drop de Mob X
         ├── Material B
         │    └── Recompensa de Quest
         └── 100.000 zeny
```

La adquisición del objeto depende de todas esas rutas.

Además, podemos identificar procesos destructivos.

Supongamos:

- Se necesitan tres materiales.
- El proceso tiene un 50% de probabilidad de éxito.
- Los materiales se consumen incluso cuando falla.

Entonces:

\[
E(Intentos)=\frac{1}{0.5}=2
\]

\[
E(Materiales)=3\times2=6
\]

El objeto requiere, en promedio, seis materiales, no tres.

Esta distinción puede alterar considerablemente la valoración de objetos utilizados en procesos de refinamiento, encantamiento o fabricación.

Las tablas más importantes serían:

- `recipes` y `recipe_materials`.
- `enchantments` y `enchant_materials`.
- `enchant_options`.
- `enchant_upgrades`.
- `npc_item_transforms`.
- `barter_items` y `barter_required_items`.
- `boxes` y `box_rewards`.
- `item_dependencies`.

No todos los procesos tienen probabilidades de éxito o fracaso suficientemente documentadas. En esos casos debe registrarse un costo incompleto o desconocido, no inventar una probabilidad.

## 3.7. Diversidad de fuentes

Considero que esta dimensión merece atención especial.

No es lo mismo un objeto que proviene exclusivamente de un MVP que uno que puede conseguirse mediante cinco monstruos, dos cajas y una receta.

Pero contar las filas de `acquisition_outputs` no sería correcto.

Hay que contar **fuentes de adquisición independientes y funcionalmente distintas**.

Por ejemplo, dos spawns del mismo MVP en mapas diferentes no necesariamente representan dos fuentes independientes de suministro.

Una mejora sería calcular un número efectivo de fuentes:

\[
N_{fuentes}=
\frac{(\sum_s \lambda_s)^2}
{\sum_s \lambda_s^2}
\]

Donde \(\lambda_s\) es el suministro esperado por hora de cada fuente.

Esto permite considerar tanto la cantidad de fuentes como su importancia relativa.

Si existen cinco fuentes, pero una produce el 99% del suministro, el número efectivo será cercano a uno.

No sustituye el análisis de adquisición, pero ofrece un indicador útil de concentración del suministro.

## 3.8. Utilidad: funcional, estética y estratégica

Aquí sería cuidadoso con la automatización.

Podemos determinar bastantes características funcionales desde los datos:

- Estadísticas de equipamiento.
- Nivel requerido.
- Clases compatibles.
- Slots.
- Refinabilidad.
- Efectos de scripts.
- Bonificaciones de combos.
- Materiales necesarios para habilidades.
- Objetos requeridos para progresión.
- Objetos utilizados en recetas y encantamientos.

También tenemos `is_costume`, que sirve como indicador de carácter estético.

Sin embargo, no asumiría que todo objeto que no sea costume es funcionalmente valioso, ni que todos los costumes carecen de utilidad.

Propongo clasificar la utilidad mediante etiquetas:

| Categoría | Interpretación |
|---|---|
| Combat | Mejora las capacidades de combate |
| Progression | Permite acceder a contenido o progresar |
| Consumable | Tiene utilidad recurrente |
| Crafting | Es un material de fabricación |
| Convenience | Facilita alguna actividad |
| Cosmetic | Su función principal es estética |
| Collection | Valor de colección |
| Unknown | No hay información suficiente |

Un objeto puede tener varias etiquetas.

Podemos añadir importancia estratégica cuando un objeto sea requisito de otros objetos relevantes.

Eso se puede obtener parcialmente mediante el grafo de dependencias.

**Pero hay algo que no podemos medir todavía: la demanda real.**

Que un objeto sea funcional no significa que los jugadores lo quieran. Que sea necesario para fabricar algo tampoco indica cuántos jugadores intentarán fabricarlo.

La utilidad potencial sí podemos estimarla. La demanda tendría que ser una capa posterior, definida por preferencias de diseño o inferida de fuentes externas.

---

# 4. La pieza central: jugadores simulados y horas de adquisición

Aquí es donde uniría todas las dimensiones anteriores.

No utilizaría la dificultad del mob como valor final. La utilizaría para determinar qué jugadores pueden acceder a qué fuentes y cuánto rendimiento pueden obtener de ellas.

Para cada tier de jugador y cada fuente necesitamos calcular:

1. ¿Puede llegar?
2. ¿Puede matar al enemigo o ejecutar el proceso?
3. ¿Cuánto tarda?
4. ¿Cuántas oportunidades tiene?
5. ¿Cuál es su rendimiento esperado?

Definamos:

- \(t\): tier del jugador.
- \(s\): fuente.
- \(i\): objeto.
- \(A(t,s)\): accesibilidad de la fuente.
- \(C(t,s)\): capacidad de obtener el objeto mediante esa fuente.
- \(K(t,s)\): kills por hora.
- \(P(i,s)\): probabilidad de drop.
- \(Q(i,s)\): cantidad esperada por obtención.

El suministro individual esperado sería:

\[
\lambda(t,i,s)=
A(t,s)\times C(t,s)\times K(t,s)
\times P(i,s)\times Q(i,s)
\]

Unidad:

\[
\text{objetos/hora}
\]

Esto es una simplificación inicial. Posteriormente habría que limitar los kills por la disponibilidad de spawns y considerar los tiempos de desplazamiento, espera y competencia.

### Ejemplo: jugador intermedio

Supongamos:

- Puede acceder al mapa.
- Puede matar al mob.
- Mata 12 mobs por hora.
- El objeto tiene 10% de drop.
- Cada drop entrega una unidad.

Entonces:

\[
\lambda=12\times0.10=1.2
\]

Tiempo esperado para obtener una unidad:

\[
H=\frac{1}{1.2}=0.83\text{ horas}
\]

Es decir, aproximadamente 50 minutos.

Pero consideremos que un jugador novato no puede matar al mob:

\[
C(t,m)=0
\]

Para ese jugador:

\[
H=\infty
\]

No deberíamos asignarle 500 horas ni algún valor arbitrario. Sencillamente no tiene una ruta directa viable.

Esta es una de las ventajas más importantes de introducir los tiers.

### Pool efectivo de jugadores

Ahora necesitamos representar cuántos jugadores simulados pertenecen a cada tier.

| Tier | Jugadores simulados | Proporción |
|---|---:|---:|
| Novato | 40 | 40% |
| Intermedio | 30 | 30% |
| Equipado | 20 | 20% |
| Optimizado | 10 | 10% |

Nuevamente, son números ilustrativos.

La cantidad efectiva de jugadores capaces de farmear una fuente sería:

\[
N_{efectivo}(s)=
\sum_t N_t \times A(t,s)\times C(t,s)
\]

Esto representa la población simulada que realmente puede participar en la obtención.

Y es precisamente lo que necesitamos para modelar objetos cuyo acceso está concentrado en jugadores de alto nivel.

**La distribución de tiers no se puede obtener de las tablas actuales.** Debe establecerse como hipótesis configurable. El brief ya identifica explícitamente esta limitación. brief-02(1).md

# 5. Dos resultados distintos que no debemos confundir

Esta es otra distinción que considero fundamental para el sistema.

Necesitamos calcular dos cosas diferentes:

### A. Dificultad de obtención individual

¿Cuánto tiempo necesita un jugador de determinado tier para conseguir una unidad?

\[
H(t,i)=\min_{s\in S(i)}H(t,i,s)
\]

Es decir, el tiempo de la mejor ruta disponible para ese jugador.

Consideramos:
- Desplazamiento.
- Acceso.
- Preparación.
- Tiempo de combate.
- Probabilidad de obtención.
- Esperas y restricciones.

Si no existe una ruta viable, el resultado es infinito.

### B. Capacidad de suministro del servidor

¿Cuántos objetos podrían incorporar al sistema todos los jugadores simulados en una hora?

\[
S(i)=\sum_t N_t\times\sum_s\lambda(t,i,s)
\]

Unidad:

\[
\text{objetos/hora}
\]

Esta segunda magnitud representa el suministro potencial agregado. Se deben descontar las limitaciones de disponibilidad, competencia y rutas que compartan el mismo recurso.

¿Por qué necesitamos ambas?

Porque un objeto puede ser fácil de conseguir para un jugador optimizado, pero prácticamente imposible para los otros tres tiers.

También puede suceder que un objeto tenga una ruta individual relativamente lenta, pero muchísimas fuentes alternativas, generando un suministro total considerable.

Mi recomendación es conservar siempre ambos resultados:

| Indicador | Pregunta que responde |
|---|---|
| Horas personales | ¿Qué tan difícil es conseguirlo? |
| Suministro agregado | ¿Qué tan abundante puede ser? |
| Pool efectivo | ¿Cuántos perfiles pueden conseguirlo? |
| Fuentes efectivas | ¿Qué tan concentrada está su adquisición? |

De esta manera podemos representar la diferencia entre dificultad personal y escasez económica.

# 6. Cómo resolver los distintos tipos de adquisición

Hay algo que debemos cuidar en el diseño: no todas las fuentes funcionan igual.

No podemos aplicar la misma fórmula a un mob, una caja, una receta y un NPC.

Propongo que cada ruta tenga un modelo de adquisición propio, pero que todas terminen entregando un resultado común:

**Costo esperado de obtener una unidad del objeto final.**

Por ejemplo:

| Tipo de ruta | Cómo determinar su costo |
|---|---|
| Mob drop | Horas de farmeo / probabilidad |
| MVP | Combate + respawn + restricciones |
| Quest | Tiempo de objetivos + materiales + gates |
| Box | Costo de obtener la caja / probabilidad de recompensa |
| Recipe | Materiales + zeny + probabilidad de éxito |
| Barter | Costo de los materiales entregados |
| Enchant | Materiales + costo + riesgo de fallo |
| NPC Shop | Precio y restricciones de compra |
| Transformación | Costo de entrada + resultado del proceso |

El sistema debería poder recorrer las dependencias hasta llegar a fuentes primarias.

Por ejemplo, si necesitas un material para una receta, y ese material se consigue en una caja que a su vez requiere otro objeto, el motor debería resolver la cadena.

Esto también permite detectar ciclos, dependencias no resueltas y rutas incompletas.

### Ejemplos numéricos mínimos

**Farm común**

Un jugador mata 20 monstruos por hora. El objeto tiene 5% de probabilidad de drop.

\[
H=\frac{1}{20\times0.05}=1\text{ hora}
\]

**Proceso destructivo**

Una fabricación requiere dos unidades de material, tiene un 25% de éxito y consume los materiales en cada intento.

\[
E(Intentos)=\frac{1}{0.25}=4
\]

\[
E(Materiales)=2\times4=8
\]

El costo esperado son ocho materiales, no dos.

**MVP con time gate**

Supongamos que un MVP reaparece cada dos horas y tiene un 5% de probabilidad de entregar el objeto.

\[
E(Intentos)=\frac{1}{0.05}=20
\]

\[
H\approx20\times2=40\text{ horas}
\]

Es una aproximación que supone una única aparición por ciclo, capacidad de matar al MVP y ausencia de competencia. Si un tier no puede derrotarlo, su tiempo de adquisición directa es infinito.

Estos ejemplos muestran por qué no basta con calcular probabilidades de drop.

---

# 7. Cómo convertir todo esto en un valor económico

Llegados a este punto tendremos un perfil bastante completo de cada objeto.

Por ejemplo:

```text
ITEM: 12345

ACQUISITION
    sources: 3
    effective_sources: 1.8

RARITY
    effective_drop_chance: ...

ACCESS
    map_friction: ...
    progression_gate: ...

COMBAT
    novice: impossible
    intermediate: impossible
    equipped: feasible
    optimized: feasible

AVAILABILITY
    spawn_capacity: ...
    respawn_interval: ...

PERSONAL ACQUISITION
    novice: infinity
    intermediate: infinity
    equipped: 12.5 hours
    optimized: 4.2 hours

AGGREGATE SUPPLY
    expected_items_per_hour: ...

UTILITY
    functional: true
    cosmetic: false
    progression_dependency: true

CONFIDENCE
    source_quality: ...
    unresolved_dependencies: ...
```

Los números serían resultados del motor, no propiedades almacenadas directamente en `items`.

Con estos resultados podemos introducir una conversión a zeny.

Pero aquí aparece una decisión económica que no se puede deducir de la base de datos:

**¿Cuánto zeny debería representar una hora de juego?**

Necesitamos un parámetro de referencia:

\[
Z_h=\text{zeny objetivo por hora}
\]

Entonces:

\[
V_{adquisición}(i)=H_{referencia}(i)\times Z_h
\]

Esto nos da un valor de reposición expresado en zeny.

Por ejemplo, si una hora de adquisición representa 100.000 zeny:

| Objeto | Horas | Valor de adquisición |
|---|---:|---:|
| A | 0.5 | 50.000 |
| B | 5 | 500.000 |
| C | 20 | 2.000.000 |

Esto no es todavía el precio definitivo.

Es una equivalencia económica basada en el esfuerzo de adquisición.

Después podemos introducir utilidad, escasez y políticas de NPC para establecer precios de compra y venta.

No añadiría todavía un multiplicador arbitrario de utilidad. Como no conocemos la demanda real, sería fácil terminar fabricando precios subjetivos disfrazados de fórmulas.

Preferiría que la utilidad actuara inicialmente como una clasificación y como información para las políticas económicas.

# 8. Qué información del schema aprovecharía especialmente

Hay cuatro elementos que me parecen particularmente valiosos y que no deberíamos desaprovechar.

### 8.1. `acquisition_outputs`

Con 51.472 registros, esta tabla puede ser la entrada principal del motor de adquisición.

La utilizaría como índice unificado de las posibles salidas de adquisición.

Pero no la trataría como una tabla de fuentes independientes. Sus registros deben resolverse contra las tablas originales y sus identificadores.

La razón es sencilla: necesitamos diferenciar una fuente real de varias representaciones de la misma fuente.

### 8.2. `item_dependencies`

Con 37.129 registros, puede convertirse en la base del grafo de dependencias económicas.

Podemos obtener:
- Materiales de fabricación.
- Objetos derivados.
- Componentes de combos.
- Requisitos de intercambios.
- Dependencias de cajas.
- Relaciones entre objetos y procesos.

Esto permitiría detectar objetos importantes no porque sean particularmente raros, sino porque son necesarios para obtener muchos otros.

Es una forma de importancia estratégica distinta de la rareza.

### 8.3. `source_provenance`

Con 300.802 registros, tenemos una oportunidad importante de mantener la trazabilidad.

Cada resultado calculado debería conservar, cuando corresponda:

- Qué registros originales utilizó.
- De qué archivo provienen.
- Qué transformación se aplicó.
- Qué datos faltaban.
- Qué supuestos fueron introducidos.

No quiero que el sistema termine diciendo que un objeto cuesta dos millones de zeny sin poder explicar de dónde salió ese valor.

### 8.4. `mob_skills` y `skill_summons`

No reduciría la dificultad de los mobs a HP y nivel.

Un enemigo con poco HP, pero que invoca otros enemigos, se cura, utiliza estados alterados o tiene habilidades especiales puede ser mucho más difícil de farmear que otro con estadísticas superiores.

Estas tablas pueden ayudar a construir un índice de complejidad de combate.

No sustituyen una simulación real del combate, pero evitan que el modelo sea demasiado ingenuo.

# 9. Limitaciones y riesgos que detecté

Hay algunas cosas que resolvería antes de empezar a calcular valores masivamente.

### 9.1. Diferencias entre los conteos

Veo diferencias entre el inventario descrito en el brief y los conteos del dataset actual:

| Entidad | Brief | Dataset actual |
|---|---:|---:|
| Items | 29.061 | 22.622 |
| Maps | 405 mapas con spawn | 984 |
| Spawns | 3.656 canónicos | 9.375 |
| Mobs | 2.675 | 2.675 |

No necesariamente son inconsistencias. Por ejemplo, los 984 mapas pueden representar el catálogo completo y los 405 solamente los mapas donde se identificaron spawns.

Pero sí necesitamos documentar las diferencias de definición y cobertura.

Especialmente los objetos: necesitamos saber por qué 6.439 registros del universo descrito en el brief no aparecen en `items`.

No asumiría que el modelo económico cubre todos los objetos hasta resolverlo.

### 9.2. La probabilidad efectiva puede no estar disponible siempre

Tenemos `chance_effective`, pero también `rate_status`, `chance_status` y unidades.

No todos los registros necesariamente tienen una probabilidad normalizada y confiable.

Necesitamos distinguir:

- Probabilidad verificada.
- Probabilidad derivada.
- Probabilidad incompleta.
- Probabilidad desconocida.

Un dato desconocido no debe convertirse automáticamente en cero.

### 9.3. No tenemos tiempos reales de juego

Podemos establecer tiempos relativos y generar estimaciones mediante los jugadores simulados, pero no sabemos cuánto tarda realmente cada jugador en matar determinado mob, desplazarse o completar una quest.

Esto es especialmente importante para calibrar el modelo.

### 9.4. No tenemos demanda observada

Podemos estimar suministro, disponibilidad y utilidad potencial, pero no saber qué cantidad de un objeto querrían los jugadores.

Esta limitación debería mantenerse explícita incluso cuando tengamos un modelo de precios aparentemente completo.

---

# 10. Cómo lo implementaría

Mi recomendación es no modificar directamente la información original de los objetos para introducir todos estos valores.

Construiría una capa derivada de análisis económico.

La arquitectura podría ser:

```text
                    MASTER DATASET
                          |
                          |
                ACQUISITION GRAPH
                          |
              +-----------+-----------+
              |           |           |
            DROPS       RECIPES     NPC / BOX
              |           |           |
              +-----------+-----------+
                          |
                 SOURCE ANALYSIS
                          |
          +---------------+---------------+
          |               |               |
       ACCESS           COMBAT         TIME GATES
          |               |               |
          +---------------+---------------+
                          |
                  PLAYER SIMULATOR
                          |
                ACQUISITION SIMULATOR
                          |
          +---------------+---------------+
          |               |               |
       PERSONAL        AGGREGATE       SOURCES
        HOURS           SUPPLY         DIVERSITY
          |               |               |
          +---------------+---------------+
                          |
                    ITEM PROFILE
                          |
                 UTILITY CLASSIFIER
                          |
                   VALUE ENGINE
                          |
                    PRICE POLICY
```

Una ventaja de esta arquitectura es que podemos reemplazar o mejorar el simulador de combate sin modificar el análisis de rareza, los mapas o las recetas.

## Fases de implementación

| Fase | Objetivo | Resultado |
|---|---|---|
| 1 | Normalizar las fuentes de adquisición | Grafo de adquisición |
| 2 | Calcular rareza y disponibilidad | Probabilidad y suministro potencial |
| 3 | Modelar acceso y dificultad | Perfiles de accesibilidad y combate |
| 4 | Crear jugadores simulados | Capacidad por tier |
| 5 | Calcular tiempos | Horas individuales y suministro agregado |
| 6 | Resolver procesos indirectos | Costos de recetas, cajas, barters y demás |
| 7 | Clasificar utilidad | Perfil funcional de cada objeto |
| 8 | Construir valoración | Valor de adquisición y bandas económicas |
| 9 | Comparar con otras economías | Calibración y detección de desviaciones |

No implementaría todo de una vez.

Empezaría con drops directos, mapas, mobs, spawns y cuatro tiers de jugadores. Eso ya nos permitiría evaluar miles de objetos y detectar cuáles son realmente inaccesibles o escasos.

Después incorporaría las adquisiciones indirectas.

---

# 11. Mi recomendación final

Creo que tu hipótesis original es correcta en su planteamiento general, pero le haría una modificación importante:

**No intentaría calcular la dificultad de un objeto. Intentaría calcular la distribución de tiempos necesarios para obtenerlo, considerando quién puede obtenerlo y mediante qué rutas.**

De ahí surgen tres niveles de información:

**Nivel 1: Propiedades de adquisición**

Rareza, dificultad de combate, accesibilidad, disponibilidad, restricciones temporales, cantidad de fuentes y complejidad de los procesos.

**Nivel 2: Resultado de simulación**

Horas de adquisición por tier, población capaz de conseguirlo, rendimiento individual y suministro agregado.

**Nivel 3: Valoración económica**

Valor de reposición, escasez económica, utilidad potencial, precio de referencia y bandas de compra/venta.

Y conservaría una cuarta propiedad transversal: confianza de los resultados.

### Las cinco decisiones que tomaría ahora

1. **Mantener independientes las dimensiones.** No crear un `difficulty_score` que mezcle todo prematuramente.
2. **Crear perfiles de jugadores configurables.** No intentar inferir su distribución desde el mundo del juego.
3. **Separar horas personales de suministro agregado.** Son indicadores diferentes y ambos son necesarios.
4. **Resolver todas las rutas de adquisición.** Un drop directo no representa necesariamente el costo real de obtener un objeto.
5. **Convertir las horas en zeny únicamente mediante parámetros económicos explícitos.** Así podremos comparar distintas configuraciones sin alterar los datos originales.

Hay algo más que considero especialmente importante: el modelo debería permitirnos responder no solamente cuánto cuesta un objeto, sino también por qué.

Por ejemplo:

> Este objeto tiene un valor elevado porque solamente el 12% de los jugadores simulados puede acceder a su fuente, requiere derrotar un MVP con un tiempo de reaparición prolongado, tiene una probabilidad de obtención del 3% y no posee fuentes alternativas relevantes.

Ese resultado es mucho más valioso que decir simplemente que el objeto tiene una dificultad de 87/100.

**Mi propuesta sería que el primer producto de este trabajo no sea un tasador, sino un `Item Acquisition Analyzer`.**

Un motor que, para cada objeto, reconstruya sus rutas, estime los tiempos por tier, calcule el suministro potencial y documente las razones de su escasez.

Una vez que eso funcione, construir el tasador será considerablemente más sencillo y, sobre todo, podremos confiar mucho más en los precios que genere.