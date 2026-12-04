# Autoevaluación · «El mejor modelo, demostrado»

**Proyecto:** OrientaFP Canarias · **Equipo:** Error404 · **Sprint:** 15

## 1\. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Eva

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿Hay baseline \+ ≥ 3 modelos \+ 1 neuronal (o LLM/RAG) con la **misma** partición? | Sí. Se compararon el baseline TF-IDF, BM25, TF-IDF con n-gramas, el modelo híbrido y MiniLM&nbsp; |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí, con algunas limitaciones. Se comprobó que desarrollo y test no compartieran preguntas exactas ni identificadores de evidencia.&nbsp; |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | Sí. El CSV contiene 35 registros, incluyendo las pruebas de los cuatro integrantes y las siete pruebas de ablación.&nbsp; |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | SI |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | SI Se eligió BM25 con k1=1,5 y b=0,75 por su mejor Hit@1 (90,91 %), Hit@5 (95,45 %)&nbsp; |
| ¿El test se evaluó una sola vez, después de elegir? | SI |
| ¿Hay modelo guardado y primera explicación? | SI |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | SI |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | Se compararon cinco modelos con las mismas preguntas y se justificó técnicamente la elección de BM25.&nbsp; | Documentaría mejor el procedimiento de validación y comprobaría posibles fugas de información.&nbsp; |
| Reproducibilidad | 4 | Se registraron las pruebas, la semilla, las versiones de las bibliotecas y se guardó el modelo final.&nbsp; | Nada |
| Análisis y comunicación al cliente | 3 | Se justificó la elección mediante métricas, tiempos, explicabilidad y limitaciones, incluyendo los resultados obtenidos en test.&nbsp; | Mejoraría la presentación visual de los resultados y añadiría ejemplos concretos de recuperación.&nbsp; |
| IA responsable | 3 | Se utilizó IA como apoyo para generar código, revisando las métricas y adaptando la evaluación.&nbsp; | Documentaría con más detalle qué partes fueron generadas con IA y cómo se verificaron.&nbsp; |

- **Lo que más me costó fue** comparar los modelos y decidir cuál era mejor, **porque** había revisar sus resultados y el tiempo que tardaban. También me costó entender los resultados de MiniLM y explicar por qué elegimos BM25.  
- **He usado IA para** generar el código de comparación de los modelos y registrar los experimentos. **Lo que he comprobado a mano** son las métricas obtenidas, los resultados de las pruebas, la elección del modelo BM25 y las explicaciones sobre qué campos influyen más en la recuperación de documentos.

&nbsp;
