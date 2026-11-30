# Autoevaluación y coevaluación · «Proyecto final: definir, tener datos y un punto de partida»

**Equipo:** Error404 · **Proyecto:** OrientaFPCanarias · **Sprint:** 14

## 1\. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Eli

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el **go** del docente? | Sí |
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? | Sí |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | Sí |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? | Sí |
| ¿La partición evita fugas (temporal si hay series)? | Sí |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | Sí |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | Sí |
| ¿El repositorio tiene README, `requirements.txt` y commits de todas las personas? | Sí |
| ¿Hemos hecho coevaluación breve y retro? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | Hemos desarrollado un asistente RAG utilizando datos oficiales, realizando la limpieza de los datos y evaluando el funcionamiento del modelo.&nbsp; | Mejorar la precisión de las respuestas y realizar nuevas pruebas con preguntas independientes.&nbsp; |
| Reproducibilidad | 4 | Disponemos de un repositorio documentado, con las fuentes, los scripts y los archivos necesarios para reproducir el proyecto.&nbsp; | Nada |
| Análisis y comunicación al cliente | 3 | Hemos analizado los datos y establecido objetivos para reducir el tiempo de búsqueda de información sobre Formación Profesional.&nbsp; | Mejorar la presentación de los resultados y comprobar el tiempo real de respuesta del asistente.&nbsp; |
| IA responsable | 3 | Hemos utilizado datos oficiales, respetado las licencias, protegido los datos personales e identificado posibles riesgos del asistente.&nbsp; | Ampliar las pruebas para evitar respuestas incorrectas o información inventada por la IA.&nbsp; |

- **Lo que más me costó fue** comprender el funcionamiento del sistema RAG y la organización de los datos,  **porque** había que relacionar información de diferentes fuentes y garantizar que las respuestas fueran correctas y fiables.&nbsp;  
- **He usado IA para** resolver dudas técnicas, ayudar en la elaboración del código, interpretar los resultados y preparar la documentación,  **y lo que he comprobado a mano es** la coherencia de las respuestas del asistente, las fuentes de los datos y el cumplimiento de los requisitos del proyecto.&nbsp;

---

**Nombre:** Jukeiza

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el **go** del docente? | SI |
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? | SI |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | SI |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? | SI |
| ¿La partición evita fugas (temporal si hay series)? | SI |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | SI |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | SI |
| ¿El repositorio tiene README, `requirements.txt` y commits de todas las personas? | SI |
| ¿Hemos hecho coevaluación breve y retro? | SI |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | He participado en la limpieza de los datos hasta tener 2.914 documentos y nuestro modelo inicial acertó 11 de 12 preguntas de prueba.&nbsp; | Arreglar el fallo donde confunde presencial con distancia y probar también las 163 fichas informativas.&nbsp;&nbsp; |
| Reproducibilidad | 4 | He participado en el uso de una semilla fija (42), códigos SHA-256 y un script automático que descarga y comprueba los archivos sin errores.&nbsp; | Nada |
| Análisis y comunicación al cliente | 3 | He participado en la medición 8 búsquedas manuales (media de 3 minutos) para fijar la meta del proyecto y analizamos los datos sin inventar lo que faltaba. | Terminar las tareas pendientes del tablero Scrum y rellenar la retrospectiva del Sprint 14\.&nbsp; |
| IA responsable | 3 | He participado en comprobación de  la licencia libre de los datos, borramos teléfonos y correos del corpus y avisamos de que la oferta es del curso 2025/26.&nbsp; | Acabar la lista de 5 riesgos éticos y hacer que el asistente responda cuando no tenga datos seguros.&nbsp; |

&nbsp;

**Lo que más me costó fue** unir las 34.906 filas de los 4 archivos oficiales de Canarias con las 163 fichas informativas, **porque** había datos vacíos que no debíamos inventar y costó diferenciar bien las modalidades presencial y a distancia en cada ciclo.&nbsp;

**He usado IA para** preparar el código del EDA en Colab, redactar las historias del backlog y proponer preguntas de prueba y riesgos éticos, **y lo que he comprobado a mano es** la descarga y las huellas SHA-256 de los 4 CSV, el cronómetro de las 8 búsquedas manuales y el fallo P06 del modelo baseline.&nbsp;

---

**Nombre:** Fran

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el **go** del docente? | Sí |
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? | Sí |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | Sí |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? | Sí |
| ¿La partición evita fugas (temporal si hay series)? | Sí |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | Sí |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | Sí |
| ¿El repositorio tiene README, `requirements.txt` y commits de todas las personas? | Sí |
| ¿Hemos hecho coevaluación breve y retro? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 2 | He contribuido a consolidar 2.914 documentos y a separar las preguntas de desarrollo y evaluación; contamos con un baseline medido. | Acreditar la fijación previa de la métrica y la partición y preservar un test independiente. |
| Reproducibilidad | 4 | He documentado las fuentes, licencias, huellas y transformaciones de los datos. | NADA |
| Análisis y comunicación al cliente | 3 | Hemos definido una reducción del tiempo de consulta del 50 %, desde 3,18 hasta 1,59 minutos, para facilitar la orientación de FP. | Medir el tiempo real del asistente y explicar los cambios derivados del EDA y del GO condicionado. |
| IA responsable | 3 | He revisado fuentes y licencias y contribuido a identificar riesgos específicos de los datos, incluida la cobertura territorial y la vigencia de la oferta. | Vincular cada riesgo alto con una historia del backlog y documentar un fallo concreto de IA y su detección. |

