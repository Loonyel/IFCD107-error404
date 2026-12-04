# Autoevaluación · «El mejor modelo, demostrado»

**Proyecto:** OrientaFP Canarias · **Equipo:** Error404 · **Sprint:** 15

## 1\. Autoevaluación (cada persona, unos 5 minutos)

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
