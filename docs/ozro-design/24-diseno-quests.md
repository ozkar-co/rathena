# Diseño de progresión, quests y desafíos de OzRo

**Estado:** documento marco de diseño. No constituye un roadmap ni autoriza implementaciones por sí mismo.  
**Ámbito:** quests de historia, quests de acceso, exploración, dungeons, instancias, desafíos, actividades recurrentes y recompensas.  
**Objetivo:** servir como referencia común al proponer, diseñar, evaluar y desarrollar contenido nuevo para OzRo.

> Este documento define cómo pensar el contenido y cómo conectarlo. No reemplaza el diseño detallado de una quest ni las especificaciones técnicas de cada sistema.

## 1. Principio rector

OzRo no debería depender únicamente de la secuencia tradicional de Ragnarok:

`subir nivel → conseguir equipo → matar monstruos más fuertes → conseguir mejor equipo`

El servidor puede sostener otras formas de progreso. El jugador también puede avanzar porque conoce el mundo, descubre lugares, comprende una historia, aprende las reglas de un dungeon o demuestra dominio de una mecánica.

**Principio de diseño:** no crear actividades cuyo único propósito sea entregar una recompensa. Crear experiencias que permitan al jugador descubrir, comprender, superar o dominar algo; la recompensa reconoce ese progreso.

Una quest valiosa debería producir al menos uno de estos resultados:

- El jugador conoce algo nuevo del mundo.
- El jugador puede acceder a un lugar, personaje, sistema o actividad que antes no tenía disponible.
- El jugador aprende o demuestra una habilidad.
- El jugador toma una decisión con consecuencias comprensibles.
- El jugador obtiene una recompensa que representa un logro o una nueva posibilidad.
- El mundo o el contenido cambia de manera perceptible por sus acciones.

No toda quest necesita cumplir todos estos puntos. Sí debe tener una función identificable.

## 2. Los tres ejes de progresión

El contenido debe alimentar uno o más de estos ejes. No es necesario que todos avancen al mismo ritmo.

| Eje | Qué representa | Formas de progreso | Ejemplos de resultados |
|---|---|---|---|
| **Mundo** | Lo que el jugador conoce y puede visitar | Historia, investigación, exploración, relaciones con NPCs, quests de acceso | Regiones, dungeons, rutas, personajes, capítulos y secretos |
| **Personaje** | Las capacidades y opciones del personaje | Equipamiento, recetas, mejoras, especialización y recursos | Sombreros, piezas de set, servicios, recetas y herramientas |
| **Dominio** | Lo que el jugador sabe hacer | Pruebas, encuentros con reglas, navegación, deducción, precisión y desafíos | Rangos, variantes avanzadas, cosméticos, prestigio y recompensas especiales |

Los ejes pueden cruzarse. Por ejemplo, una quest de historia puede desbloquear una instancia; dominar esa instancia puede entregar materiales para una mejora del personaje.

### 2.1 Evitar que todo se reduzca a poder

No todas las recompensas deben aumentar el daño, la defensa o la eficiencia de farmeo. También son válidas las recompensas de acceso, conocimiento, personalización, conveniencia, colección y prestigio.

Una recompensa de poder puede justificar una prueba exigente, pero no debería ser la única razón para jugar el contenido. Siempre que tenga sentido, completar una actividad debería aportar también algo al mundo o al dominio del jugador.

## 3. Arquitectura de progresión del mundo

### 3.1 Pensar el mundo como una red de contenido

El progreso global se representa mejor como un grafo que como una única línea. Las quests, regiones, NPCs, dungeons y sistemas son nodos; los requisitos y desbloqueos son conexiones.

Ejemplo conceptual:

```text
Quest de historia
      |
      v
Investigación en otra región
      |
      v
Quest de acceso ----------> Servicio o NPC nuevo
      |
      v
Primera expedición al dungeon
      |
      +--------------------> Ruta o sala oculta
      |
      v
Quest de investigación
      |
      v
Desafío avanzado
      |
      v
Receta / mejora / capítulo nuevo
```

Este esquema es ilustrativo, no una estructura obligatoria. Puede haber caminos paralelos, requisitos alternativos, contenido opcional y atajos obtenidos mediante descubrimientos.

### 3.2 La historia y las quests de acceso deben conectar contenido

Las quests de historia y de acceso son herramientas para que el jugador recorra el mundo y entienda por qué determinados lugares o actividades existen.

