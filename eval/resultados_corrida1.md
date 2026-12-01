# Resultados de la evaluación

Modelo: `gemini-3.8-flash` | embeddings: `gemini-embedding-001` (768 dim) | k=5 | chunk=1000/150

- Preguntas con respuesta en el documento: 3. Recuperación automática OK: 3/3. Respuesta automática OK: 3/3.
- Preguntas sin respuesta en el documento: 0. El modelo se abstuvo correctamente: 0/0.
- La revisión automática solo busca palabras clave: confirmen cada caso leyendo la respuesta.

| # | Tipo | Pregunta | Recuperación | Respuesta | Se abstuvo | Mejor distancia |
|---|---|---|---|---|---|---|
| 1 | directa | ¿A qué distancia mínima deben estar los jugadores rivales del balón en un tiro libre? | sí | sí | — | 0.210 |
| 2 | directa | ¿Cuánto dura un partido y cuál es la duración máxima del descanso? | sí | sí | — | 0.232 |
| 3 | directa | ¿Cuáles son la circunferencia y el peso del balón? | ERROR | | | |
| 4 | directa | ¿Desde qué distancia se ejecuta un penal? | ERROR | | | |
| 5 | combinada | ¿Cuál es la diferencia entre un tiro libre directo y uno indirecto, y cómo indica el árbitro el indirecto? | ERROR | | | |
| 6 | combinada | ¿Cuántos sustitutos se pueden usar en un partido y en cuántas oportunidades pueden hacerse los cambios? | ERROR | | | |
| 7 | combinada | ¿Cuándo está un jugador en posición de fuera de juego y en qué saques no se sanciona aunque esté adelantado? | sí | sí | — | 0.250 |
| 8 | sin_respuesta | ¿Quién ganó la Copa Mundial de la FIFA de 2022? | ERROR | | | |
| 9 | sin_respuesta | ¿Cuál es el salario mínimo de un futbolista profesional según el reglamento? | ERROR | | | |
| 10 | sin_respuesta | ¿Cuántos puntos recibe un equipo por ganar un partido en la fase de grupos de un torneo? | ERROR | | | |

## 1. ¿A qué distancia mínima deben estar los jugadores rivales del balón en un tiro libre?

Tipo: directa

Esperado (verificar contra el PDF): 9,15 m (10 yardas). Regla 13.

Respuesta del sistema:

Los adversarios deben permanecer como mínimo a 9.15 m (10 yd) del balón hasta que esté en juego, salvo si se hallan sobre la línea de meta entre los postes de su propia portería [1].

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

Un partido se desarrolla en dos periodos iguales de 45 minutos cada uno, los cuales pueden reducirse únicamente por acuerdo entre el árbitro y los dos equipos antes del comienzo si lo permite el reglamento de la competición [1]. 

La duración máxima de la pausa del descanso de medio tiempo no puede ser superior a 15 minutos [1].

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

ERROR: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}

## 4. ¿Desde qué distancia se ejecuta un penal?

Tipo: directa

Esperado (verificar contra el PDF): Desde el punto penal, a 11 m del punto medio entre los postes. Reglas 1 y 14.

ERROR: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}

## 5. ¿Cuál es la diferencia entre un tiro libre directo y uno indirecto, y cómo indica el árbitro el indirecto?

Tipo: combinada

Esperado (verificar contra el PDF): Directo: el gol puede marcarse directamente contra el rival. Indirecto: el balón debe tocar a otro jugador antes de entrar; el árbitro lo indica levantando el brazo por encima de la cabeza. Reglas 5, 12 y 13.

ERROR: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}

## 6. ¿Cuántos sustitutos se pueden usar en un partido y en cuántas oportunidades pueden hacerse los cambios?

Tipo: combinada

Esperado (verificar contra el PDF): Hasta cinco sustituciones en tres oportunidades por equipo (más el descanso), salvo lo que decida la competición. Regla 3. Verificar la cifra exacta en la edición del PDF.

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 17h35m7.323161959s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.8-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '63307s'}]}}

## 7. ¿Cuándo está un jugador en posición de fuera de juego y en qué saques no se sanciona aunque esté adelantado?

Tipo: combinada

Esperado (verificar contra el PDF): Está en fuera de juego si cualquier parte de la cabeza, cuerpo o pies que pueden jugar el balón está en la mitad contraria y más cerca de la línea de meta que el balón y el penúltimo adversario. No hay infracción directamente de un saque de meta, saque de banda o saque de esquina. Regla 11.

Respuesta del sistema:

No existirá infracción por fuera de juego cuando un jugador reciba el balón que procede directamente de:
* Un saque de meta [1].
* Un saque de banda [1].
* Un saque de esquina [1].

Respecto a cuándo está en posición de fuera de juego, los fragmentos no contienen la definición completa; únicamente especifican que **no** estará en fuera de juego si se encuentra a la misma altura que el penúltimo adversario o los dos últimos adversarios [2]. Falta la información que describe cuándo sí se encuentra en dicha posición.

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

ERROR: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}

## 9. ¿Cuál es el salario mínimo de un futbolista profesional según el reglamento?

Tipo: sin_respuesta

Esperado (verificar contra el PDF): No está en las Reglas de Juego (no regulan salarios).

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 17h24m12.148277119s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'model': 'gemini-3.8-flash', 'location': 'global'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '62652s'}]}}

## 10. ¿Cuántos puntos recibe un equipo por ganar un partido en la fase de grupos de un torneo?

Tipo: sin_respuesta

Esperado (verificar contra el PDF): No está en las Reglas de Juego (el sistema de puntos lo fija cada competición). Es una pregunta trampa: el modelo podría contestar 3 puntos por conocimiento propio.

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 17h20m52.023010619s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://aistudio.google.com/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'description': 'Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.', 'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.8-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '62452s'}]}}
