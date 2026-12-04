# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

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

---

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Fran  **Revisado por (yo):** Jukeiza

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| `registro.csv` | ✔ | Están bien apuntadas las 6 filas de sus 3 pruebas con BM25 (filas 9–11 y 23–25), usando los mismos datos que el resto.&nbsp; |
| `03_modelos.ipynb` | ✔ | Se ven claros los cambios de parámetros (`k1` y `b`) y la comparación con el modelo base. Solo falta comprobar que todo se ejecuta seguido sin tocar nada.&nbsp;&nbsp; |
| `explicacion_modelo.png` | ✔ | Explica bien por qué nos quedamos con los valores iniciales de BM25, ya que los cambios daban los mismos aciertos (90,91 % en Hit@1).&nbsp; |

Puntuación (1–4) de quien revisa:

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Ha probado tres ajustes distintos de BM25 en igualdad de condiciones y ha revisado que los datos y las preguntas cuadren bien.&nbsp; |
| Reproducibilidad | 3 | Tiene apuntadas la semilla, las versiones y todas sus pruebas en el registro. Solo queda verificar que el código corra del tirón sin fallos.&nbsp; |
| Análisis y comunicación al cliente | 3 | Al ver que los cambios no mejoraban los resultados, ha sido sensato manteniendo los valores base sin inventar conclusiones.&nbsp; |
| IA responsable | 3 | Respeta la separación estricta entre desarrollo y test para no contaminar la evaluación final y reconoce las limitaciones de las métricas actuales.&nbsp; |

&nbsp;

**Lo que está muy bien:** Me ha ayudado que tuviera todas sus pruebas de BM25 muy ordenadas en el registro y que fuera honesto al dejar los valores iniciales cuando vio que no había mejora.&nbsp;

**Lo que yo cambiaría, y por qué:** Yo cambiaría las preguntas de prueba por otras más naturales antes de seguir tocando los parámetros de BM25, porque con preguntas tan parecidas a los datos todos los ajustes sacan la misma nota y no se nota la diferencia entre ellos.&nbsp;

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».

&nbsp;