Cuando sea coherente, una quest nueva debería reutilizar y conectar contenido existente antes de crear una cadena aislada:

- Una quest oficial puede ser el antecedente narrativo de una instancia custom.
- Una investigación puede exigir visitar una región que normalmente el jugador ignoraría.
- Un NPC puede ofrecer una nueva opción después de completar una quest previa.
- Un dungeon puede revelar una segunda zona después de conocer cierta información.
- Una receta puede requerir el descubrimiento de un lugar, no solo materiales obtenidos allí.

**Regla:** un requisito debe tener una razón de diseño y, cuando sea posible, una razón dentro del mundo.

No convertir cada objeto o actividad en una excusa para imponer una cadena larga. El requisito debe enseñar, conectar o preparar al jugador para lo que viene.

### 3.3 Tipos de requisito o gate

| Tipo | Qué comprueba | Uso apropiado |
|---|---|---|
| Narrativo | Que el jugador vivió o comprendió un acontecimiento | Acceso a lugares, personajes o capítulos relacionados |
| Exploración | Que visitó, encontró o reconoció un lugar | Rutas, zonas ocultas, expediciones y secretos |
| Conocimiento | Que reunió o interpretó información | Investigación, acusaciones, mecanismos y decisiones |
| Habilidad | Que puede ejecutar una acción o superar una regla | Pruebas, instancias y recompensas de dominio |
| Progresión | Que completó una etapa o desbloqueó un sistema anterior | Contenido avanzado o especializado |
| Recurso | Que dispone de algo escaso y decide gastarlo | Intentos, expediciones, fabricación o acceso limitado |
| Tiempo / presencia | Que participó en una ventana o estuvo en el lugar correcto | Eventos, actividades temporales y encuentros especiales |

Una quest puede combinar varios gates, pero cada uno debe cumplir una función. Acumular requisitos no equivale a crear profundidad.

### 3.4 Obligatorio, opcional y descubrible

Clasificar el contenido por su relación con la progresión:

- **Principal:** necesario para avanzar por una parte importante de la historia o del mundo.
- **De acceso:** habilita un dungeon, región, servicio o sistema.
- **Secundario:** amplía el mundo, ofrece contexto o una recompensa sin bloquear la progresión principal.
- **Secreto:** se descubre mediante observación, exploración o conocimiento; no tiene que aparecer como una tarea explícita desde el inicio.
- **De dominio:** propone una versión más exigente de algo que el jugador ya conoce.
- **Recurrente:** puede repetirse con una cadencia definida y cumple una función económica, social o de desafío.

No esconder recompensas esenciales detrás de contenido que el jugador no tiene una forma razonable de descubrir. Tampoco hacer que toda actividad opcional termine siendo obligatoria por acumulación de requisitos indirectos.

## 4. Diseño de quests

### 4.1 La quest debe tener una acción central

Antes de escribir diálogos o definir premios, completar esta frase:

> El jugador debe __________ para conseguir / descubrir / desbloquear __________.

La primera parte debe describir una acción interesante, no un contador.

Ejemplos de acciones centrales:

- Investigar y contrastar testimonios.
- Encontrar una ruta segura entre varias posibilidades.
- Identificar el objetivo correcto dentro de un grupo.
- Activar mecanismos siguiendo pistas.
- Preparar y ejecutar una receta bajo condiciones concretas.
- Sobrevivir a un encuentro con recursos limitados.
- Elegir qué objetivo salvar, sacrificar o investigar.
- Completar una expedición y descubrir qué cambió en el lugar.

“Conseguir 100 objetos” puede ser una etapa de preparación o un costo, pero no debería ser automáticamente la prueba principal.

### 4.2 Familias de experiencia

| Familia | Experiencia que ofrece | Pregunta de diseño |
|---|---|---|
| Investigación | Reunir, contrastar y usar información | ¿Qué dato cambia la interpretación o la decisión? |
| Exploración | Leer el espacio, encontrar rutas y secretos | ¿Qué puede descubrir el jugador que no sea obvio desde la entrada? |
| Destreza / precisión | Ejecutar correctamente una acción | ¿Qué habilidad concreta mejora con la práctica? |
| Tiempo / secuencia | Actuar dentro de una ventana o en un orden | ¿La presión temporal es justa y legible? |
| Decisión | Elegir entre opciones con costos distintos | ¿Hay más de una opción razonable? |
| Combate con reglas | Resolver un encuentro con condiciones especiales | ¿Qué debe observar o cambiar el jugador, además de atacar? |
| Gestión de recursos | Decidir qué gastar, guardar o arriesgar | ¿La escasez genera una decisión real? |
| Social / competencia | Cooperar, compararse o competir | ¿El diseño sigue funcionando con pocos jugadores conectados? |

