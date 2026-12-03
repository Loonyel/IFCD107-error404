# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

**Proyecto:** OrientaFP Canarias · **Equipo:** Error404 · **Sprint:** 15

## 1\. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Eli

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿Hay baseline \+ ≥ 3 modelos \+ 1 neuronal (o LLM/RAG) con la **misma** partición? | Sí |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | Sí |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | Sí |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | Sí |
| ¿El test se evaluó una sola vez, después de elegir? | Sí |
| ¿Hay modelo guardado y primera explicación? | Sí |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 4 | He comparado diferentes modelos, ajustado hiperparámetros, comprobado fugas y evaluado el candidato sobre el test.&nbsp; | Nada |
| Reproducibilidad | 3 | He registrado las versiones, semillas, hashes, parámetros, métricas y tiempos de todos los experimentos.&nbsp; | Comprobaría la reproducibilidad desde otro entorno de ejecución.&nbsp; |
| Análisis y comunicación al cliente | 4 | He justificado la elección de BM25 teniendo en cuenta su rendimiento, coste, explicabilidad y limitaciones.&nbsp; | Nada |
| IA responsable | 3 | He utilizado IA como herramienta de apoyo y he contrastado los resultados mediante ejecuciones reales.&nbsp; | Profundizaría en el análisis de los errores. |

- **Lo que más me costó fue** comparar los diferentes modelos y ajustar sus hiperparámetros, **porque** tuve que valorar tanto las métricas obtenidas como los tiempos de ejecución y comprobar que un modelo más complejo no siempre ofrece mejores resultados.&nbsp;&nbsp;  
- **He usado IA para** apoyarme en la implementación de los modelos, resolver errores de código e interpretar los resultados, **y lo que he comprobado a mano es** la ejecución de los experimentos en Colab, las métricas obtenidas, el registro de experimentos y los archivos generados.&nbsp;

&nbsp;

**Nombre:** Jukeiza

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿Hay baseline \+ ≥ 3 modelos \+ 1 neuronal (o LLM/RAG) con la **misma** partición? | Sí |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | Sí |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | Sí |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | Sí |
| ¿El test se evaluó una sola vez, después de elegir? | Sí |
| ¿Hay modelo guardado y primera explicación? | Sí |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | El código en `03_modelos.ipynb` funciona bien y guarda el modelo entrenado en `modelo_candidato.joblib`.&nbsp; | Probaría más combinaciones de parámetros para intentar mejorar un poco los resultados.&nbsp; |
| Reproducibilidad | 4 | Están todos los datos guardados en `metadatos.json` y `registro.csv` para poder repetir las pruebas sin problemas.&nbsp; | Nada |
| Análisis y comunicación al cliente | 3 | Se explica bien la elección del modelo en `justificacion_candidato.md` apoyándome en el gráfico `explicacion_modelo.png`. | Usaría un lenguaje aún más sencillo y centrado en los beneficios prácticos para el cliente.&nbsp; |
| IA responsable | 3 | El gráfico `explicacion_modelo.png` deja claro en qué se fija el modelo para tomar sus decisiones.&nbsp; | Revisaria si los datos de entrenamiento tienen algún sesgo o fallo en grupos concretos.&nbsp; |

&nbsp;

**Lo que más me costó fue** redactar `justificacion_candidato.md`, **porque** me resultó difícil entender para poder explicar los resultados técnicos de forma sencilla para un cliente.

**He usado IA para** resolver dudas con el código de Python y revisar la redacción del texto, **y lo que he comprobado a mano es** revisiones, que los datos de `registro.csv` y `metadatos.json` coinciden y que el archivo `modelo_candidato.joblib` funciona bien.

&nbsp;

