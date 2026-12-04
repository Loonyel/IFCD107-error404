# Autoevaluación · «El mejor modelo, demostrado»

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
| Reproducibilidad | 3 | He registrado las versiones, semillas, hashes, parámetros, métricas y tiempos de todos los experimentos.&nbsp; | Guardaría el listado completo de dependencias instaladas en Windows, donde ya se reprodujeron las 69 mediciones.&nbsp; |
| Análisis y comunicación al cliente | 4 | He justificado la elección de BM25 teniendo en cuenta su rendimiento, coste, explicabilidad y limitaciones.&nbsp; | Nada |
| IA responsable | 3 | He utilizado IA como herramienta de apoyo y he contrastado los resultados mediante ejecuciones reales.&nbsp; | Profundizaría en el análisis de los errores. |

- **Lo que más me costó fue** comparar los diferentes modelos y ajustar sus hiperparámetros, **porque** tuve que valorar tanto las métricas obtenidas como los tiempos de ejecución y comprobar que un modelo más complejo no siempre ofrece mejores resultados.&nbsp;&nbsp;  
- **He usado IA para** apoyarme en la implementación de los modelos, resolver errores de código e interpretar los resultados, **y lo que he comprobado a mano es** la ejecución de los experimentos en Colab, las métricas obtenidas, el registro de experimentos y los archivos generados.&nbsp;

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Jukeiza  **Revisado por (equipo):** Eli

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| Notebook de comparación de modelos (`03_modelos.ipynb`)&nbsp; | ✔ | El notebook recoge las pruebas de distintos modelos, entre ellos TF-IDF y BM25. Se pueden consultar los resultados y entender cómo se ha llegado a la elección final. |
| Registro de experimentos (`registro.csv`)&nbsp; | ✔ | Se recogen 69 registros con información sobre las pruebas, sus resultados, parámetros y tiempos. También aparecen identificadas las contribuciones de los integrantes del equipo |
| Modelo final y explicación (`modelo_candidato.joblib` y `explicacion_modelo.png`)&nbsp; | ✔ | Se incluye el archivo del modelo seleccionado y una representación gráfica que ayuda a comprender qué características tienen mayor influencia en sus resultados |

**Puntuación (1–4)** de quien revisa:

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Ha colaborado en las pruebas del modelo base y BM25, comprobando su funcionamiento y anotando los resultados obtenidos. |
| Reproducibilidad | 4 | Sus pruebas del modelo base y BM25 están identificadas en el registro, con semilla, parámetros y resultados que permiten repetirlas. |
| Análisis y comunicación al cliente | 3 | La documentación permite conocer los motivos de la selección del modelo, aunque sería conveniente explicar algunos conceptos técnicos de una manera más fácil de entender para el cliente. |
| IA responsable | 3 | Ha empleado la IA para facilitar algunas tareas de programación y redacción, revisando posteriormente los archivos |

- **Lo que está muy bien:** Ha realizado un buen trabajo con las pruebas del modelo base y BM25. También es positivo que haya prestado atención a la organización de los datos, al registro de los experimentos y a comprobar que los resultados se mantienen al ejecutar el proyecto en diferentes entornos.  
- **Lo que cambiaríamos, y por qué:**  Intentaríamos mejorar la forma de presentar los resultados para que cualquier cliente pueda comprenderlos sin necesidad de conocimientos técnicos. También sería interesante revisar con más detalle los posibles errores y sesgos de los datos para detectar aspectos que puedan afectar al funcionamiento del modelo.

&nbsp;

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».