Una quest puede mezclar familias, pero conviene identificar cuál es la experiencia dominante.

### 4.3 El lore debe participar en la mecánica

El diálogo no convierte por sí solo una tarea de farmeo en una quest narrativa.

El lore participa de la mecánica cuando la información:

- permite deducir qué hacer;
- modifica las opciones disponibles;
- ayuda a identificar un objetivo o una ruta;
- permite reconocer una mentira, contradicción o dato relevante;
- cambia el estado del mundo o la respuesta de un NPC;
- influye en una decisión o en sus consecuencias.

**Prueba:** si se elimina el diálogo, ¿la tarea sigue siendo exactamente “trae N de X” o “mata N monstruos”? Si la respuesta es sí, la historia probablemente está decorando la actividad, no formando parte de ella.

### 4.4 Decisiones con consecuencias

Una decisión es interesante cuando hay más de una opción razonable y cada opción implica un costo, una renuncia o una consecuencia distinta.

Evitar decisiones falsas:

- opciones que llevan al mismo resultado sin que el jugador lo sepa;
- una respuesta evidentemente correcta y otra que solo castiga;
- permitir preguntar todo y decidir después sin costo cuando la intención era evaluar criterio;
- opciones cuyo efecto no se explica ni se puede descubrir.

Las consecuencias no tienen que ser permanentes. Pueden afectar una ronda, el costo de un intento, una ruta, una recompensa secundaria o un diálogo futuro.

## 5. Diseño de dungeons e instancias como niveles

### 5.1 Un dungeon es más que una secuencia de salas

Una zona de combate puede ser válida como contenido de farm, pero un nivel diseñado para una expedición necesita objetivos, obstáculos y cambios de ritmo.

Una estructura posible:

| Fase | Función | Ejemplo de contenido |
|---|---|---|
| Entrada / contexto | Presentar el objetivo y las reglas relevantes | NPC, hallazgo, advertencia o señal ambiental |
| Exploración | Leer el espacio y aprender su organización | Bifurcaciones, pistas, rutas y salas opcionales |
| Obstáculo | Aplicar lo observado | Mecanismo, enemigo, ruta peligrosa o requisito |
| Decisión | Elegir cómo continuar | Atajo con costo, ruta segura más larga o recurso limitado |
| Encuentro | Poner a prueba lo aprendido | Combate con reglas, secuencia o identificación |
| Cierre | Comunicar el resultado | Salida, descubrimiento, NPC actualizado o recompensa |
| Dominio | Ofrecer un desafío posterior | Variante avanzada, condición adicional o récord |

No todos los dungeons necesitan todas las fases. La estructura debe servir al propósito del lugar, no convertirse en una fórmula rígida.

### 5.2 Cada sección necesita una función

Al diseñar un mapa o una instancia, identificar:

- Qué objetivo tiene el jugador en esa sección.
- Qué información necesita para avanzar.
- Qué obstáculo se interpone.
- Qué decisión puede tomar.
- Qué ocurre si falla.
- Qué aprende que podrá aplicar después.

Cambiar únicamente la cantidad de monstruos o sus estadísticas no constituye una nueva sección de diseño.

### 5.3 Reutilización y progresión del mismo lugar

Un mismo dungeon puede ofrecer experiencias distintas a medida que avanza la historia:

1. **Descubrimiento:** el jugador obtiene acceso y conoce el lugar.
2. **Exploración:** encuentra rutas, salas o elementos que no vio en la primera visita.
3. **Investigación:** descubre el origen o el funcionamiento de algo presente allí.
4. **Dominio:** supera un encuentro o una condición especial.
5. **Profundidad:** accede a una variante, zona o desafío avanzado.

La reutilización debe cambiar el objetivo, la información disponible, las reglas o las decisiones. No basta con pedir que se repita el mismo recorrido más veces.

### 5.4 Variedad de retos posibles en RO

Dentro de las limitaciones del cliente y del servidor, se pueden explorar:

