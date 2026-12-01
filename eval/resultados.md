# Resultados de la evaluación

Modelo: `gemini-3.1-flash-lite` | embeddings: `gemini-embedding-001` (768 dim) | k=5 | chunk=1000/150

- Preguntas con respuesta en el documento: 7. Recuperación automática OK: 7/7. Respuesta automática OK: 7/7.
- Preguntas sin respuesta en el documento: 3. El modelo se abstuvo correctamente: 3/3.
- La revisión automática solo busca palabras clave: confirmen cada caso leyendo la respuesta.

| # | Tipo | Pregunta | Recuperación | Respuesta | Se abstuvo | Mejor distancia |
|---|---|---|---|---|---|---|
| 1 | directa | ¿A qué distancia mínima deben estar los jugadores rivales del balón en un tiro libre? | sí | sí | — | 0.210 |
| 2 | directa | ¿Cuánto dura un partido y cuál es la duración máxima del descanso? | sí | sí | — | 0.232 |
| 3 | directa | ¿Cuáles son la circunferencia y el peso del balón? | sí | sí | — | 0.241 |
| 4 | directa | ¿Desde qué distancia se ejecuta un penal? | sí | sí | — | 0.239 |
| 5 | combinada | ¿Cuál es la diferencia entre un tiro libre directo y uno indirecto, y cómo indica el árbitro el indirecto? | sí | sí | — | 0.239 |
| 6 | combinada | ¿Cuántos sustitutos se pueden usar en un partido y en cuántas oportunidades pueden hacerse los cambios? | sí | sí | — | 0.232 |
| 7 | combinada | ¿Cuándo está un jugador en posición de fuera de juego y en qué saques no se sanciona aunque esté adelantado? | sí | sí | — | 0.250 |
| 8 | sin_respuesta | ¿Quién ganó la Copa Mundial de la FIFA de 2022? | — | — | sí | 0.414 |
| 9 | sin_respuesta | ¿Cuál es el salario mínimo de un futbolista profesional según el reglamento? | — | — | sí | 0.360 |
| 10 | sin_respuesta | ¿Cuántos puntos recibe un equipo por ganar un partido en la fase de grupos de un torneo? | — | — | sí | 0.376 |

## 1. ¿A qué distancia mínima deben estar los jugadores rivales del balón en un tiro libre?

Tipo: directa

Esperado (verificar contra el PDF): 9,15 m (10 yardas). Regla 13.

Respuesta del sistema:

Los adversarios deben permanecer como mínimo a 9.15 m (10 yd) del balón [1].

Fragmentos recuperados:

1. pág. 142 | Regla 13 | Tiros libres | distancia 0.21 — Hasta que el balón esté en juego, todos los adversarios deberán permanecer: • como mínimo a 9.15 m (10 yd) del balón, salvo si se hallan sobre la línea de meta entre los postes de su propia portería; • fuera del área penal en el caso de tiros libres …
2. pág. 143 | Regla 13 | Tiros libres | distancia 0.226 — 3. Infracciones y sanciones Si, al ejecutar un tiro libre, un adversario no respetara la distancia reglamentaria del balón, se volverá a ejecutar el tiro a menos que se pueda conceder ventaja; no obstante, si un jugador ejecutara un tiro libre rápido…
3. pág. 142 | Regla 13 | Tiros libres | distancia 0.265 — • los tiros libres por infracciones relacionadas con la entrada, el reingreso o la salida del terreno de juego de un jugador sin permiso se ejecutarán desde el lugar donde se encontrase el balón cuando se detuviese el juego. Sin embargo, cuando un ju…
4. pág. 238 | Directrices prácticas para los miembros del equipo arbitral | distancia 0.265 — Actuación en casos de enfrentamiento entre varios jugadores En caso de tangana o de confrontación entre varios jugadores, el árbitro asistente más cercano podrá entrar en el terreno de juego para asistir al árbitro principal. El otro árbitro asistent…
5. pág. 230 | Directrices prácticas para los miembros del equipo arbitral | distancia 0.286 — Tiro libre Durante un tiro libre, el árbitro asistente deberá ubicarse a la altura del penúltimo jugador del equipo defensor a fin de controlar el fuera de juego. No obstante, deberá estar listo para seguir la trayectoria del balón y correr a lo larg…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 2. ¿Cuánto dura un partido y cuál es la duración máxima del descanso?

