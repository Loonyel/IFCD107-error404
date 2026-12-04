# Justificación del candidato — Error404 · Sprint 15

Comparamos 14 ejecuciones sobre las mismas 24 preguntas de desarrollo (22 evaluables para recuperación). Mostramos la mejor configuración por enfoque según Hit@1.

| Modelo | Métrica (media ± desv.) | Tiempo | Explicabilidad | Comentario |
| :---- | :---- | :---- | :---- | :---- |
| Baseline TF-IDF \+ coseno | Hit@1: 0,7273 ± 0,0000; Hit@5: 0,8636 ± 0,0000 | 0,80 s | Alta: pesos de términos | Referencia |
| BM25 (1,5; 0,75) | Hit@1: 0,9091 ± 0,0000; Hit@5: 0,9545 ± 0,0000 | 2,27 s | Alta: frecuencia y longitud | **Candidato** |
| TF-IDF (1,2) | Hit@1: 0,8182 ± 0,0000; Hit@5: 0,9091 ± 0,0000 | 0,52 s | Alta: términos y bigramas | Mejora el baseline |
| Híbrido (25/75) | Hit@1: 0,8636 ± 0,0000; Hit@5: 0,9545 ± 0,0000 | 4,14 s | Media: combinación de puntuaciones | Iguala Hit@5, menor Hit@1 |
| MiniLM (128 tokens) | Hit@1: 0,1818 ± 0,0000; Hit@5: 0,4545 ± 0,0000 | 438,04 s | Baja: vectores neuronales | Mayor coste y menor recuperación |

## Elección y límites

Elegimos BM25 (k1=1,5; b=0,75): recupera una evidencia en primera posición en 20 de 22 consultas y entre las cinco primeras en 21 de 22\. Frente al híbrido mejora Hit@1 en una consulta y empata en Hit@5, sin combinar dos sistemas. Las variantes de BM25 empatan; conservamos la configuración inicial, cuyo resultado se reproduce. Los tiempos incluyen la ejecución de cada prueba y no equivalen a latencia por consulta. Con una sola partición, la desviación registrada es cero por convenio: no podemos descartar ruido ni afirmar superioridad estadística. La calidad de las respuestas completas se evaluará en el Sprint 16\.

**Hipótesis:** los nombres de ciclos, centros y términos específicos favorecen la coincidencia léxica de BM25; la ablación en desarrollo respalda esta hipótesis: retirar Estudio/Titulación reduce Hit@1 en 40,91 puntos y retirar Denominación Centro en 27,27; salidas y acceso reducen 18,18 y 9,09 puntos. Familia, nivel y modalidad no muestran caída individual en estas consultas. No implica causalidad. Las siete mediciones están documentadas en las filas 29–35 de registro.csv, con sus tiempos reales de ejecución.

**Uso de IA:** utilizamos asistencia de IA para generar código de comparación y registro; revisamos las métricas y adaptamos la evaluación a recuperación de documentos.

## Resultado en test

Con el candidato fijado obtenemos Hit@1 de 53,57 % (15/28), Hit@5 de 82,14 % (23/28) y Completa@5 de 71,43 % (20/28). La caída de Hit@1 frente a desarrollo es de 37,34 puntos: recomendamos BM25 como recuperador, no como garantía de respuestas correctas. Las otras 12 consultas se evaluarán como respuestas en el Sprint 16\. El test coincide por SHA-256 con el CSV corregido disponible del Sprint 14; la comparación con el informe anterior requiere comprobar que usó esa misma versión. No reajustamos el candidato con el test.

## Revisión con la rúbrica

**Revisado por:** Jukeiza  · **Fecha:** 03/12/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Hemos comparado 14 configuraciones con la misma partición, comprobado las fugas de datos, seleccionado BM25 mediante validación y realizado siete pruebas de ablación.&nbsp; |
| Reproducibilidad | 3 | Hemos comprobado el registro de 35 filas con la participación de los cuatro integrantes, las semillas, las versiones, los hashes y los tiempos de ejecución.&nbsp; |
| Análisis y comunicación al cliente | 4 | Hemos justificado la elección de BM25 considerando su rendimiento, coste y explicabilidad, contrastando nuestra hipótesis mediante las pruebas de ablación.&nbsp; |
| IA responsable | 3 | Hemos documentado el uso de IA como herramienta de apoyo, comprobado los resultados mediante ejecuciones reales y analizado las limitaciones del modelo.&nbsp; |

**Lo primero que mejoraríamos:** ampliar el análisis de los errores de recuperación para entender por qué disminuye el rendimiento entre validación y test, mejorando así la fiabilidad de las respuestas del asistente.&nbsp;
