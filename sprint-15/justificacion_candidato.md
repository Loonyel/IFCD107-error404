# Justificación del candidato — Error404 · Sprint 15

Comparamos los modelos sobre 24 preguntas de desarrollo (22 evaluables para recuperación). El registro original tiene 35 filas: 14 ejecuciones medidas con Hit@1 y Hit@5 (28 filas) y 7 ablaciones (7 filas); en total, 21 pruebas distintas. Añadimos 10 mediciones bootstrap y 4 filas de dos nuevas configuraciones MiniLM: 49 filas antes de V4. Incorporamos diez ablaciones de oferta con dos métricas por campo: 69 filas finales (33 ejecuciones de recuperación o ablación y 10 mediciones de incertidumbre).

| Modelo | Métrica (media ± desv.) | Tiempo | Explicabilidad | Comentario |
| :---- | :---- | :---- | :---- | :---- |
| Baseline TF-IDF \+ coseno | Hit@1: 0,7273 ± 0,0962; Hit@5: 0,8636 ± 0,0716 | 0,90 s | Alta: pesos de términos | Referencia |
| BM25 (1,5; 0,75) | Hit@1: 0,9091 ± 0,0617; Hit@5: 0,9545 ± 0,0441 | 1,14 s | Alta: frecuencia y longitud | **Candidato** |
| TF-IDF (1,2) | Hit@1: 0,8182 ± 0,0819; Hit@5: 0,9091 ± 0,0619 | 1,19 s | Alta: términos y bigramas | Mejora el baseline |
| Híbrido (25/75) | Hit@1: 0,8636 ± 0,0729; Hit@5: 0,9545 ± 0,0441 | 3,66 s | Media: combinación de puntuaciones | Iguala Hit@5, menor Hit@1 |
| MiniLM (128 tokens) | Hit@1: 0,1818 ± 0,0819; Hit@5: 0,4545 ± 0,1060 | 367,90 s | Baja: vectores neuronales | Texto completo |
| MiniLM limpio con ubicación | Hit@1: 0,4091 ± 0,1023; Hit@5: 0,6818 ± 0,0999 | 133,31 s | Baja: vectores neuronales | Estudio, Titulación, Centro, Municipio e Isla |
| MiniLM limpio reducido | Hit@1: 0,5000 ± 0,1071; Hit@5: 0,7727 ± 0,0911 | 107,77 s | Baja: vectores neuronales | Estudio, Titulación y Centro |

## Elección y límites

Elegimos BM25 (k1=1,5; b=0,75): recupera una evidencia en primera posición en 20 de 22 consultas y entre las cinco primeras en 21 de 22\. Frente al híbrido mejora Hit@1 en una consulta y empata en Hit@5, sin combinar dos sistemas. Las tres variantes de k1 y b (0,8/0,75; 2,0/0,75; 1,5/0,25) empatan con la configuración inicial: 20/22 en Hit@1. Son pruebas de sensibilidad, no mejoras ni evidencia de que hayamos encontrado parámetros óptimos. Conservamos k1=1,5 y b=0,75. Los tiempos de la tabla corresponden a la ejecución de Colab del 03/12/2026, dependen de la máquina y no equivalen a latencia por consulta; las variantes limpias no incluyen la carga del encoder. El docente obtuvo 111 s para MiniLM frente a 438 s de nuestra ejecución anterior.

Con una sola partición, el cero original no mide incertidumbre. Aplicamos 2.000 remuestreos de las 22 consultas con semilla 42 (filas 36–45). El intervalo percentil del 95 % de Hit@1 es \[0,7727; 1,0000\] para BM25 y \[0,7273; 1,0000\] para el híbrido. La diferencia pareada es 0,0455, con intervalo \[0; 0,1364\]: incluye cero y no permite afirmar superioridad estadística. Elegimos BM25 por rendimiento observado, simplicidad y explicabilidad.

**Hipótesis:** los nombres de ciclos, centros y términos específicos favorecen la coincidencia léxica de BM25; la ablación en desarrollo respalda esta hipótesis: retirar Estudio/Titulación reduce Hit@1 en 40,91 puntos y retirar Denominación Centro en 27,27; salidas y acceso reducen 18,18 y 9,09 puntos. Familia, nivel y modalidad no muestran caída individual en estas consultas. No implica causalidad. Las siete mediciones están documentadas en las filas 29–35 de registro.csv, con sus tiempos reales de ejecución.

**MiniLM:** al eliminar códigos y etiquetas repetidas, Hit@1 aumenta del 18,18 % al 40,91 % con ubicación y al 50,00 % con texto reducido (filas 46–49). El docente obtuvo 63,64 % usando solo Estudio y Centro; nuestra variante incluye Titulación y no es idéntica. Su análisis apunta a fichas muy similares entre sí, no a un fallo del código. No concluimos que los embeddings no sirvan: la representación del texto condiciona su rendimiento. Las variantes cortas pierden información de acceso y salidas y se han probado únicamente en desarrollo.

