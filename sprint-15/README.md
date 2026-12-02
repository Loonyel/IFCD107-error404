# OrientaFP Canarias · Error404

**Brief:** 3 Asistente FP · **Curso:** IFCD107 · Especialista en IA · **Defensa:** día 2 del Sprint 17

## 1. El problema en 3 líneas

- **Pregunta de negocio:** ¿Podemos crear un asistente que responda a dudas para que una persona interesada pueda elegir qué ciclos vale la pena considerar?  
- **Decisión que apoya y para quién:** Alumnado, familias y orientadores: localizar ciclos, centros y modalidades y consultar requisitos y salidas profesionales; no decide admisiones.  
- **Métrica de éxito:** negocio: reducir de 3,18 a 1,59 minutos (50 %; ocho búsquedas manuales, media de 190,625 s) · técnica: 36/40 respuestas completas y fundamentadas (90 %) · baseline: TF-IDF + coseno, Hit@1 de desarrollo 11/12 (91,67 %)

## 2. Resultados en una tabla

| Modelo | Métrica principal (validación) | Métrica en test | Tiempo | Notas |
| :---- | :---- | :---- | :---- | :---- |
| Baseline (TF-IDF + coseno) | Hit@1: 11/12 (91,67 %) | Hit@1: 13/28 (46,43 %); Hit@5: 19/28 (67,86 %) | 3,82 s (cuaderno completo, Linux) | Corpus de 2.914 documentos; 12 preguntas sin respuesta/adversariales no evaluables como respuestas por el recuperador. Test ya consultado: reservar otro independiente si se usa para mejorar el modelo. |
| TF-IDF (1,2) | Hit@1: 81,82 %; Hit@5: 90,91 % | — | 0,52 s | Desarrollo ampliado (22 consultas evaluables). |
| Híbrido TF-IDF + BM25 (25/75) | Hit@1: 86,36 %; Hit@5: 95,45 % | — | 4,14 s | Combina puntuaciones de ambos recuperadores. |
| MiniLM multilingüe (128 tokens) | Hit@1: 18,18 %; Hit@5: 45,45 % | — | 438,04 s | Embeddings en CPU; mayor coste. |
| **Candidato final: BM25** | Hit@1: 90,91 %; Hit@5: 95,45 %; Completa@5: 90,91 % | Hit@1: 53,57 %; Hit@5: 82,14 %; Completa@5: 71,43 % | 2,27 s | k1=1,5; b=0,75. Seleccionado con desarrollo. |

En S15 ampliamos desarrollo a 24 preguntas (22 evaluables). El baseline sobre esta misma partición obtiene Hit@1 de 72,73 % y Hit@5 de 86,36 % en 0,80 s. Los tiempos de S15 corresponden a pruebas individuales, no a latencia por consulta. Registramos 14 ejecuciones y siete ablaciones (35 filas, cuatro integrantes). No comparamos directamente el desarrollo de S14 con el ampliado ni damos por equivalente el test del informe anterior sin verificar su versión. Las métricas de recuperación no equivalen a respuestas completas correctas.

La ablación en desarrollo muestra caídas de Hit@1 de 40,91 puntos al retirar Estudio/Titulación, 27,27 al retirar DenominacionCentro, 18,18 al retirar Salidas profesionales y 9,09 al retirar Requisitos de acceso. Familia, Nivel y Modalidad no muestran caída individual en estas consultas.

*(Detalle en `sprint-15/registro.csv` y `sprint-15/justificacion_candidato.md`; la memoria técnica corresponde al S16.)*

## 3. Estructura del repositorio

```
.                              # raíz del repositorio del equipo (ifcd107-equipo-…)
├── README.md                  # este archivo (la puerta de entrada)
├── requirements.txt           # versiones fijas
├── sprint-14/                 # definición y punto de partida
│   ├── ficha_proyecto.md
│   ├── plan_datos_licencias.md   # fuente, licencia, cómo descargar los datos
│   ├── 01_eda.ipynb
│   ├── 02_baseline.ipynb
│   ├── backlog_y_sprints.md
│   ├── riesgos_eticos.md
│   ├── descargar_datos.py     # solo si no subís los datos
│   └── scrum/
│       ├── tablero_sprint14.md
│       └── planning_sprint14.md
├── sprint-15/                 # experimentos
│   ├── registro.csv           # registro de experimentos
│   ├── 03_modelos.ipynb
│   ├── justificacion_candidato.md
│   ├── requirements.txt
│   ├── preguntas_desarrollo.csv  # versión ampliada de 24 preguntas
│   ├── modelo_candidato.joblib, metadatos.json, explicacion_modelo.png
├── sprint-16/                 # entrega final
│   ├── README.md              # versión final de este README
│   ├── notebooks/04_evaluacion.ipynb
│   ├── demostrador/           # logica.py, app.py, tests/, requirements.txt
│   └── docs/                  # memoria_tecnica.pdf, model_card.md, riesgos_eticos.md, demo.mp4 (si pesa poco)
└── sprint-17/                 # defensa
    └── presentacion_defensa.pdf, plantilla_storytelling.md
```