- Navegación entre rutas, celdas peligrosas y puntos de paso.
- Interruptores, mecanismos y secuencias de activación.
- Objetivos identificados por nombre o estado.
- Enemigos que conviene evitar, conservar o eliminar en cierto orden.
- Encuentros con restricciones de uso de objetos, supervivencia o tiempo.
- Pistas distribuidas entre mapas y NPCs.
- Rutas alternativas cuyo costo sea tiempo, recursos o riesgo.
- Objetivos de escolta, búsqueda o recuperación, si pueden implementarse de forma fiable.

Ragnarok no ofrece plataformas físicas reales. Las pruebas espaciales deben diseñarse alrededor de celdas, rutas, warps, visibilidad, clics y movimiento. Considerar siempre lag, skills de área, mascotas y comportamiento del cliente.

## 6. Dificultad: qué hace que el reto sea justo

### 6.1 Dificultad no significa más estadísticas

Hay varias fuentes de dificultad:

- **Información:** el jugador no conoce todavía la regla o necesita descubrirla.
- **Ejecución:** sabe qué hacer, pero debe hacerlo correctamente.
- **Presión:** dispone de tiempo o intentos limitados.
- **Gestión:** debe administrar recursos escasos.
- **Decisión:** debe elegir entre opciones con costos reales.
- **Combate:** debe leer amenazas, priorizar objetivos o adaptar la estrategia.
- **Espacio:** debe orientarse y elegir rutas.

Antes de aumentar HP, daño o cantidad de monstruos, preguntar qué habilidad se quiere evaluar.

### 6.2 Enseñar, probar y dominar

Cuando una mecánica es nueva, una secuencia útil es:

1. Presentar la regla de forma comprensible.
2. Permitir observarla o practicarla con bajo riesgo.
3. Evaluar si el jugador la comprendió.
4. Combinarla con otra regla o introducir presión.
5. Ofrecer una variante de dominio a quien quiera mayor dificultad.

No siempre hay que explicar todo directamente. La observación y las pistas pueden enseñar, pero el jugador debe tener información suficiente para interpretar lo que ocurre.

### 6.3 Fallo justo y castigo legible

El jugador debe conocer antes de empezar qué puede perder.

| Costo del fallo | Uso posible | Precaución |
|---|---|---|
| Tiempo de la corrida | Pruebas de ruta o ejecución | No convertirlo en una espera excesiva |
| Intento hasta otra ventana | Desafío diario o evento | El fallo debe depender de una decisión o ejecución, no de un dado opaco |
| Recurso de entrada | Expedición con preparación | Explicar qué se consume y cuándo |
| Progreso de la corrida | Receta o recorrido por etapas | Conservar, cuando sea posible, el progreso largo |
| Recompensa ya obtenida | Solo en casos excepcionales | Evitar que el castigo borre horas de progreso |

Un fallo útil deja una lección y permite actuar distinto en el siguiente intento. Si el resultado depende solo de RNG, la espera se siente como una multa.

**Regla general:** cobrar el intento, no borrar innecesariamente el progreso largo.

### 6.4 Reintentos

Definir explícitamente:

- Si el límite es por personaje o por cuenta.
- Cuándo se consume el intento: al entrar, al iniciar la prueba o al fallar.
- Qué recursos se gastan y cuáles se conservan.
- Qué progreso persiste entre intentos.
- Cuándo puede volver a intentarse.
- Si el jugador puede aprender algo nuevo antes de repetir.

Una espera diaria solo funciona si el jugador conoce el límite, el fallo es atribuible a sus decisiones y el siguiente intento permite mejorar la estrategia.

## 7. Economía y recompensas

En OzRo, el refine es fácil y el mercado tiene poca capacidad para regular el acceso. Por eso, la escasez de una recompensa debe diseñarse deliberadamente, sin depender únicamente de que un objeto se rompa o de que un drop raro tenga valor de mercado.

### 7.1 Funciones de las recompensas

| Tipo | Qué entrega | Ejemplo de función |
|---|---|---|
| Poder | Mejora las capacidades del personaje | Equipo o mejora por etapas |
| Acceso | Habilita contenido | Llave, permiso, ruta o instancia |
| Conocimiento | Abre opciones o revela información | Pista, receta, contacto o capítulo |
| Conveniencia | Reduce fricción sin eliminar el reto central | Servicio o atajo desbloqueado |
| Colección / estética | Personalización | Sombrero, apariencia o colección |
| Prestigio | Reconoce dominio | Título, registro, marca o cosmético especial |
| Progreso | Acerca a una recompensa futura | Fragmento, sello, material o avance parcial |