Lo que más me costó fue relacionar las enseñanzas de Canarias con las fichas oficiales de TodoFP, porque las denominaciones no siempre coincidían y tuve que contrastar las correspondencias y los casos de FP Adaptada.

- **He usado IA para** apoyar la preparación de scripts, la consolidación del corpus y la revisión de documentación, **y lo que he comprobado a mano es** la procedencia de los datos, las condiciones de reutilización y las correspondencias que necesitaban revisión, sin dar por completada toda la revisión humana.

---

**Nombre:** Eva

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el **go** del docente? | SI |
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? | SI |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | SI |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? | SI |
| ¿La partición evita fugas (temporal si hay series)? | SI |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | SI |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | SI |
| ¿El repositorio tiene README, `requirements.txt` y commits de todas las personas? | SI |
| ¿Hemos hecho coevaluación breve y retro? | SI |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | Hemos desarrollado un asistente RAG utilizando datos reales y métricas de evaluación.&nbsp; | Realizar una nueva evaluación con preguntas independientes.&nbsp; |
| Reproducibilidad | 3 | Disponemos de un repositorio documentado, fuentes de datos y archivos necesarios para reproducir el proyecto.&nbsp; | NADA |
| Análisis y comunicación al cliente | 4 | Hemos orientado el proyecto a una necesidad real, facilitando el acceso a información sobre Formación Profesional. | Mantener el nivel y mejorar la presentación de los resultados al cliente.&nbsp; |
| IA responsable | 4 | Hemos identificado riesgos y establecido medidas para evitar alucinaciones, información desactualizada y exposición de datos personales.&nbsp; | Mantener el nivel y ampliar las pruebas de seguridad y fiabilidad.&nbsp; |

&nbsp;

**\-Lo que más me** costó fue comprender el funcionamiento del sistema RAG y su evaluación, **porque** requiere combinar diferentes técnicas y entender cómo influyen en la fiabilidad de las respuestas.&nbsp;

**\-He usado IA para** comprender conceptos, resolver dudas técnicas, interpretar resultados y preparar la documentación, **y lo que he comprobado a mano es** la coherencia de las respuestas, las fuentes de información y el cumplimiento de los requisitos del proyecto.&nbsp;

---

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Todos **Revisado por (yo):** Todos

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

&nbsp;

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| Ficha del proyecto | ✔ | Hemos definido el objetivo del proyecto y obtenido la aprobación del docente. |
| Análisis exploratorio de datos (EDA) | ✔ | Hemos analizado y limpiado los datos oficiales, identificando valores nulos, duplicados y posibles sesgos. |
| Modelo baseline y evaluación | ✔ | Hemos desarrollado y evaluado el modelo inicial, aunque necesitamos realizar más pruebas independientes. |
| Backlog y tablero Scrum | ✔ | Hemos organizado las tareas y las historias de usuario, aunque quedan aspectos por actualizar. |
| Registro de riesgos | ✔ | Hemos identificado riesgos relacionados con la fiabilidad, la privacidad y la actualización de los datos. |
| Repositorio y documentación | ✔ | Hemos documentado las fuentes, las licencias, los scripts y los requisitos necesarios para reproducir el proyecto. |

Puntuación (1–4) de quien revisa:

&nbsp;

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Hemos conseguido desarrollar un asistente RAG funcional con datos oficiales, aunque debemos mejorar la precisión y la evaluación. |
| Reproducibilidad | 4 | Hemos documentado las fuentes, utilizado scripts automatizados y establecido mecanismos de verificación de los datos. |
| Análisis y comunicación al cliente | 3 | Hemos identificado una necesidad real y establecido objetivos medibles para reducir el tiempo de búsqueda de información sobre FP. |
| IA responsable | 3 | Hemos respetado las licencias, protegido los datos personales e identificado riesgos para evitar respuestas incorrectas o inventadas. |

- **Lo que está muy bien:** Hemos trabajado en equipo, utilizando datos reales y fuentes oficiales, organizando las tareas y desarrollando un asistente que busca facilitar el acceso a la información sobre Formación Profesional. También hemos documentado el proceso y tenido en cuenta los riesgos asociados al uso de la IA.&nbsp;  
- **Lo que yo cambiaría, y por qué:** Mejoraríamos la precisión del asistente y realizaríamos más pruebas con preguntas independientes.

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».