**Uso de IA:** utilizamos asistencia de IA para generar código de comparación y registro; revisamos las métricas, adaptamos la evaluación a recuperación de documentos e incorporamos el remuestreo y la limpieza del texto; contrastamos sus resultados con las ejecuciones y el informe docente.

## Resultado en test

Con el candidato fijado obtenemos Hit@1 de 53,57 % (15/28), Hit@5 de 82,14 % (23/28) y Completa@5 de 71,43 % (20/28). La caída de Hit@1 frente a desarrollo es de 37,34 puntos. La revisión del método del docente (03/12/2026, 13:55) identifica un sesgo de diseño: 12 de las 22 consultas evaluables de desarrollo copian literalmente el ciclo y el centro. Las 12 preguntas nuevas se añadieron después de evaluar el test de S14; no comparten preguntas exactas, evidencias ni centros asociados a las evidencias con el test.

| Bloque | Hit@1 desarrollo | Hit@1 test |
| :---- | ----: | ----: |
| Directa · oferta de centro | 12/12 | 5/12 |
| Directa · ficha del título | 5/6 | 6/8 |
| Varias fuentes | 3/4 | 4/8 |
| Total | 20/22 | 15/28 |

Sin las 12 consultas copiadas obtenemos 8/10 (80 %) en desarrollo. Según la auditoría docente, cinco de los 13 fallos se relacionan con cursos escritos en letra frente a ordinales numéricos, cinco con la confusión entre oferta y ficha del título, dos con evidencias demasiado específicas y uno con otro curso del mismo ciclo y centro. P01 y P07 podrían responderse con el documento recuperado aunque Hit@1 los penalice. No modificamos las métricas históricas. La auditoría también muestra que BM25 recupera documentos en las 12 consultas sin respuesta o de engaño; no hemos evaluado la abstención. La comparación adicional de sistemas en test es del docente y no la utilizamos para seleccionar ni ajustar el candidato. Recomendamos BM25 como recuperador, no como garantía de respuestas correctas. No reajustamos el candidato con el test.

En S14 fijamos como umbral 36/40 respuestas completas y fundamentadas. En S15 evaluamos solo la recuperación (Hit@1, Hit@5 y Completa@5) porque aún no hay generador de respuestas. En S16 retomaremos la evaluación de respuestas completas, incluidas las 12 consultas originales sin respuesta o de engaño, y reservaremos preguntas nuevas para la medida final independiente. El test original ya se utilizó en S14 y S15.

### Reproducibilidad en dos entornos (03/12/2026, ejecución histórica)

Comparamos los cuadernos ejecutados y los registros de Google Colab y Visual Studio Code en Windows. Las 24 celdas de código de cada cuaderno tienen contador de ejecución y no contienen salidas de error. Coinciden las 49 filas en identificador, responsable, modelo, hiperparámetros, huella del corpus, semilla, métrica, valor y desviación. Las fechas, los tiempos y las notas del entorno pueden diferir. El test reproduce Hit@1 \= 0,535714, Hit@5 \= 0,821429 y Completa@5 \= 0,714286. No usamos esta repetición para ajustar el candidato.

| Dependencia | Colab | Windows |
| :---- | :---- | :---- |
| Python | 3.13.18 | 3.13.17 |
| NumPy | 2.4.6 | 2.3.5 |
| pandas | 2.2.3 | 2.2.3 |
| scikit-learn | 1.6.1 | 1.8.0 |
| sentence-transformers | 5.7.0 | 5.7.0 |
| torch | 2.14.1+cpu | 2.14.1 |

&nbsp;

| Prueba MiniLM | Colab | Windows |
| :---- | ----: | ----: |
| 128 tokens | 367,90 s | 94,03 s |
| 256 tokens | 407,15 s | 110,97 s |
| Texto limpio con ubicación | 133,31 s | 35,27 s |
| Texto limpio reducido | 107,77 s | 22,02 s |

Los tiempos dependen del equipo y de la carga del modelo. La coincidencia de resultados con versiones distintas aporta evidencia de reproducibilidad, pero no demuestra una instalación limpia de todas las versiones fijadas en requirements.txt. Las evidencias con esos nombres se actualizaron posteriormente a V4; conservamos el registro de Colab y el modelo candidato.

### Reejecución V3 (04/12/2026)

Ejecutamos las 25 celdas de código sin salidas de error. La comprobación de separación devuelve 24 preguntas de desarrollo y 40 de test, sin coincidencias exactas ni evidencias compartidas; los 15 y 17 centros asociados a evidencias tampoco coinciden. Las 49 filas del nuevo registro coinciden con las ejecuciones anteriores en métricas, desviaciones, hiperparámetros, responsables, semilla y huella del corpus. Los tiempos de la tabla anterior son históricos; los de V3 se conservan en `registro.csv`. No modificamos el candidato ni utilizamos el test para ajustarlo.

### Ablación completa de los campos de oferta (V4, 04/12/2026)