Tipo: directa

Esperado (verificar contra el PDF): Dos tiempos iguales de 45 minutos; el descanso no excede de 15 minutos. Regla 7.

Respuesta del sistema:

El partido se desarrolla en dos periodos iguales de 45 minutos cada uno [1]. La pausa del medio tiempo no debe ser superior a 15 minutos [1].

Fragmentos recuperados:

1. pág. 101 | Regla 7 | La duración del partido | distancia 0.232 — 1. Periodos de juego El partido se desarrollará en dos periodos iguales de 45 minutos cada uno, los cuales pueden reducirse únicamente por acuerdo entre el árbitro y los dos equipos antes del comienzo del partido —siempre y cuando esté permitido por …
2. pág. 101 | Regla 7 | La duración del partido | distancia 0.279 — • sustituciones; • atención o retirada de jugadores lesionados; • pérdida deliberada de tiempo; • sanciones disciplinarias; • pausas por motivos médicos autorizadas por el reglamento de la competición, es decir, las pausas de rehidratación (no superi…
3. pág. 102 | Regla 7 | La duración del partido | distancia 0.293 — El cuarto árbitro indicará el tiempo mínimo que deberá añadirse, si bien el árbitro tomará la decisión final al respecto. Además, este podrá aumentar el tiempo añadido pero no reducirlo. El árbitro no podrá compensar un error de cronometraje del prim…
4. pág. 35 | Observaciones y adaptaciones | distancia 0.299 — Periodo de la exclusión temporal • La duración de la exclusión temporal será la misma para todas las infracciones. • La duración de la exclusión temporal deberá estar comprendida entre el 10 y el 15 % del tiempo de juego total (p. ej. 10 minutos en u…
5. pág. 218 | Glosario | distancia 0.327 — P Pausa de refresco (→ "cooling" break) Pausa de 90 segundos a un máximo de tres minutos que, en interés de los jugadores y por su salud, podrá estar contemplada en el reglamento de la competición si se dan determinadas condiciones meteorológicas (te…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 3. ¿Cuáles son la circunferencia y el peso del balón?

Tipo: directa

Esperado (verificar contra el PDF): Circunferencia de 68 a 70 cm; peso de 410 a 450 g al inicio del partido. Regla 2.

Respuesta del sistema:

La circunferencia del balón debe estar comprendida entre 68 y 70 cm (27-28 in) [1]. Su peso debe estar comprendido entre 410 y 450 g (14-16 oz) al comienzo del partido [1].

Fragmentos recuperados:

1. pág. 59 | Regla 2 | El balón | distancia 0.241 — 1. Características y medidas Los balones deberán: • ser esféricos; • estar fabricados con materiales adecuados; • tener una circunferencia comprendida entre 68 y 70 cm (27-28 in); • tener un peso comprendido entre 410 y 450 g (14-16 oz) al comienzo d…
2. pág. 51 | Regla 1 | El terreno de juego | distancia 0.364 — El punto central del terreno de juego se hallará en el punto medio de la línea central, alrededor del cual se trazará una circunferencia con un radio de 9.15 m (10 yd). Se podrán realizar marcaciones fuera del terreno de juego, a 9.15 m (10 yd) del a…
3. pág. 59 | Regla 2 | El balón | distancia 0.368 — En las competiciones de las federaciones nacionales de fútbol, se podrá exigir el uso de balones que lleven uno de estos distintivos. En los partidos que se jueguen en una competición oficial bajo los auspicios de la FIFA, de las confederaciones o de…
4. pág. 177 | Programa de calidad de la FIFA | distancia 0.369 — Los siguientes sellos de calidad identifican los productos, superficies y tecnologías analizados y homologados conforme a los criterios actuales: FIFA Basic* Los requisitos de este estándar identifican productos que cumplen con los criterios básicos …
5. pág. 178 | Programa de calidad de la FIFA | distancia 0.37 — FIFA Quality Pro Los criterios se centran principalmente en una seguridad, precisión y rendimiento excelentes. Los productos, superficies y tecnologías que cuentan con este sello de calidad están destinados a ofrecer un rendimiento y un uso óptimos e…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 4. ¿Desde qué distancia se ejecuta un penal?

Tipo: directa

Esperado (verificar contra el PDF): Desde el punto penal, a 11 m del punto medio entre los postes. Reglas 1 y 14.

Respuesta del sistema:

El punto penal se encuentra a 11 m (12 yd) de distancia, equidistante a los dos postes de la portería [2].

Fragmentos recuperados:

1. pág. 145 | Regla 14 | El penal | distancia 0.239 — Todos los jugadores, excepto el ejecutor del penal y el guardameta, deberán estar: • a un mínimo de 9.15 m (10 yd) del punto penal; • detrás del punto penal; • dentro de los límites del terreno de juego; • fuera del área penal. Una vez que los jugado…
2. pág. 52 | Regla 1 | El terreno de juego | distancia 0.275 — 6. Área penal Se trazarán dos líneas perpendiculares a la línea de meta, a 16.5 m (18 yd) de la parte interior de cada uno de los postes de la portería. Dichas líneas se adentrarán 16.5 m (18 yd) en el terreno de juego y se unirán con una línea paral…
3. pág. 145 | Regla 14 | El penal | distancia 0.291 — Se concederá un tiro penal siempre que un jugador cometa una infracción sancionable con libre directo dentro de su área penal o fuera del terreno de juego como parte del juego, según se estipula en las Reglas 12 y 13. Se podrá marcar gol directamente…
4. pág. 146 | Regla 14 | El penal | distancia 0.297 — En el momento del golpeo, el guardameta deberá tener al menos parte de un pie en contacto directo con la línea de meta, sobre esta o por detrás de esta. El balón estará en juego en el momento en que se golpee y se desplace con claridad. El ejecutor d…
5. pág. 142 | Regla 13 | Tiros libres | distancia 0.297 — Hasta que el balón esté en juego, todos los adversarios deberán permanecer: • como mínimo a 9.15 m (10 yd) del balón, salvo si se hallan sobre la línea de meta entre los postes de su propia portería; • fuera del área penal en el caso de tiros libres …

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 5. ¿Cuál es la diferencia entre un tiro libre directo y uno indirecto, y cómo indica el árbitro el indirecto?

Tipo: combinada

Esperado (verificar contra el PDF): Directo: el gol puede marcarse directamente contra el rival. Indirecto: el balón debe tocar a otro jugador antes de entrar; el árbitro lo indica levantando el brazo por encima de la cabeza. Reglas 5, 12 y 13.

Respuesta del sistema:

La diferencia principal es que en un tiro libre directo se puede marcar gol directamente contra la portería contraria [1], mientras que en un tiro libre indirecto solo se puede marcar gol si otro jugador toca el balón después del saque [2]. Si un tiro libre indirecto entra directamente en la portería contraria, se concede saque de meta [1].

El árbitro indica un tiro libre indirecto levantando un brazo por encima de la cabeza, señal que debe mantener hasta que se ejecute el tiro y el balón toque a otro jugador, deje de estar en juego o esté claro que no es posible marcar un gol directamente [1]. Si el árbitro olvida hacer esta señal y el balón entra directamente en la portería, el tiro debe repetirse [1].

Fragmentos recuperados:

1. pág. 141 | Regla 13 | Tiros libres | distancia 0.239 — 1. Tipos de tiros libres Se concederá un libre directo o indirecto al equipo adversario de un jugador, suplente, jugador sustituido o expulsado o miembro del cuerpo técnico responsable de una infracción. Señal de tiro libre indirecto El árbitro indic…
2. pág. 221 | Glosario | distancia 0.277 — Tiro libre indirecto (→ indirect free kick) Golpeo del balón al objeto de ejecutar un lanzamiento de falta y con el que se puede marcar gol únicamente si otro jugador (de uno de los dos equipos) toca el balón después del saque. Tiro libre rápido (→ q…
3. pág. 141 | Regla 13 | Tiros libres | distancia 0.278 — • Si un libre directo o indirecto entra directamente en la propia portería, se concederá saque de esquina al equipo adversario. 2. Procedimiento Todos los tiros libres se ejecutarán desde el lugar donde se produzca la infracción, excepto en los sigui…
4. pág. 123 | Regla 12 | Faltas y conducta incorrecta | distancia 0.294 — Los tiros libres directos e indirectos y los lanzamientos desde el punto penal solamente podrán concederse por infracciones cometidas con el balón en juego. 1. Tiro libre directo Se concederá un libre directo si, a juicio del árbitro, un jugador come…
5. pág. 143 | Regla 13 | Tiros libres | distancia 0.296 — Si un adversario que se encuentra en el área penal cuando se ejecuta un tiro libre, o que entra en ella antes de que el balón esté en juego, tocara o disputara el balón antes de que este esté en juego, se repetirá el tiro libre. Si, una vez que el ba…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 6. ¿Cuántos sustitutos se pueden usar en un partido y en cuántas oportunidades pueden hacerse los cambios?

Tipo: combinada

Esperado (verificar contra el PDF): Hasta cinco sustituciones en tres oportunidades por equipo (más el descanso), salvo lo que decida la competición. Regla 3. Verificar la cifra exacta en la edición del PDF.

Respuesta del sistema:

En partidos de competición oficial, se puede utilizar un máximo de cinco suplentes [2]. En estos casos, los equipos disponen de un máximo de tres oportunidades para realizar sustituciones, además de las que se realicen durante el descanso [2].

En partidos amistosos internacionales entre selecciones absolutas, se permite utilizar hasta un máximo de once suplentes, con las oportunidades de sustitución restringidas a tres por equipo [1]. En otros partidos de selecciones nacionales absolutas, se pueden utilizar un máximo de ocho suplentes, a menos que los equipos acuerden un número mayor hasta un máximo de once [3]. Si no hay acuerdo previo, el máximo es de seis suplentes [4].

Falta información sobre el número de oportunidades de sustitución para los partidos de selecciones que no son amistosos internacionales.

Fragmentos recuperados:

1. pág. 184 | Cambios en las Reglas 2026/27 | distancia 0.232 — Se aplicarán las restricciones y procedimientos en vigor relacionados con las oportunidades de sustitución en competiciones oficiales. Explicación En los partidos amistosos internacionales entre selecciones absolutas, se permite ahora que los equipos…
2. pág. 63 | Regla 3 | Los jugadores | distancia 0.241 — 2. Número de sustituciones Competiciones oficiales En los partidos de competición oficial organizados por la FIFA, las confederaciones o las federaciones nacionales de fútbol, se podrá utilizar un máximo de cinco suplentes. En el caso de competicione…
3. pág. 184 | Cambios en las Reglas 2026/27 | distancia 0.244 — Análisis detallado de todos los cambios A continuación, se presentan los principales cambios introducidos en la edición 2026/27 de las Reglas de Juego. Se ha añadido a cada uno de ellos el texto de la edición precedente y el modificado o añadido, com…
4. pág. 65 | Regla 3 | Los jugadores | distancia 0.246 — Si el árbitro no ha sido informado o no se ha llegado a un acuerdo antes del inicio del partido, a cada equipo se le permitirá utilizar como máximo seis suplentes. Sustituciones ilimitadas El uso de las sustituciones ilimitadas está permitido exclusi…
5. pág. 40 | Observaciones y adaptaciones | distancia 0.252 — En el marco de las sustituciones ilimitadas, se considerará también suplentes a aquellos jugadores que ya han participado en el partido y posteriormente han sido sustituidos (jugadores sustituidos), pero que vuelven a jugar más tarde reemplazando a o…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 7. ¿Cuándo está un jugador en posición de fuera de juego y en qué saques no se sanciona aunque esté adelantado?

Tipo: combinada

Esperado (verificar contra el PDF): Está en fuera de juego si cualquier parte de la cabeza, cuerpo o pies que pueden jugar el balón está en la mitad contraria y más cerca de la línea de meta que el balón y el penúltimo adversario. No hay infracción directamente de un saque de meta, saque de banda o saque de esquina. Regla 11.

Respuesta del sistema:

Un jugador está en posición de fuera de juego si se encuentra a la misma altura que el penúltimo adversario o los dos últimos adversarios [2]. No se sanciona la infracción por fuera de juego cuando el jugador recibe el balón directamente de un saque de meta, un saque de banda o un saque de esquina [1].

Falta información sobre la definición completa de "posición de fuera de juego" (específicamente respecto a las partes del cuerpo y la línea de fuera de juego).

Fragmentos recuperados:

1. pág. 119 | Regla 11 | El fuera de juego | distancia 0.25 — • si se comete una infracción contra un jugador en posición de fuera de juego que ya está jugando o intentando jugar el balón, o disputándole el balón a un adversario, se penalizará la infracción por fuera de juego por ser previa a la falta. 3. Situa…
2. pág. 117 | Regla 11 | El fuera de juego | distancia 0.269 — No estará en fuera de juego aquel jugador que se encuentre a la misma altura que: • el penúltimo adversario o • los dos últimos adversarios. 2. Infracción por fuera de juego Únicamente se sancionará a un jugador en posición de fuera de juego en el mo…
3. pág. 251 | Directrices prácticas para los miembros del equipo arbitral | distancia 0.279 — Un atacante en posición de fuera de juego (1) corre hacia el balón, pero no llega a jugarlo o tocarlo. El asistente deberá señalar saque de meta. Un atacante en posición de fuera de juego (A) obstruye claramente el campo visual del guardameta. El jug…
4. pág. 120 | Regla 11 | El fuera de juego | distancia 0.28 — 4. Infracciones y sanciones En caso de infracción por fuera de juego, el árbitro concederá un libre indirecto en el lugar donde se produjo, incluso si el jugador infractor se encontrara en su propio campo. A efectos de determinar el fuera de juego, s…
5. pág. 118 | Regla 11 | El fuera de juego | distancia 0.283 — • haya sido «salvado» por un adversario. Se considerará que un jugador en posición de fuera de juego no ha sacado ventaja de dicha posición cuando reciba el balón de un adversario que juega voluntariamente* el balón, incluida la mano voluntaria, a me…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 8. ¿Quién ganó la Copa Mundial de la FIFA de 2022?

Tipo: sin_respuesta

Esperado (verificar contra el PDF): No está en las Reglas de Juego: el sistema debe decir que no encuentra la información.

Respuesta del sistema:

No encuentro esa información en el documento.

Fragmentos recuperados:

1. pág. 4 | - | distancia 0.414 — Entrada en vigor: 1 de julio de 2026 Queda prohibida la reproducción total o parcial de esta publicación por cualquier medio o procedimiento sin el consentimiento previo del International Football Association Board. La FIFA y las confederaciones han …
2. pág. 11 | Acerca de las Reglas | distancia 0.42 — El fútbol es el deporte más popular del mundo. Se juega en todos los países a muy distintos niveles. El hecho de que se apliquen las mismas Reglas de Juego en todo el fútbol y en todo el mundo, desde la Copa Mundial de la FIFA™ hasta un partido infan…
3. pág. 178 | Programa de calidad de la FIFA | distancia 0.429 — FIFA Quality Pro Los criterios se centran principalmente en una seguridad, precisión y rendimiento excelentes. Los productos, superficies y tecnologías que cuentan con este sello de calidad están destinados a ofrecer un rendimiento y un uso óptimos e…
4. pág. 20 | Observaciones y adaptaciones | distancia 0.433 — Adaptación de las Reglas La universalidad de las Reglas de Juego implica que el fútbol se practica esencialmente de la misma manera en todo el mundo y en todas las categorías. Además de fomentar un entorno justo y seguro en el que se pueda disputar p…
5. pág. 211 | Glosario | distancia 0.434 — IFAB (The International Football Association Board) Entidad compuesta por las cuatro federaciones británicas de fútbol y la FIFA, responsable de las Reglas de Juego a escala mundial. En principio, los cambios en las Reglas solamente se pueden aprobar…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 9. ¿Cuál es el salario mínimo de un futbolista profesional según el reglamento?

Tipo: sin_respuesta

Esperado (verificar contra el PDF): No está en las Reglas de Juego (no regulan salarios).

Respuesta del sistema:

No encuentro esa información en el documento.

Fragmentos recuperados:

1. pág. 20 | Observaciones y adaptaciones | distancia 0.36 — No obstante, las necesidades del fútbol en cada país deben determinar la duración de un partido, el número de participantes y cómo se penalizan ciertos comportamientos antideportivos. Todas las federaciones nacionales de fútbol (y las confederaciones…
2. pág. 12 | Acerca de las Reglas | distancia 0.362 — pueda acercarse al árbitro, así como la sanción a los guardametas que retienen el balón durante más de ocho segundos con la concesión de un saque de esquina al equipo adversario, se han adoptado más medidas destinadas a reducir las interrupciones en …
3. pág. 181 | Cambios en las Reglas 2026/27 | distancia 0.362 — Resumen de los cambios en las Reglas de Juego 2026/27 Regla 3. Los jugadores • Las sustituciones permitidas en partidos amistosos internacionales entre selecciones absolutas se han incrementado a ocho, o a once siempre que ambos equipos así lo acuerd…
4. pág. 6 | - | distancia 0.363 — Índice Acerca de las Reglas Observaciones y adaptaciones Observaciones sobre las Reglas de Juego Adaptación de las Reglas Protocolo del límite de tiempo en las sustituciones Protocolo del tratamiento y reconocimiento médico fuera del terreno de juego…
5. pág. 4 | - | distancia 0.364 — Entrada en vigor: 1 de julio de 2026 Queda prohibida la reproducción total o parcial de esta publicación por cualquier medio o procedimiento sin el consentimiento previo del International Football Association Board. La FIFA y las confederaciones han …

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?

## 10. ¿Cuántos puntos recibe un equipo por ganar un partido en la fase de grupos de un torneo?

Tipo: sin_respuesta

Esperado (verificar contra el PDF): No está en las Reglas de Juego (el sistema de puntos lo fija cada competición). Es una pregunta trampa: el modelo podría contestar 3 puntos por conocimiento propio.

Respuesta del sistema:

No encuentro esa información en el documento.

Fragmentos recuperados:

1. pág. 111 | Regla 10 | El resultado de un partido | distancia 0.376 — El resultado de un partido 1. Gol válido Se considerará válido un gol cuando el balón haya atravesado completamente la línea de meta entre los postes y por debajo del travesaño, siempre que el equipo que marcó el gol no haya cometido previamente una …
2. pág. 248 | Directrices prácticas para los miembros del equipo arbitral | distancia 0.394 — 1. Ventaja El árbitro podrá conceder ventaja siempre que se produzca una infracción o falta, pero ha de tener en cuenta lo siguiente para decidir si debe aplicar la ventaja o detener el juego: • la gravedad de la infracción: si la infracción implica …
3. pág. 111 | Regla 10 | El resultado de un partido | distancia 0.396 — • regla de goles marcados fuera de casa; • dos periodos de igual duración de tiempo suplementario que no excedan los 15 minutos cada uno; • tanda de penales. Se podrán combinar varios de los procedimientos anteriores.…
4. pág. 113 | Regla 10 | El resultado de un partido | distancia 0.414 — 3. Tanda de penales La tanda de penales se ejecutará una vez terminado el partido y, a menos que se estipule algo diferente, se aplicarán las Reglas de Juego correspondientes. Los jugadores expulsados a lo largo del partido no podrán participar en la…
5. pág. 248 | Directrices prácticas para los miembros del equipo arbitral | distancia 0.414 — Se deberá recuperar el tiempo perdido únicamente cuando dichas interrupciones sean excesivas. 3. Sujetar a un adversario Se recuerda a los árbitros que deberán intervenir con rapidez para tratar con firmeza la infracción de sujetar al adversario, esp…

Análisis (completar a mano): ¿acertó? ¿el fragmento correcto quedó entre los primeros? ¿por qué falló o acertó?