**Nombre:** Fran

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿Hay baseline \+ ≥ 3 modelos \+ 1 neuronal (o LLM/RAG) con la **misma** partición? | SI |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | SI |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | SI |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | SI |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | SI |
| ¿El test se evaluó una sola vez, después de elegir? | SI |
| ¿Hay modelo guardado y primera explicación? | SI |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | SI |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | He revisado la coherencia de los datos y las preguntas de evaluación, y he probado diferentes hiperparámetros de BM25 | Profundizar en el funcionamiento y ajuste de los modelos de recuperación. |
| Reproducibilidad | 4 | He revisado el registro de experimentos, las semillas y la trazabilidad de los datos utilizados, manteniendo las mismas condiciones en las pruebas. | NADA |
| Análisis y comunicación al cliente | 3 | He analizado las diferencias entre los resultados de desarrollo y test, comprobando que los ajustes de BM25 no mejoraban la configuración original. | Mejorar la comunicación de las métricas mediante ejemplos prácticos. |
| IA responsable | 3 | He tenido en cuenta la separación entre desarrollo y test y las limitaciones del modelo para evitar conclusiones incorrectas. | Profundizar en los mecanismos de abstención y prevención de respuestas sin evidencia. |

Lo que más me costó fue comprender cómo influyen los hiperparámetros, las semillas y las pruebas de ablación en los resultados,  porque son conceptos que requieren entender tanto el funcionamiento del modelo como su evaluación.

**He usado IA para** resolver dudas técnicas, comprender las métricas y revisar la coherencia de los entregables, **y lo que he comprobado a mano es** el contenido de los archivos, los resultados registrados y su correspondencia con los requisitos del reto.

&nbsp;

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

Puntúate de 1 a 4 en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | Se compararon cinco modelos con las mismas preguntas y se justificó técnicamente la elección de BM25.&nbsp; | Documentaría mejor el procedimiento de validación y comprobaría posibles fugas de información.&nbsp; |
| Reproducibilidad | 4 | Se registraron las pruebas, la semilla, las versiones de las bibliotecas y se guardó el modelo final.&nbsp; | Nada |
| Análisis y comunicación al cliente | 3 | Se justificó la elección mediante métricas, tiempos, explicabilidad y limitaciones, incluyendo los resultados obtenidos en test.&nbsp; | Mejoraría la presentación visual de los resultados y añadiría ejemplos concretos de recuperación.&nbsp; |
| IA responsable | 3 | Se utilizó IA como apoyo para generar código, revisando las métricas y adaptando la evaluación.&nbsp; | Documentaría con más detalle qué partes fueron generadas con IA y cómo se verificaron.&nbsp; |

\-**Lo que más me costó fue** comparar los modelos y decidir cuál era mejor, porque habia revisar sus resultados y el tiempo que tardaban. También me costó entender los resultados de MiniLM y explicar por qué elegimos BM25.

- **He usado IA para** generar el código de comparación de los modelos y registrar los experimentos. **Lo que he comprobado a mano** son las métricas obtenidas, los resultados de las pruebas, la elección del modelo BM25 y las explicaciones sobre qué campos influyen más en la recuperación de documentos.

---

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** todos  **Revisado por (equipo):** todos

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| Notebook de comparación de modelos (`03_modelos.ipynb`)&nbsp; | ✔ | Se comparan cinco modelos y se explica por qué se ha elegido BM25.&nbsp; |
| Registro de experimentos (`registro.csv`)&nbsp; | ✔ | Contiene 35 registros con las pruebas, métricas, tiempos y parámetros utilizados, incluyendo las aportaciones de los cuatro integrantes y las siete pruebas de ablación.&nbsp; |
| Modelo final y explicación (`modelo_candidato.joblib` y `explicacion_modelo.png`)&nbsp; | ✔ | El modelo está guardado y se incluye una gráfica que explica qué información influye más en los resultados.&nbsp; |

Puntuación (1–4) de quien revisa:

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | 3 | La comparación de los modelos está realizada y la elección de BM25 está justificada. |
| Reproducibilidad | 4 | Se incluyen las semillas, las versiones y el registro de los experimentos. |
| Análisis y comunicación al cliente | 3 | Se explican los resultados y se muestran las métricas, los costes y las limitaciones del modelo seleccionado. |
| IA responsable | 3 | Se indica el uso de IA para ayudar con el código y se revisan los resultados obtenidos. |

\-**Lo que está muy bien**: Hemos comparado diferentes modelos, justificado la elección de BM25 y guardado el modelo final. Además, hemos explicado los resultados mediante métricas y pruebas de ablación.

- **Lo que cambiaríamos, y por qué:** Comprobaríamos la reproducibilidad en otro entorno de ejecución y mejoraríamos la documentación del trabajo en equipo, porque así sería más fácil comprender y repetir todo el proceso.&nbsp;

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».