# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

**Proyecto:** OrientaFP Canarias · **Equipo:** Error404 · **Sprint:** 15

## 1\. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Fran

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿Hay baseline \+ ≥ 3 modelos \+ 1 neuronal (o LLM/RAG) con la **misma** partición? | Sí |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | Sí. El registro original contiene 35 filas correspondientes a 21 pruebas. |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | A medias. Los resultados se reproducen, pero queda por comprobar la ejecución sin intervención manual tras las correcciones. |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | Sí |
| ¿El test se evaluó una sola vez, después de elegir? | Sí |
| ¿Hay modelo guardado y primera explicación? | Sí |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 3 | He revisado la coherencia de los datos y las preguntas de evaluación y he probado tres ajustes de BM25 (k1 \= 0,8 y 2,0; b \= 0,25), obteniendo en todos un 90,91 % de Hit@1 y un 95,45 % de Hit@5. | Profundizar en el funcionamiento de los modelos de recuperación y comprobar su rendimiento con preguntas más naturales. |
| Reproducibilidad | 3 | He revisado la trazabilidad de los datos, la semilla y las seis filas de mis tres ajustes en el registro original (9–11 y 23–25), realizados bajo las mismas condiciones. | Comprobar que el cuaderno corregido se ejecuta de arriba abajo sin intervención manual. |
| Análisis y comunicación al cliente | 3 | He comprobado que ninguno de mis ajustes mejora las métricas iniciales, por lo que hemos mantenido k1 \= 1,5 y b \= 0,75 sin afirmar que sean valores óptimos. | Mejorar la explicación de las métricas mediante ejemplos prácticos y analizar los errores de recuperación. |
| IA responsable | 3 | He tenido en cuenta la separación entre desarrollo y test y las limitaciones de las métricas de recuperación para evitar conclusiones incorrectas. | Utilizar preguntas nuevas para la evaluación final y profundizar en los mecanismos de abstención y prevención de respuestas sin evidencia. |

- **Lo que más me costó fue** comprender cómo influyen k1 y b en BM25 y por qué distintas configuraciones pueden obtener las mismas métricas, **porque** modificar las puntuaciones de relevancia no implica necesariamente mejorar los aciertos.  
- **He usado IA para** resolver dudas técnicas, comprender BM25, interpretar las métricas y revisar la coherencia de los entregables, **y lo que he comprobado a mano es** el contenido de los archivos, las seis filas correspondientes a mis ajustes y su correspondencia con los requisitos del reto.

---

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Eva  **Revisado por (yo):** Fran

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| `registro.csv` | ✔ | Las siete ablaciones están en las filas 29–35 del registro original, con los campos retirados y los resultados de Hit@1. |
| `03_modelos.ipynb` | ✔ | Incluye las pruebas de MiniLM y las ablaciones sobre desarrollo; queda por comprobar la ejecución automática tras las correcciones. |
| `explicacion_modelo.png` | ✔ | La gráfica coincide con las caídas de Hit@1 registradas y permite identificar Estudio y Centro como los campos más influyentes en estas pruebas. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Las siete ablaciones permiten comparar el efecto de retirar cada campo por separado, manteniendo las condiciones de evaluación. |
| Reproducibilidad | 3 | Las pruebas están registradas con semilla, huellas de los datos y parámetros; falta comprobar la ejecución sin intervención manual. |
| Análisis y comunicación al cliente | 3 | La gráfica permite entender que retirar Estudio reduce Hit@1 del 90,91 % al 50 % y retirar Centro al 63,64 %. |
| IA responsable | 3 | Las ablaciones se realizan sobre desarrollo, sin utilizar el test para ajustar el modelo. |

- **Lo que está muy bien:** las siete ablaciones están registradas y la gráfica permite entender qué campos influyen más en la recuperación.  
- **Lo que yo cambiaría, y por qué:** probaría MiniLM con texto más limpio y ampliaría la variedad de preguntas de desarrollo, porque los códigos y las etiquetas repetidas dificultan distinguir las fichas y una caída nula en una ablación no demuestra que ese campo sea innecesario.

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».