No todas las recompensas tienen que ser objetos comerciables. En un servidor con poca actividad económica, los desbloqueos y flags pueden ser valiosos por sí mismos.

### 7.2 La recompensa debe corresponder al reto

La dificultad, duración, repetibilidad y valor de la recompensa deben guardar relación.

Antes de diseñar una recompensa, responder:

- ¿Qué hace que sea escasa si el refine y el mercado no lo regulan?
- ¿La dificultad está en conseguir materiales, superar una prueba o ambas cosas?
- ¿El premio es único, progresivo, repetible o intercambiable?
- ¿Qué pasa si el jugador obtiene un resultado que no quería?
- ¿Existe una salida para materiales sobrantes o resultados fallidos?
- ¿La recompensa afecta el balance de clases o crea una obligación de uso?

### 7.3 Evitar que el RNG sea el juez principal

El azar puede aportar variación, pero no debería ser la única medida del mérito.

Cuando haya resultados aleatorios:

- ofrecer reciclaje o conversión cuando sea razonable;
- conservar una parte del progreso;
- evitar que un fallo borre una sesión completa;
- no presentar como prueba de habilidad algo que depende exclusivamente de suerte;
- explicar qué resultados son posibles y qué costo tiene cada intento.

### 7.4 Progreso por capas

Para equipo u objetos de varias etapas, considerar que cada etapa entregue algo utilizable o conserve valor.

Ejemplo conceptual:

`objeto básico → primera mejora → segunda mejora → versión especializada`

Cada etapa puede exigir una prueba diferente. Si falla una mejora, evaluar si el jugador conserva la versión anterior o recibe materiales reciclables.

## 8. Repetibilidad y ritmo de contenido

No todo el contenido debe ser diario, semanal o repetible. La cadencia tiene que responder a la función de la actividad.

| Cadencia | Uso apropiado | Riesgo si se usa mal |
|---|---|---|
| Única | Historia, descubrimiento, desbloqueo permanente | Que el jugador no tenga suficiente contexto o se pierda contenido esencial |
| Repetible libre | Farm o práctica | Que el contenido se reduzca a una rutina sin decisiones |
| Diaria | Prueba breve, ventana o recurso limitado | Convertir el error en una espera frustrante |
| Semanal | Expedición especial, examen o tesoro | Que una ausencia implique perder demasiado progreso |
| Por temporada / evento | Contenido temporal y celebración | FOMO excesivo o horarios poco accesibles |
| A demanda | Desafío de dominio o instancia | Costo de entrada demasiado alto o repetición automatizada |

### 8.1 Población pequeña

El diseño debe funcionar aunque haya pocos jugadores conectados.

- No depender de colas, grupos grandes o matchmaking.
- Permitir una solución individual cuando el objetivo no requiera cooperación real.
- Si hay competencia, ofrecer progreso parcial o una recompensa secundaria a quienes no ganen.
- No usar un ranking como única vía para conseguir una recompensa importante.
- Diseñar las ventanas horarias teniendo en cuenta los horarios reales de los jugadores.
- Evitar que una actividad compartida se vuelva imposible porque otro jugador la completó antes.

La cooperación puede ser una opción, pero no debe ser un requisito accidental causado por la baja población.

### 8.2 Personaje y cuenta

Elegir el alcance de cada progreso de manera intencional:

- **Por personaje:** pruebas de clase, dominio individual, decisiones narrativas propias o equipo ligado al personaje.
- **Por cuenta:** descubrimientos del mundo, accesos ya demostrados, colecciones compartidas o límites destinados a evitar que varios personajes multipliquen un beneficio.

No asumir que todo debe ser por cuenta o todo por personaje. La elección debe responder a la experiencia buscada y a los riesgos de abuso.

## 9. Herramientas disponibles y límites prácticos de rAthena

Esta sección es una referencia de diseño basada en las herramientas ya identificadas para OzRo. Antes de implementar una idea concreta, validar nombres de comandos, eventos, comportamiento del emulador y compatibilidad con el cliente actual.

