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
| Reproducibilidad | 3 | He registrado las versiones, semillas, hashes, parámetros, métricas y tiempos de todos los experimentos.&nbsp; | Comprobaría la reproducibilidad desde otro entorno de ejecución.&nbsp; |
| Análisis y comunicación al cliente | 4 | He justificado la elección de BM25 teniendo en cuenta su rendimiento, coste, explicabilidad y limitaciones.&nbsp; | Nada |
| IA responsable | 3 | He utilizado IA como herramienta de apoyo y he contrastado los resultados mediante ejecuciones reales.&nbsp; | Profundizaría en el análisis de los errores. |

- **Lo que más me costó fue** comparar los diferentes modelos y ajustar sus hiperparámetros, **porque** tuve que valorar tanto las métricas obtenidas como los tiempos de ejecución y comprobar que un modelo más complejo no siempre ofrece mejores resultados.&nbsp;&nbsp;  
- **He usado IA para** apoyarme en la implementación de los modelos, resolver errores de código e interpretar los resultados, **y lo que he comprobado a mano es** la ejecución de los experimentos en Colab, las métricas obtenidas, el registro de experimentos y los archivos&nbsp;