*(Cada `sprint-NN/` lleva además una hoja `autoevaluacion_nombre.md` por persona. La coevaluación confidencial del anexo B **no se sube**: se entrega al docente.)*

## 4. Cómo reproducirlo (pasos exactos)

**Requisitos:** Python 3.13.5 en S14 y 3.13.18 en S15 · Linux / Google Colab · GPU: no necesaria para baseline, BM25 ni las pruebas MiniLM ejecutadas en CPU

```sh
git clone [url-del-repositorio]
cd [carpeta]
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python sprint-14/descargar_datos.py --solo-verificar   # verifica las copias originales locales (1,59 s medidos)
# Coloca los cuatro CSV originales, corpus_fp_canarias_ampliado.csv, informacion_fp_oficial.csv,
# mapa_ensenanzas_fichas.csv, control_consolidacion.json y preguntas_desarrollo.csv en sprint-14/.
# Abre los cuadernos con directorio de trabajo sprint-14/ (en Colab, sube esos archivos al entorno).
# El script no reconstruye las fichas ampliadas; usa las copias consolidadas y las evidencias de revisión.
# después, ejecuta los cuadernos en orden: sprint-14/01_eda.ipynb, sprint-14/02_baseline.ipynb,
# sprint-15/03_modelos.ipynb (ver instrucciones de S15 abajo).
# sprint-16/notebooks/04_evaluacion.ipynb cuando esté disponible.
```

Tiempo total medido del Sprint 14 con datos locales y dependencias instaladas: 13,64 s (0,23 minutos): verificación 1,59 s, EDA 8,23 s y baseline 3,82 s. Una ejecución por etapa en Linux con Python 3.13.5, incluyendo arranque de los cuadernos. No incluye descarga, instalación, preparación inicial de fichas ni sprints posteriores.. **Semilla fija:** `SEMILLA = 42` (definida en la primera celda de cada cuaderno).
### Reproducción del Sprint 15

Instalamos las dependencias de `sprint-15/requirements.txt` en un entorno separado del S14. Abrimos `03_modelos.ipynb` con directorio de trabajo `sprint-15/` (o subimos los archivos a Colab). Conservamos las 12 preguntas originales de S14 y utilizamos la versión ampliada de 24 preguntas en S15. El cuaderno busca los datos en el directorio actual o en `../sprint-14/`.

| Archivo de entrada | SHA-256 |
| --- | --- |
| `corpus_fp_canarias_ampliado.csv` | `be86c43d3f3604ff07fafebb13acba86a2899f19af6cf1eea4d0099445e9765f` |
| `preguntas_desarrollo.csv` (24 preguntas) | `6791cb2ea71fe6a85b3064819d7e81f31b2d658bd94197b3f3a37ecb1cfbae26` |
| `set_preguntas.csv` (40 preguntas, versión corregida) | `fe081a5ae082ead0158a4fa1a33b38a852503e3830feb3e725cab59ce2f240f1` |

Para reproducir los experimentos usamos una copia de trabajo, sin sobrescribir los entregables definitivos. El cuaderno solicita los nombres de quienes ejecutan las pruebas y MiniLM requiere descargar sus pesos en la primera ejecución. El registro se reinicia al ejecutar desde el principio. Para revisar el candidato ya evaluado conservamos `metadatos.json` y `modelo_candidato.joblib`; no repetimos el test para ajustar el modelo. El apartado 18 permite registrar las ablaciones únicamente sobre desarrollo.

**Tiempo medido en S15:** 892,49 s en las 14 ejecuciones (14,87 min) y 2,99 s en las siete ablaciones registradas. Sumamos cada ejecución una sola vez, aunque tenga dos métricas. No es el tiempo total del cuaderno ni incluye instalación, evaluación final y otras tareas.