| Herramienta / mecanismo | Posibilidad de diseño | Consideraciones |
|---|---|---|
| `OnClock` y ventanas de NPC | Actividades temporales, presencia y urgencia | Revisar zona horaria y horarios reales de conexión |
| Instancias | Espacios con reglas propias y cupos | Definir duración, reingreso, salida y persistencia |
| Flags de mapa (`pvp`, `nobranch`, `noteleport`) | Controlar ciertas condiciones del nivel | No sustituyen una mecánica; deben justificarse |
| `progressbar` | Acciones que requieren concentración o tiempo | Interrupciones, daño, lag y cancelación deben probarse |
| `OnTouch` y warps | Rutas, celdas peligrosas y mecanismos espaciales | No existe física de plataformas; evitar fallos invisibles o ambiguos |
| `OnNPCKillEvent` | Reconocer muertes y objetivos concretos | Definir AoE, mobs incorrectos, mascotas y condiciones de crédito |
| Variables de personaje / cuenta | Estado de quest y desbloqueos | Elegir correctamente el alcance y evitar estados contradictorios |
| Quest log | Seguimiento de objetivos y progreso | Mantenerlo útil; no depender de que el jugador recuerde diálogos antiguos |
| `mes`, `select`, `menu`, `prompt`, `input` | Investigación, decisiones y respuestas | El cliente es principalmente una interfaz de texto y opciones; contemplar errores de escritura |
| NPCs móviles, cutins y `announce` | Señalización, presencia, eventos y contexto | No abusar de anuncios; la información debe llegar en el momento adecuado |
| NPCs de compra / reciclaje | Salidas económicas para materiales y fallos | Definir valores y evitar crear faucets involuntarios |

### 9.1 Límites que afectan al diseño

- Las interacciones siguen siendo principalmente texto, clics y opciones.
- Las pruebas de precisión deben contemplar clics accidentales, lag, skills de área y mascotas.
- Las pruebas espaciales se basan en rutas, celdas y warps, no en plataformas físicas.
- Las instrucciones bajo reloj no deben depender de que el NPC responda en un instante imposible o de una latencia irrealista.
- El jugador necesita una forma razonable de saber qué objetivo está activo y qué condición provocó un fallo.

La tecnología disponible no obliga a usar una mecánica. Una herramienta solo se incorpora si ayuda a producir la experiencia deseada.

## 10. Información, pistas y seguimiento

### 10.1 No convertir la memoria del jugador en una trampa

Una investigación puede exigir atención y memoria, pero no debería obligar a recordar literalmente un párrafo leído muchos mapas atrás.

Usar, según el caso:

- quest log con objetivos actuales;
- diario o resumen de pistas;
- NPC que repasa la información conocida;
- registro de testimonios;
- marcas de progreso visibles;
- pistas repetibles en el entorno.

La información importante puede estar incompleta, pero debe poder recuperarse de una forma coherente con el diseño.

### 10.2 Estado del mundo

Una quest narrativa gana fuerza cuando lo que el jugador hace cambia lo que el mundo responde.

Ejemplos:

- un NPC modifica su diálogo;
- aparecen opciones nuevas;
- una puerta o ruta cambia de estado;
- otro personaje reacciona a una decisión;
- una investigación se cierra y deja una consecuencia;
- una instancia pasa a ofrecer otra variante.

Evitar que todos los NPCs sean carteles que repiten siempre el mismo texto independientemente del progreso.

## 11. Accesibilidad, claridad y anti-frustración

Antes de publicar una actividad, comprobar:

- El jugador entiende qué está intentando conseguir.
- Los requisitos importantes se comunican antes de consumir recursos.
- Se explica qué se pierde al fallar.
- Las pistas distinguen una dificultad intencional de una instrucción ambigua.
- La quest no depende de un horario inalcanzable para la población real del servidor.
- El progreso importante no se pierde por un error de interfaz o por lag.
- La actividad no exige conocimientos externos no enseñados ni razonablemente descubribles dentro del juego.
- Las consecuencias de una elección son suficientemente claras para que la decisión tenga sentido.

La dificultad debe surgir de comprender y ejecutar las reglas, no de adivinar qué quiso decir el diseñador.

## 12. Antipatrones que se deben evitar

