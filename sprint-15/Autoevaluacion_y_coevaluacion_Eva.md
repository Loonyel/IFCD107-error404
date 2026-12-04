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

- **Lo que más me costó fue** comparar los modelos y decidir cuál era mejor, **porque** había que revisar sus resultados y el tiempo que tardaban. También me costó entender los resultados de MiniLM y explicar por qué elegimos BM25.  
- **He usado IA para** generar el código de comparación de los modelos y registrar los experimentos. **Lo que he comprobado a mano** son las métricas obtenidas, los resultados de las pruebas, la elección del modelo BM25 y las explicaciones sobre qué campos influyen más en la recuperación de documentos.

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Eli  **Revisado por (equipo):** Eva

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| Notebook de comparación de modelos (`03_modelos.ipynb`)&nbsp; | ✔ | Se comparan diferentes mjodelos y configuraciones, incluyendo TF-IDF, BM258, modeloshíbridos y MiniLM. Se explica la elección final de BM25 |
| Registro de experimentos (`registro.csv`)&nbsp; | ✔ | Contiene 49 filas con los experimentos, métricas, tiempos y parámetros utilizados. Incluye las aportaciones de los cuatro integrantes, siete pruebas de ablación y pruebas adicionales de bootstrap y MiniLM. |
| Modelo final y explicación (`modelo_candidato.joblib` y `explicacion_modelo.png`)&nbsp; | ✔ | El modelo BM25 está guardado y se incluye una gráfica de ablación que muestra la eliminación de distintos campos al rendimiento del modelo. |

**Puntuación (1–4)** de quien revisa:

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Ha participado en la comparación de modelos y en el ajuste de diferentes configuraciones, dejando registradas sus pruebas y resultados. |
| Reproducibilidad | 3 | Los experimentos están bien documentados y se han comprobado en dos entornos. Como mejora, se podría verificar la reproducción desde una instalación limpia. |
| Análisis y comunicación al cliente | 3 | Se comparan modelos teniendo en cuenta su rendimiento, tiempo y explicabilidad, aunque se podría profundizar más en cómo afectan sus limitaciones al usuario final. |
| IA responsable | 3 | Se utiliza la IA como apoyo y se contrastan los resultados mediante ejecuciones reales. Sería interesante profundizar en el análisis de errores y las limitaciones del sistema. |

&nbsp;

- **Lo que está muy bien**: lla comparación de diferentes modelos, la cantidad de experimentos realizados y el registro de los resultados. También destaca la justificación de BM25 como modelo candidato, teniendo en cuenta su rendimiento, sencillez y explicabilidad.  
- **Lo que cambiaríamos, y por qué:** Profundizaríamos en el análisis de los errores y en las diferencias entre los resultados de validación y test, para identificar mejor las limitaciones del modelo y mejorar su funcionamiento con preguntas formuladas en lenguaje natural.  
- &nbsp;

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».

&nbsp;

&nbsp;
