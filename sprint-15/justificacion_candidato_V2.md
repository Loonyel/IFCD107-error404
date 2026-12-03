# Justificación del candidato — Error404 · Sprint 15

Comparamos los modelos sobre 24 preguntas de desarrollo (22 evaluables para recuperación). El registro original tiene 35 filas: 14 ejecuciones medidas con Hit@1 y Hit@5 (28 filas) y 7 ablaciones (7 filas); en total, 21 pruebas distintas. Añadimos 10 mediciones bootstrap y 4 filas de dos nuevas configuraciones MiniLM: 49 filas en total, correspondientes a 23 ejecuciones de recuperación o ablación y 10 mediciones de incertidumbre.

| Modelo | Métrica (media ± desv.) | Tiempo | Explicabilidad | Comentario |
| :---- | :---- | :---- | :---- | :---- |
| Baseline TF-IDF + coseno | Hit@1: 0,7273 ± 0,0962; Hit@5: 0,8636 ± 0,0716 | 0,90 s | Alta: pesos de términos | Referencia |
| BM25 (1,5; 0,75) | Hit@1: 0,9091 ± 0,0617; Hit@5: 0,9545 ± 0,0441 | 1,14 s | Alta: frecuencia y longitud | **Candidato** |
| TF-IDF (1,2) | Hit@1: 0,8182 ± 0,0819; Hit@5: 0,9091 ± 0,0619 | 1,19 s | Alta: términos y bigramas | Mejora el baseline |
| Híbrido (25/75) | Hit@1: 0,8636 ± 0,0729; Hit@5: 0,9545 ± 0,0441 | 3,66 s | Media: combinación de puntuaciones | Iguala Hit@5, menor Hit@1 |
| MiniLM (128 tokens) | Hit@1: 0,1818 ± 0,0819; Hit@5: 0,4545 ± 0,1060 | 367,90 s | Baja: vectores neuronales | Texto completo |
| MiniLM limpio con ubicación | Hit@1: 0,4091 ± 0,1023; Hit@5: 0,6818 ± 0,0999 | 133,31 s | Baja: vectores neuronales | Estudio, Titulación, Centro, Municipio e Isla |
| MiniLM limpio reducido | Hit@1: 0,5000 ± 0,1071; Hit@5: 0,7727 ± 0,0911 | 107,77 s | Baja: vectores neuronales | Estudio, Titulación y Centro |

## Elección y límites

Elegimos BM25 (k1=1,5; b=0,75): recupera una evidencia en primera posición en 20 de 22 consultas y entre las cinco primeras en 21 de 22. Frente al híbrido mejora Hit@1 en una consulta y empata en Hit@5, sin combinar dos sistemas. Las variantes de BM25 empatan; conservamos la configuración inicial. Los tiempos corresponden al último registro, dependen de la máquina y no equivalen a latencia por consulta; las variantes limpias no incluyen la carga del encoder. El docente obtuvo 111 s para MiniLM frente a 438 s de nuestra ejecución anterior.

Con una sola partición, el cero original no mide incertidumbre. Aplicamos 2.000 remuestreos de las 22 consultas con semilla 42 (filas 36–45). El intervalo percentil del 95 % de Hit@1 es [0,7727; 1,0000] para BM25 y [0,7273; 1,0000] para el híbrido. La diferencia pareada es 0,0455, con intervalo [0; 0,1364]: incluye cero y no permite afirmar superioridad estadística. Elegimos BM25 por rendimiento observado, simplicidad y explicabilidad.

**Hipótesis:** los nombres de ciclos, centros y términos específicos favorecen la coincidencia léxica de BM25; la ablación en desarrollo respalda esta hipótesis: retirar Estudio/Titulación reduce Hit@1 en 40,91 puntos y retirar DenominacionCentro en 27,27; salidas y acceso reducen 18,18 y 9,09 puntos. Familia, nivel y modalidad no muestran caída individual en estas consultas. No implica causalidad. Las siete mediciones están documentadas en las filas 29–35 de registro.csv, con sus tiempos reales de ejecución.

**MiniLM:** al eliminar códigos y etiquetas repetidas, Hit@1 aumenta del 18,18 % al 40,91 % con ubicación y al 50,00 % con texto reducido (filas 46–49). El docente obtuvo 63,64 % usando solo Estudio y Centro; nuestra variante incluye Titulación y no es idéntica. Su análisis apunta a fichas muy similares entre sí, no a un fallo del código. No concluimos que los embeddings no sirvan: la representación del texto condiciona su rendimiento. Las variantes cortas pierden información de acceso y salidas y se han probado únicamente en desarrollo.

**Uso de IA:** utilizamos asistencia de IA para generar código de comparación y registro; revisamos las métricas, adaptamos la evaluación a recuperación de documentos e incorporamos el remuestreo y la limpieza del texto; contrastamos sus resultados con las ejecuciones y el informe docente.

## Resultado en test

Con el candidato fijado obtenemos Hit@1 de 53,57 % (15/28), Hit@5 de 82,14 % (23/28) y Completa@5 de 71,43 % (20/28). La caída de Hit@1 frente a desarrollo es de 37,34 puntos. El docente observó que las consultas de desarrollo reproducen nombres literales del corpus (137 caracteres de media), mientras que las de test emplean lenguaje más natural (83 caracteres). Esto favorece la coincidencia léxica de BM25 en desarrollo y explica una posible fuente de optimismo. Recomendamos BM25 como recuperador, no como garantía de respuestas correctas. No reajustamos el candidato con el test.

En S14 fijamos como umbral 36/40 respuestas completas y fundamentadas. En S15 evaluamos solo la recuperación (Hit@1, Hit@5 y Completa@5) porque aún no hay generador de respuestas. En S16 retomaremos la evaluación de respuestas completas, incluidas las 12 consultas originales sin respuesta o de engaño, y reservaremos preguntas nuevas para la medida final independiente. El test original ya se utilizó en S14 y S15.

## Revisión con la rúbrica

**Revisado por:** Jukeiza  · **Fecha:** 03/12/2026

Propuesta de actualización de la valoración original a partir de las nuevas evidencias.

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
| :---- | :---- | :---- |
| Corrección técnica | 4 | Hemos comparado los modelos en la misma partición, realizado siete ablaciones, calculado intervalos bootstrap y probado dos variantes de MiniLM con texto limpio. |
| Reproducibilidad | 3 | El docente reprodujo las 35 filas originales; hemos ampliado el registro a 49 filas y eliminado las entradas manuales, incorporado rutas de datos y fijado las dependencias. La ejecución completa fuera de Colab no se ha probado tras los cambios. |
| Análisis y comunicación al cliente | 4 | Hemos justificado la elección de BM25 considerando su rendimiento, coste y explicabilidad, contrastando nuestra hipótesis mediante ablaciones, bootstrap, limpieza del texto y el análisis de la caída en test. |
| IA responsable | 3 | Hemos documentado el uso de IA como herramienta de apoyo, comprobado los resultados mediante ejecuciones reales y analizado las limitaciones del modelo.&nbsp; |

**Lo primero que mejoraríamos:** reescribir las consultas de desarrollo con lenguaje natural, normalizar siglas y nombres de centros y evaluar respuestas con citas sobre preguntas nuevas reservadas.