Repetimos la ablación retirando individualmente cada uno de los diez campos de los 2.751 documentos de oferta y manteniendo intactas las 163 fichas informativas. Reconstruimos el índice BM25 con k1=1,5 y b=0,75 en cada prueba y medimos únicamente las 22 consultas evaluables de desarrollo. La referencia es 20/22 en Hit@1 y 21/22 en Hit@5. Las comprobaciones automáticas verifican que las fichas no cambian y que el campo retirado desaparece de la oferta.

| Campo eliminado | Hit@1 | Hit@5 | Caída Hit@1 (pp) | Caída Hit@5 (pp) |
| :---- | ----: | ----: | ----: | ----: |
| CodigoCentro | 20/22 | 21/22 | 0,00 | 0,00 |
| CodigoEstudio | 20/22 | 21/22 | 0,00 | 0,00 |
| DenominacionCentro | 14/22 | 16/22 | 27,27 | 22,73 |
| Isla | 20/22 | 21/22 | 0,00 | 0,00 |
| Municipio | 19/22 | 21/22 | 4,55 | 0,00 |
| Nivel | 20/22 | 21/22 | 0,00 | 0,00 |
| Familia | 20/22 | 21/22 | 0,00 | 0,00 |
| Estudio | 11/22 | 20/22 | 40,91 | 4,55 |
| Modalidad | 20/22 | 21/22 | 0,00 | 0,00 |
| CursoEscolar | 20/22 | 21/22 | 0,00 | 0,00 |

Estudio y Denominación Centro sostienen la mayor parte del rendimiento observado; Municipio aporta una consulta en Hit@1. Ningún campo retirado individualmente mejora las métricas en desarrollo. Decidimos conservar los diez campos, porque estas 22 consultas no permiten concluir que los campos sin caída sean prescindibles y el curso escolar, la modalidad y la ubicación son relevantes para orientar al usuario. No modificamos el candidato.

Las filas 50–69 registran las 20 mediciones, con desviación bootstrap de 2.000 remuestreos, semilla 42 y tiempo compartido por las dos métricas de cada prueba. Las siete ablaciones anteriores (29–35) se conservan como análisis complementario de todo el corpus, no como sustituto de la ablación de oferta. Las 20 mediciones nuevas coinciden con la auditoría docente del 03/12/2026 a las 19:50.

El gráfico `explicacion_modelo.png` muestra las caídas de ambas métricas. En `recuperacion_por_tipo.png` observamos 14 recuperaciones de oferta y 8 de fichas en Top-1, y 77 de oferta y 33 de fichas en Top-5 (110 posiciones recuperadas, no necesariamente documentos únicos).

Ejecutamos las 26 celdas de V4 sin salidas de error. Las primeras 49 filas coinciden con V3 en métricas, desviaciones, hiperparámetros, responsables, semilla y huella del corpus; el registro definitivo contiene 69 filas. El 04/12/2026 ejecutamos también V4 en Windows desde un entorno virtual nuevo. Las 26 celdas no contienen salidas de error y las 69 filas coinciden con Colab en métricas, desviaciones, hiperparámetros, responsables, semilla y huella del corpus. El código de ambos cuadernos es idéntico. Windows registra Python 3.13.17, NumPy 2.4.6, Pandas 2.2.3 y scikit-learn 1.6.1. No disponemos de un listado completo de versiones instaladas. Las evidencias de Windows corresponden ahora a V4. No repetimos las ablaciones sobre test ni utilizamos la auditoría docente para elegir otra configuración.

## Revisión con la rúbrica

**Revisado por:** Jukeiza  · **Fecha:** 03/12/2026

Propuesta de actualización de la valoración original a partir de las nuevas evidencias.

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
| :---- | :---- | :---- |
| Corrección técnica | 4 | Hemos comparado los modelos en la misma partición, realizado siete ablaciones complementarias y diez ablaciones de oferta con Hit@1 y Hit@5, calculado intervalos bootstrap y probado dos variantes de MiniLM con texto limpio. |
| Reproducibilidad | 4 | Hemos ejecutado las 24 celdas de código en Colab y Windows sin errores registrados y comprobado que coinciden las métricas y desviaciones de las 49 filas, las huellas del corpus y las tres métricas de test. V4 añade 20 mediciones y reproduce las 69 filas en Colab y Windows, con 26 celdas sin salidas de error en ambos entornos. |
| Análisis y comunicación al cliente | 4 | Hemos justificado la elección de BM25 considerando su rendimiento, coste y explicabilidad, contrastando nuestra hipótesis mediante ablaciones, bootstrap, limpieza del texto y el análisis de la caída en test. |
| IA responsable | 3 | Hemos documentado el uso de IA como herramienta de apoyo, comprobado los resultados mediante ejecuciones reales y analizado las limitaciones del modelo.&nbsp; |

**Lo primero que mejoraríamos:** reescribir P01–P12 en lenguaje natural, normalizar cursos y siglas, distinguir oferta y ficha del título, admitir evidencias equivalentes por centro, estudiar abstención con al menos 8–10 consultas sin respuesta en desarrollo y probar BM25 \+ MiniLM limpio. Evaluaremos respuestas con citas sobre preguntas nuevas reservadas en S16.