### Prueba de descarga en directo (30/11/2026)

Ejecutamos el script `descargar_datos.py` desde Google Colab utilizando una carpeta vacía.

| Archivo | Filas | SHA-256 |
| --- | ---: | --- |
| centros.csv | 1.472 | Correcto |
| ensenanzas-autorizadas-por-centro.csv | 14.138 | Correcto |
| ensenanzas-impartidas-por-centro.csv | 18.324 | Correcto |
| servicios-complementarios-por-centro.csv | 972 | Correcto |
| **Total** | **34.906** | **4/4 correctos** |

**Tiempo real de descarga y verificación:** 3,532 segundos.

La ejecución finalizó sin errores y generó un registro JSON como evidencia de reproducibilidad.

## 5. Cómo lanzar el demostrador

```sh
cd sprint-16/demostrador
streamlit run app.py               # o: uvicorn api:app --reload
```

Se abre en [http://localhost:8501](http://localhost:8501). **Plan B:** vídeo en `sprint-16/docs/demo.mp4` \[o enlace\]. **Qué probar:** Ejemplos previstos (demostrador aún no implementado): «¿Dónde estudiar DAW en Tenerife?» (centros y curso con citas); «¿Qué requisitos tiene Farmacia y Parafarmacia?» (vías de acceso, sin garantizar plaza); «¿Qué salidas tiene Educación Infantil?» (ocupaciones con fuente).. **Entradas que no admite y qué mensaje muestra:** Ejemplo previsto: pedir una tasa de empleo no disponible o inventar una fuente; debe indicar que no dispone de evidencia suficiente, sin inventar datos.

## 6. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
| :---- | :---- | :---- | :---- |
| Cuatro CSV originales: centros, enseñanzas autorizadas, impartidas y servicios complementarios | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) y [condiciones del portal](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) | Incluidos en ZIP local; |
| Fichas TodoFP | [TodoFP](https://www.todofp.es/que-estudiar/familias-profesionales.html) | [Aviso legal propio](https://www.todofp.es/comunes/aviso-legal.html); redistribución sujeta a sus condiciones | Incluidas en corpus local;&nbsp; |
| Normativa FP Adaptada y cualificaciones | [BOC](https://www.gobiernodecanarias.org/boc/2025/046/918.html) y [BOE](https://www.boe.es/) | Resúmenes propios de textos normativos con cita; no se atribuye CC BY automáticamente | Incluidos en corpus local; |

**No hay datos personales** **en el repositorio:** No podemos afirmar su ausencia en todos los archivos. Los CSV originales pueden contener contactos o titulares identificables; excluimos contactos innecesarios del corpus y no solicitaremos ni persistiremos datos personales de usuarios.

## 7. IA responsable (resumen)

- **Clasificación de riesgo (AI Act):** limitado (clasificación preliminar de chatbot informativo con obligaciones de transparencia). Datos personales: posibles en fuentes originales y consultas; no previstos en corpus..  
- **Principales riesgos y medidas:** Oferta histórica: mostrar curso y advertir vigencia. Alucinaciones y engaños: citar fuentes y abstenerse sin evidencia. Cobertura desigual y limitaciones de las fichas: comunicar límites y revisar por isla y tipo de pregunta. Privacidad: no solicitar ni guardar datos personales.. Detalle en `sprint-16/docs/riesgos_eticos.md` y `sprint-16/docs/model_card.md`.  
- **Limitaciones y usos no permitidos:** No garantiza admisión, empleo ni vigencia de la oferta; no sustituye orientación profesional. Oferta 2025/26 y fichas consultadas en noviembre de 2026; 154 fichas ordinarias sin revisión individual. No inventar fuentes ni tratar datos sensibles..  
- **Uso de IA:** Hemos pedido ayuda a la IA para preparar código, cuadernos, contraste de fichas, documentación y preguntas. Fran verificó CC BY 4.0 de los cuatro CSV originales; se documentaron las condiciones propias de TodoFP, BOE y BOC. Registramos ocho tiempos manuales y adaptamos el corpus y las preguntas. En S15 utilizamos IA para preparar código de comparación y registro, contrastamos las métricas y adaptamos la evaluación a recuperación documental. BM25 obtiene Hit@1 de 53,57 % en test; no garantiza respuestas correctas. Las condiciones de redistribución de las fichas se detallan en el plan de datos.

## 8. Equipo y contribuciones

| **Persona** | **Roles (S14 / S15 / S16)** | **Contribución principal (enlaces a commits / PR)** |
| --- | --- | --- |
| Eli | Scrum Master / Técnico / Datos | Coordinación del sprint; `docs: definir la ficha del proyecto y los objetivos` · `docs: organizar el backlog y la planificación del sprint` · `docs: coordinar y revisar los entregables del equipo` |
| Jukeiza | Técnico / Datos / IA responsable | Desarrollo técnico del EDA y baseline; `feat: implementar el análisis exploratorio de datos` · `feat: desarrollar el baseline TF-IDF` · `exp: calcular las métricas de evaluación inicial` |
| Fran | Datos / IA responsable / Scrum Master | Verificación de licencias, consolidación del corpus, preparación de preguntas y prueba de descarga; `data: recopilar, limpiar y consolidar las fuentes oficiales` · `data: ampliar el corpus de FP` · `docs: verificar fuentes y licencias` · `data: preparar y corregir las preguntas de evaluación` · `feat: implementar y verificar el script de descarga de datos` |
| Eva | IA responsable / Scrum Master / Técnico | Gestión del registro de riesgos; `docs: elaborar el registro de riesgos éticos` · `docs: justificar la clasificación RGPD y AI Act` · `docs: definir las medidas de mitigación y privacidad` |

**Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`). **Todas las personas** deben tener commits propios.

## 9. Evidencias de metodología

- **Tablero:** [Tablero Scrum del Sprint 14](sprint-14/scrum/tablero_sprint14.md).
- **Backlog:** [backlog_y_sprints.md](sprint-14/backlog_y_sprints.md). Hemos organizado el trabajo mediante Scrum, con asignación y rotación de roles.
- **Planning:** [Sprint Planning del Sprint 14](sprint-14/scrum/planning_sprint14.md).
- **Review:** el docente ha validado S14 y ha indicado continuar con S15.
- **Retrospectiva:**

## 10. Créditos y licencia del código

**Datos:**

- Gobierno de Canarias, Centros educativos de Canarias, oferta 2025/26, [fuente](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hemos filtrado, limpiado, unido y transformado los datos.
- Ministerio de Educación, Formación Profesional y Deportes, TodoFP, consulta 26/11/2026, [aviso legal propio](https://www.todofp.es/comunes/aviso-legal.html).
- BOC y BOE, resúmenes normativos con cita.

Proyecto independiente, sin respaldo institucional.

Detalle en [plan_datos_licencias.md](sprint-14/plan_datos_licencias.md).

**Librerías principales:**

- pandas 2.2.3
- numpy 2.3.5
- scikit-learn 1.8.0
- matplotlib 3.10.8

Versiones de S14 según `requirements.txt`.

**Librerías principales de S15:** numpy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, scipy 1.16.3, joblib 1.6.0 y matplotlib 3.10.0, según `metadatos.json`. También utilizamos sentence-transformers, torch e IPython, recogidas en `sprint-15/requirements.txt`.

**Licencia del código:** [MIT / propia].

## Revisión con la rúbrica

**Revisado por:** Jukeiza  · **Fecha:** 03/12/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
| :---- | :---- | :---- |
| Corrección técnica | 3 | Hemos comparado 14 configuraciones con la misma partición, comprobado las fugas de datos, seleccionado BM25 mediante validación y realizado siete pruebas de ablación.&nbsp; |
| Reproducibilidad | 3 | Hemos comprobado el registro de 35 filas con la participación de los cuatro integrantes, las semillas, las versiones, los hashes y los tiempos de ejecución.&nbsp; |
| Análisis y comunicación al cliente | 4 | Hemos justificado la elección de BM25 considerando su rendimiento, coste y explicabilidad, contrastando nuestra hipótesis mediante las pruebas de ablación.&nbsp; |
| IA responsable | 3 | Hemos documentado el uso de IA como herramienta de apoyo, comprobado los resultados mediante ejecuciones reales y analizado las limitaciones del modelo.&nbsp; |

**Lo primero que mejoraríamos:** ampliar el análisis de los errores de recuperación para entender por qué disminuye el rendimiento entre validación y test, mejorando así la fiabilidad de las respuestas del asistente.&nbsp;