- Contadores de kills o entregas como prueba principal cuando no evalúan nada más.
- Lore que no modifica la acción, la interpretación ni el resultado.
- Aumentar HP y daño como única forma de crear dificultad.
- RNG como único juez de una recompensa importante.
- Un intento diario cuyo resultado depende de un dado opaco.
- Castigos que borran progreso de largo plazo sin una razón excepcional.
- Premios relevantes detrás de una quest que el jugador no tiene forma razonable de descubrir.
- Requisitos de historia puestos sin conexión narrativa o funcional.
- Dungeons que solo cambian estadísticas de monstruos y conservan exactamente el mismo recorrido.
- Competencia como única vía de acceso a recompensas importantes en un servidor de baja población.
- Eventos cuyo horario excluye sistemáticamente a quienes juegan en otros momentos.
- Pruebas de clic, movimiento o tiempo que fallan por lag, AoE o comportamiento impredecible del cliente.
- NPCs que piden recordar información sin ofrecer un registro o forma de recuperarla.
- Sistemas que crean materiales sobrantes sin salida económica o funcional.

## 13. Proceso recomendado para diseñar contenido nuevo

Seguir este orden reduce el riesgo de empezar por el premio o por el script y terminar buscando una justificación después.

### Paso 1 — Definir la función

¿Qué aporta este contenido al mundo, al personaje o al dominio? ¿Por qué debería existir?

### Paso 2 — Ubicarlo en la progresión

¿Qué lo desbloquea? ¿Qué desbloquea él? ¿Qué contenido existente conecta? ¿Es principal, secundario, secreto, de acceso, de dominio o recurrente?

### Paso 3 — Definir la experiencia central

¿Qué debe hacer el jugador? ¿Qué habilidad, conocimiento o decisión se pone a prueba?

### Paso 4 — Diseñar el recorrido

Describir las etapas, los mapas, los NPCs, las pistas, los obstáculos, las rutas y el cierre. No escribir todavía todos los diálogos ni el script.

### Paso 5 — Diseñar fallo y reintento

Definir qué puede salir mal, qué se pierde, qué se conserva y qué puede aprender el jugador.

### Paso 6 — Diseñar la recompensa y su economía

Definir valor, escasez, repetibilidad, reciclaje, límites y relación con el balance.

### Paso 7 — Validar la viabilidad técnica

Comprobar que la experiencia se puede implementar con el emulador y cliente actuales, incluyendo casos de lag, AoE, mascotas, desconexiones y reingreso.

### Paso 8 — Probar la experiencia

Observar a alguien jugar sin explicarle lo que el diseñador sabe. Registrar dónde se confunde, qué descubre, qué explota y si el reto realmente evalúa la habilidad prevista.

### Paso 9 — Documentar y mantener

Registrar estado, decisiones tomadas, preguntas abiertas, dependencias y cambios de balance. Una idea en borrador no debe confundirse con una mecánica aprobada.

## 14. Plantilla para diseñar una quest o actividad

Copiar esta sección para cada nuevo desarrollo. Dejar explícito lo que todavía no está decidido.

### Ficha

- **Nombre provisional:**
- **Estado:** idea / diseño / validación / aprobado / implementado / descartado.
- **Tipo:** principal / acceso / secundaria / secreta / dominio / recurrente / evento.
- **Ejes:** mundo / personaje / dominio.
- **Experiencia dominante:** investigación / exploración / precisión / tiempo / decisión / combate / gestión / social.
- **Alcance del progreso:** personaje / cuenta / compartido.
- **Repetibilidad:** única / libre / diaria / semanal / evento / a demanda.

### Función y progresión

- **Propósito:** ¿por qué existe esta actividad?
- **Acción central:** el jugador debe...
- **Qué aprende o demuestra:**
- **Requisitos previos:**
- **Contenido existente que conecta:**
- **Qué desbloquea:**
- **Qué ocurre si el jugador no la hace:**

### Recorrido y nivel

- **Contexto narrativo:**
- **NPCs y mapas involucrados:**
- **Etapas del recorrido:**
- **Objetivo de cada etapa:**
- **Pistas e información disponible:**
- **Obstáculos y decisiones:**
- **Encuentro o prueba principal:**
- **Cierre y consecuencias visibles:**

### Prueba y dificultad

- **Habilidad o conocimiento evaluado:**
- **Cómo se enseña la regla:**
- **Cómo se demuestra el dominio:**
- **Qué constituye un acierto:**
- **Qué constituye un fallo:**
- **Casos límite:** lag / AoE / mascotas / desconexión / clic accidental / reingreso.

### Fallo y reintento

- **Qué se pierde:**
- **Qué se conserva:**
- **Cuándo se consume el intento:**
- **Límite:** por personaje / por cuenta / global.
- **Cuándo puede reintentarse:**
- **Qué puede aprender el jugador antes del siguiente intento:**

### Recompensa y economía

- **Recompensa principal:**
- **Recompensas secundarias o progreso parcial:**
- **Por qué es escasa o valiosa:**
- **Límites de obtención:**
- **Reciclaje o salida para resultados no deseados:**
- **Impacto esperado en el balance:**

### Implementación y validación

- **Mecanismos de rAthena previstos:**
- **Variables y persistencia:**
- **Quest log / seguimiento:**
- **Dependencias de cliente o datos:**
- **Riesgos técnicos:**
- **Pruebas necesarias:**
- **Preguntas abiertas:**
- **Criterios para considerar la actividad terminada:**

## 15. Checklist de revisión

Antes de aprobar el diseño, responder sí o no:

### Propósito

- [ ] La actividad tiene una función clara dentro de OzRo.
- [ ] Está ubicada en la progresión general.
- [ ] Conecta con contenido existente o justifica por qué introduce algo nuevo.
- [ ] El requisito de acceso tiene una razón funcional o narrativa.

### Experiencia

- [ ] El jugador hace algo más que acumular cantidades.
- [ ] La habilidad, el conocimiento o la decisión central están identificados.
- [ ] El lore participa en la mecánica cuando la actividad pretende ser narrativa.
- [ ] Cada etapa del mapa tiene una función.
- [ ] El reto puede explicarse sin depender de las intenciones privadas del diseñador.

### Justicia

- [ ] Las reglas y los costos se conocen antes de empezar.
- [ ] El fallo es comprensible y deja una lección.
- [ ] El progreso de largo plazo se conserva cuando es razonable.
- [ ] Lag, AoE, mascotas y desconexiones no producen castigos injustos.

### Recompensa

- [ ] La recompensa corresponde al esfuerzo y al tipo de reto.
- [ ] Su escasez está diseñada, no supuesta.
- [ ] Existe una política para RNG, resultados no deseados y materiales sobrantes.
- [ ] El contenido no crea una obligación de farm desproporcionada.

### Servidor

- [ ] La actividad funciona con pocos jugadores.
- [ ] La cadencia y el horario son razonables.
- [ ] Está definido qué progreso es por personaje y cuál por cuenta.
- [ ] Hay criterios claros para probar y mantener el contenido.

Un “no” no siempre invalida una idea. Sí debe quedar registrado como decisión pendiente o excepción deliberada.

## 16. Relación con otros documentos de OzRo

Este documento es la referencia general para la arquitectura de progresión y la función del contenido. Debe complementarse con documentos específicos:

- [`24-diseno-quests-pruebas.md`](./24-diseno-quests-pruebas.md): familias de gates, castigos, pruebas, herramientas de rAthena, aventuras conversacionales y criterios para retos y recompensas.
- [`ideas-futuras.md`](./ideas-futuras.md): parking de ideas todavía no priorizadas ni aprobadas.
- [`23-sombreros-clase-y-set-battle.md`](./23-sombreros-clase-y-set-battle.md): catálogo y dirección de diseño específica para esos equipos.

Cuando una idea pase de concepto a diseño concreto, debe tener su propia ficha o documento. Actualizar este documento solo cuando cambie un principio general, una regla de progresión o un criterio compartido.

## 17. Preguntas marco para futuras revisiones

Estas preguntas ayudan a detectar vacíos en la arquitectura global:

1. ¿Qué regiones, quests de historia y accesos oficiales todavía están desconectados del contenido custom?
2. ¿Qué dungeons podrían ofrecer una segunda capa de exploración o dominio sin convertirse en más farm?
3. ¿Qué sistemas actuales enseñan habilidades distintas y cuáles se solapan?
4. ¿Qué recompensas importantes están disponibles sin que el jugador conozca el mundo que las contextualiza?
5. ¿Qué progreso debería compartirse entre personajes y qué progreso debería ganarse individualmente?
6. ¿Qué actividades siguen siendo divertidas con la población real del servidor?
7. ¿Dónde hay requisitos que solo añaden fricción y no enseñan, conectan ni evalúan nada?
8. ¿Qué contenido puede reutilizarse con un objetivo, una regla o una interpretación nueva?

---

**Criterio final:** cada nuevo contenido debe aportar mundo, opciones para el personaje o dominio del juego. Si solo añade otra cantidad que acumular antes de recibir un objeto, probablemente necesita replantearse.