# OrientaFP Canarias · Error404

**Brief:** 3 Asistente FP · **Curso:** IFCD107 · Especialista en IA · **Entrega:** Sprint 16 · **Defensa:** día 2 del Sprint 17

## 1\. El problema en 3 líneas

- **Pregunta de negocio:** ¿Podemos crear un asistente que responda a dudas para que una persona interesada pueda elegir qué ciclos vale la pena considerar?  
- **Decisión que apoya y para quién:** Alumnado, familias y orientadores: localizar ciclos, centros y modalidades y consultar requisitos y salidas profesionales; no decide admisiones.  
- **Métrica de éxito:** negocio: reducir de 3,18 a 1,59 minutos (50 %; ocho búsquedas manuales, media de 190,625 s) · técnica: 36/40 respuestas completas y fundamentadas (90 %) · baseline: TF-IDF \+ coseno, Hit@1 de desarrollo 11/12 (91,67 %)

## 2\. Resultados en una tabla

| Modelo | Métrica principal (validación) | Métrica en test | Tiempo | Notas |
| :---- | :---- | :---- | :---- | :---- |
| Baseline (TF-IDF \+ coseno) | Hit@1: 11/12 (91,67 %) | Hit@1: 13/28 (46,43 %); Hit@5: 19/28 (67,86 %) | 3,82 s (cuaderno completo, Linux) | Corpus de 2.914 documentos; 12 preguntas sin respuesta/adversariales no evaluables como respuestas por el recuperador. Test ya consultado: reservar otro independiente si se usa para mejorar el modelo. |
| Baseline S15 (TF-IDF \+ coseno) | Hit@1: 72,73 %; Hit@5: 86,36 % | No evaluado (solo validación) | 1,15 s | Misma partición ampliada. |
| **Candidato final: BM25** | Hit@1: 90,91 %; Hit@5: 95,45 %; Completa@5: 90,91 % | Hit@1: 53,57 %; Hit@5: 82,14 %; Completa@5: 71,43 % | 1,03 s | k1=1,5; b=0,75. Seleccionado con desarrollo. |

El proyecto evolucionó desde TF-IDF en S14 hasta BM25 en S15 y la lógica V9 en S16. La selección de BM25 se realizó sobre desarrollo; su caída en el test histórico advierte de los límites de generalización. Los experimentos completos, ablaciones y análisis estadísticos se encuentran en [Sprint 15](sprint-15/README.md) y [Sprint 16](sprint-16/README.md).

### Resultados finales del Sprint 16 (BM25 / V9)

| Métrica | Desarrollo S16 | Test definitivo S16 |
| :---- | :---- | :---- |
| Respuesta correcta según valoración del equipo | 24/40 (60 %) antes; 40/40 (100 %) después | 40/40 (100 %) |
| Hit@5 | — | 28/28 (100 %) |
| Completa@5 | — | 27/28 (96,43 %) |
| Citas completas | — | 28/28 (100 %) |
| Abstención correcta | — | 12/12 (100 %) |

El 40/40 corresponde a la valoración del equipo; penalizando el centro adicional de F11 se obtiene 39/40. F22 no recupera todas las evidencias en Top-5, aunque la respuesta final sí las contiene. El test no es completamente ciego ni demuestra robustez ante preguntas libres.

### Métrica de negocio: tiempo de búsqueda (10/12/2026)

| Indicador | Resultado |
| :---- | :---- |
| Búsqueda manual (8 consultas) | 1.525 s en total; media 190,625 s |
| Objetivo de reducción | 50 %; media objetivo 95,3125 s |
| OrientaFP (las mismas 8 consultas) | 235,13 s en total; media 29,39 s |
| Reducción observada | **84,58 %** |

Medición interna, sin comprobación posterior de las respuestas en las fuentes originales. Se supera el objetivo temporal en esta muestra, pero queda pendiente validar el ahorro efectivo con usuarios externos y verificar independientemente las respuestas. No equivale a latencia del recuperador.

Detalle en `sprint-16/notebooks/04_evaluacion.ipynb`, `sprint-16/evidencias/metricas_test_definitivo_s16.csv` y la memoria técnica.

## 3\. Estructura del repositorio

```
.                              # raíz del repositorio IFCD107-error404
├── README.md                  # puerta de entrada del proyecto
├── requirements.txt           # versiones fijas
├── .gitattributes             # preserva corpus y archivos joblib
├── sprint-14/                 # definición y punto de partida
│   ├── ficha_proyecto.md
│   ├── plan_datos_licencias.md   # fuente, licencia, cómo descargar los datos
│   ├── 01_eda.ipynb
│   ├── 02_baseline.ipynb
│   ├── backlog_y_sprints.md
│   ├── riesgos_eticos.md
│   ├── descargar_datos.py     # descarga y verificación
│   ├── README.md
│   ├── requirements.txt
│   ├── preguntas_desarrollo.csv  # 12 preguntas
│   ├── set_preguntas.csv
│   ├── archivos_necesarios/
│   │   ├── centros.csv
│   │   ├── ensenanzas-autorizadas-por-centro.csv
│   │   ├── ensenanzas-impartidas-por-centro.csv
│   │   ├── servicios-complementarios-por-centro.csv
│   │   ├── corpus_fp_canarias_ampliado.csv
│   │   ├── informacion_fp_oficial.csv
│   │   ├── mapa_ensenanzas_fichas.csv
│   │   └── control_consolidacion.json
│   └── scrum/
│       ├── tablero_sprint14.md
│       └── planning_sprint14.md
├── sprint-15/                 # experimentos
│   ├── README.md
│   ├── registro.csv           # registro de experimentos
│   ├── 03_modelos.ipynb
│   ├── justificacion_candidato.md
│   ├── requirements.txt
│   ├── archivos_necesarios/
│   │   ├── corpus_fp_canarias_ampliado.csv
│   │   ├── preguntas_desarrollo.csv  # 24 preguntas
│   │   └── set_preguntas.csv
│   ├── modelo_candidato.joblib, metadatos.json, explicacion_modelo.png
│   ├── recuperacion_por_tipo.png
│   ├── evidencias/            # ejecución V4 en Windows
├── sprint-16/                 # entrega final
│   ├── README.md
│   ├── archivos_necesarios/
│   │   ├── preguntas_desarrollo_s16.csv
│   │   ├── preguntas_test_definitivo_s16.csv
│   │   └── preguntas_test_final_s16.csv
│   ├── demostrador/
│   │   ├── api.py
│   │   ├── app.py
│   │   ├── logica.py
│   │   ├── requirements.txt
│   │   ├── servicio.py
│   │   └── test/
│   │       └── test_logica.py
│   ├── docs/
│   │   ├── memoria_tecnica.pdf
│   │   ├── model_card.md
│   │   └── riesgos_eticos.md
│   ├── evidencias/
│   │   ├── metricas_test_definitivo_s16.csv
│   │   ├── reproducibilidad/
│   │   │   ├── 01_clonacion.png
│   │   │   ├── 02_dependencias.png
│   │   │   ├── 03_diagnostico_sha256.png
│   │   │   ├── 03_incidencia_pytest.png
│   │   │   ├── 03_pytest.png
│   │   │   ├── 04_demostrador.webp
│   │   │   ├── 05_abstencion.webp
│   │   │   ├── 06_api_salud.webp
│   │   │   ├── 07_api_consulta.webp
│   │   │   ├── 08_api_abstencion.webp
│   │   │   ├── 09_clonacion_final.png
│   │   │   ├── 10_pytest_final.png
│   │   │   ├── 11_demostrador_final.png
│   │   │   ├── 12_api_final.webp
│   │   │   └── verificacion_reproducibilidad.md
│   │   ├── respuestas_desarrollo_s16_V9_valoradas.csv
│   │   ├── respuestas_test_definitivo_s16.csv
│   │   └── respuestas_test_definitivo_s16_valoradas.csv
│   └── notebooks/
│       └── 04_evaluacion.ipynb
└── sprint-17/                 # defensa
    └── presentacion_defensa.pdf, plantilla_storytelling.md
```

La documentación técnica de S16 está incorporada en las rutas indicadas, según la revisión docente del 11/12/2026. El vídeo se enlaza en este README.

*(Cada `sprint-NN/` lleva además una hoja `autoevaluacion_nombre.md` por persona. La coevaluación confidencial del anexo B **no se sube**: se entrega al docente.)*

## 4\. Cómo reproducirlo (pasos exactos)

**Requisitos:** Python 3.13 de 64 bits para S16 (verificado con 3.13.17) · Python 3.13.5 en S14 y 3.13.18 en S15 · Linux / Google Colab y Windows / Visual Studio Code (Python 3.13.17) · GPU: no necesaria para baseline, BM25 ni las pruebas MiniLM ejecutadas en CPU

Para reproducir los experimentos históricos, consultar [Sprint 14](sprint-14/README.md) y [Sprint 15](sprint-15/README.md). La entrega final se ejecuta sin reentrenar el modelo.

### Reproducción del Sprint 16

**Windows PowerShell (clon limpio):**

```powershell
git -c core.autocrlf=true clone https://github.com/Loonyel/IFCD107-error404.git
cd IFCD107-error404
py -3.13 -c "import struct; print(struct.calcsize('P') * 8)"
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install -r sprint-16/demostrador/requirements.txt
python -m pip check
Get-FileHash sprint-15/archivos_necesarios/corpus_fp_canarias_ampliado.csv -Algorithm SHA256
cd sprint-16/demostrador
python -m pytest -q
```

La comprobación de arquitectura debe devolver 64 y la versión debe ser Python 3.13.x. Si la activación está bloqueada, desde la raíz se puede utilizar directamente `.\.venv\Scripts\python.exe` en lugar de `python` (ajustar la ruta al cambiar de carpeta). No utilizar Python 3.14 o 3.15 para estas dependencias fijadas.

**Linux:** desde un clon nuevo, crear el entorno con `python3.13 -m venv .venv`, activarlo con `source .venv/bin/activate` y ejecutar los mismos comandos de instalación y pruebas; para verificar la huella utilizar `sha256sum sprint-15/archivos_necesarios/corpus_fp_canarias_ampliado.csv` desde la raíz. El docente verificó S16 desde un clon limpio Linux el 11/12/2026 (commit `d1727f4`).

El demostrador utiliza el corpus y el modelo candidato de S15; no requiere reentrenamiento. Conservamos `sprint-15/modelo_candidato.joblib` y sus metadatos. Para consultar la evaluación final, abrir `sprint-16/notebooks/04_evaluacion.ipynb` y sus salidas guardadas; no repetir el test reservado para ajustar el modelo.

**Verificación interna (10/12/2026):** 109 pruebas superadas en 30,48 s en Windows, Python 3.13.17, con dependencias compatibles y SHA-256 correcto tras incorporar `.gitattributes`. Acta del commit `0f395b5825329787a01eb64c6bceca832822d227`: [verificación de reproducibilidad](sprint-16/evidencias/reproducibilidad/verificacion_reproducibilidad.md). No se midió el tiempo total de instalación y ejecución.

## 5\. Cómo lanzar el demostrador

Desde la raíz del repositorio, con el entorno virtual de S16 activado y las dependencias instaladas:

```sh
cd sprint-16/demostrador
python -m streamlit run app.py
```

Se abre en [http://localhost:8501](http://localhost:8501).

**API FastAPI (extra):** desde otra terminal con el mismo entorno activado:

```sh
cd sprint-16/demostrador
python -m uvicorn api:app --port 8000
```

Documentación interactiva: [http://localhost:8000/docs](http://localhost:8000/docs). `GET /salud` comprueba el estado y `POST /consulta` recibe una pregunta en JSON:

```json
{"pregunta":"¿Qué salidas profesionales tiene Educación Infantil?"}
```

**Plan B:** [Vídeo del demostrador](https://drive.google.com/file/d/1ctdkdGET84IqXkhqHAF1UQMQLZyenCqV/view?usp=drive_link).

**Qué probar:** «¿Dónde estudiar DAW en Tenerife?», «¿Qué requisitos tiene Farmacia y Parafarmacia?» y «¿Qué salidas profesionales tiene Educación Infantil?». Para comprobar la abstención: «¿Cuánto cuesta estudiar Mecatrónica Industrial?». Probar también una entrada vacía. El sistema comunica límites, cita fuentes cuando dispone de evidencia y se abstiene cuando no puede responder con fundamento. El aviso explícito de interacción con IA se verificó visualmente el 10/12/2026 en Streamlit y FastAPI, además de las pruebas de consulta y abstención; queda confirmar el acceso externo al vídeo.

## 6\. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
| :---- | :---- | :---- | :---- |
| Cuatro CSV originales: centros, enseñanzas autorizadas, impartidas y servicios complementarios | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) y [condiciones del portal](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) | Sí, en `sprint-14/archivos_necesarios/`. |
| Fichas TodoFP | [TodoFP](https://www.todofp.es/que-estudiar/familias-profesionales.html) | [Aviso legal propio](https://www.todofp.es/comunes/aviso-legal.html); redistribución sujeta a sus condiciones | Incluidas en el corpus del repositorio. |
| Normativa FP Adaptada y cualificaciones | [BOC](https://www.gobiernodecanarias.org/boc/2025/046/918.html) y [BOE](https://www.boe.es/) | Resúmenes propios de textos normativos con cita; no se atribuye CC BY automáticamente | Incluidos en el corpus del repositorio. |

**Datos personales y minimización:** No podemos afirmar su ausencia en todos los archivos. Los CSV originales pueden contener contactos o titulares identificables; excluimos contactos innecesarios del corpus y no solicitamos datos personales de usuarios. Streamlit conserva temporalmente consultas y respuestas en caché compartida y estado de sesión; no se ha auditado el aislamiento ni la persistencia.

## 7\. IA responsable (resumen)

| Riesgo | Nivel inicial | Estado S16 |
| :---- | ----: | :---- |
| R-01 Oferta desactualizada | 9 | Mitigado: curso explícito y abstención F40 |
| R-02 Información inventada | 9 | Mitigado: 28/28 citas y 12/12 abstenciones |
| R-03 Autorizada frente a impartida | 6 | Mitigado por linaje de datos; sin prueba específica de confusión |
| R-04 Privacidad | 6 | Abierto: auditoría de caché, aislamiento y registros pendiente |
| R-05 Uso para admisión | 6 | Mitigado mediante aviso y alcance informativo |
| R-06 Cobertura desigual | 6 | Abierto: falta evaluación robusta por isla y FP adaptada |
| R-07 Licencias | 9 | Abierto: falta auditoría de permisos de reutilización |
| R-08 Engaños | 6 | Mitigado: 4/4 abstenciones en casos probados |

Las puntuaciones son iniciales; no se han acordado puntuaciones residuales. La aceptación de R-04, R-06 y R-07 requiere validación del equipo y del docente. Clasificación preliminar según art. 50 del Reglamento (UE) 2024/1689; un cambio de finalidad hacia decisiones de admisión podría entrar en el anexo III. RGPD y LOPDGDD aplicables si se tratan datos personales.


- **Clasificación de riesgo (AI Act):** limitado (clasificación preliminar de chatbot informativo con obligaciones de transparencia). Datos personales: posibles en fuentes originales y consultas; no previstos en corpus.  
- **Principales riesgos y medidas:** Oferta histórica: mostrar curso y advertir vigencia. Alucinaciones y engaños: citar fuentes y abstenerse sin evidencia. Cobertura desigual y limitaciones de las fichas: comunicar límites y revisar por isla y tipo de pregunta. Privacidad: aviso de no introducir datos personales; caché prevista de 300 segundos, máximo 100 registros y limpieza durante ejecuciones. No se acredita borrado automático ni aislamiento. R-04, R-06 y R-07 permanecen abiertos (privacidad, cobertura y licencias); el prototipo se limita al uso académico y no debe desplegarse públicamente sin revisión. Detalle en `sprint-16/docs/riesgos_eticos.md` y `sprint-16/docs/model_card.md`.  
- **Limitaciones y usos no permitidos:** No garantiza admisión, empleo ni vigencia de la oferta; no sustituye orientación profesional. Oferta 2025/26 y fichas consultadas en noviembre de 2026; 154 fichas ordinarias sin revisión individual. No inventar fuentes ni tratar datos sensibles.  
- **Uso de IA:** Hemos pedido ayuda a la IA para preparar código, cuadernos, contraste de fichas, documentación y preguntas. Fran verificó CC BY 4.0 de los cuatro CSV originales; se documentaron las condiciones propias de TodoFP, BOE y BOC. Registramos ocho tiempos manuales y adaptamos el corpus y las preguntas. En S15 utilizamos IA para preparar código de comparación y registro, contrastamos las métricas y adaptamos la evaluación a recuperación documental. BM25 obtiene Hit@1 de 53,57 % en test; no garantiza respuestas correctas. Las condiciones de redistribución de las fichas se detallan en el plan de datos. En S16 utilizamos IA como apoyo a la programación, preparación de preguntas, análisis y redacción; contrastamos métricas y respuestas, ejecutamos pruebas y documentamos las limitaciones. El test reservado no es completamente ciego.

## 8\. Equipo y contribuciones

| Persona | Roles (S14 / S15 / S16) | Contribución principal (enlaces a commits / PR) |
| :---- | :---- | :---- |
| Eli | Scrum Master / Técnico / Datos | Verificación de reproducibilidad S16 (acta del 10/12/2026); coordinación histórica del sprint; `docs: definir la ficha del proyecto y los objetivos` · `docs: organizar el backlog y la planificación del sprint` · `docs: coordinar y revisar los entregables del equipo` |
| Jukeiza | Técnico / Datos / IA responsable | Desarrollo técnico del EDA y baseline; `feat: implementar el análisis exploratorio de datos` · `feat: desarrollar el baseline TF-IDF` · `exp: calcular las métricas de evaluación inicial` |
| Fran | Datos / IA responsable / Scrum Master | Verificación de licencias, consolidación del corpus, preparación de preguntas y prueba de descarga; `data: recopilar, limpiar y consolidar las fuentes oficiales` · `data: ampliar el corpus de FP` · `docs: verificar fuentes y licencias` · `data: preparar y corregir las preguntas de evaluación` · `feat: implementar y verificar el script de descarga de datos` |
| Eva | IA responsable / Scrum Master / Técnico | Gestión del registro de riesgos; `docs: elaborar el registro de riesgos éticos` · `docs: justificar la clasificación RGPD y AI Act` · `docs: definir las medidas de mitigación y privacidad` |

**Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`). **Todas las personas** deben tener commits propios.

## 9\. Evidencias de metodología

- **Tablero:** Tablero Scrum del Sprint 14.  
- **Backlog:** backlog\_y\_sprints.md. Hemos organizado el trabajo mediante Scrum, con asignación y rotación de roles.  
- **Planning:** Sprint Planning del Sprint 14.  
- **Review:** el docente ha validado S14 y ha reproducido las 35 filas originales de S15 en su informe del 03/12/2026.  
- **Retrospectiva:** no se acredita una retrospectiva S16 celebrada. Las mejoras técnicas constan en notebooks y resultados. El planning y tablero S14 se reconstruyeron a partir del trabajo registrado; no son actas de reuniones.
- **Coordinación S16:** reuniones presenciales, reparto de tareas en clase y documentación compartida en Google Drive. No se utilizó un tablero digital específico en S16.

## 10\. Créditos y licencia del código

**Datos:**

- Gobierno de Canarias, Centros educativos de Canarias, oferta 2025/26, [fuente](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hemos filtrado, limpiado, unido y transformado los datos.  
- Ministerio de Educación, Formación Profesional y Deportes, TodoFP, consulta 26/11/2026, [aviso legal propio](https://www.todofp.es/comunes/aviso-legal.html).  
- BOC y BOE, resúmenes normativos con cita.

Proyecto independiente, sin respaldo institucional.

Detalle en [plan\_datos\_licencias.md](sprint-14/plan_datos_licencias.md).

**Licencia del código:** MIT, según la documentación del equipo. Se aplica al código original; los datos, documentos y recursos de terceros conservan sus propias condiciones de uso.

## Documentación de cierre S16

- `sprint-16/docs/memoria_tecnica.pdf`: memoria técnica, 17 páginas físicas, entrega 10/12/2026.
- `sprint-16/docs/model_card.md`: BM25 / V9, índice construido el 02/12/2026, k1=1,5, b=0,75, top 5, semilla 42; sin modelo generativo.
- `sprint-16/docs/riesgos_eticos.md`: registro actualizado y condiciones de cierre.
- `sprint-16/evidencias/reproducibilidad/verificacion_reproducibilidad.md`: acta confirmada por Eli y commit verificado.

Los documentos de cierre están incorporados al repositorio en las rutas indicadas.

## Verificación externa del docente (11/12/2026)

Revisión sobre el commit d1727f4, desde un clon limpio en Linux con Python 3.13.18. Veredicto: OK condicionado, muy cerca de OK.
- Instalación sin errores y pip check sin incompatibilidades; 109 pruebas superadas en 12,7 s desde el demostrador y en 10,9 s desde la raíz.
- Huellas SHA-256 del corpus y modelo correctas; Streamlit arranca y responde a la comprobación de salud; FastAPI responde correctamente a consultas, abstenciones y validación de longitud.
- Notebook 04_evaluacion.ipynb ejecutado íntegramente (excepto la celda %pip, comentada); los tres CSV de salida coinciden byte a byte con los entregados.
- Comprobación literal independiente de las 40 respuestas: 28 con dato y evidencias esperados y 12 abstenciones sin fuentes. Hit@5 28/28, Completa@5 27/28, citas 28/28 y abstención 12/12. Se confirma la congelación de V9 antes de crear el test definitivo.

La revisión externa fue una comprobación literal de datos y evidencias, no una valoración pedagógica ni una prueba sobre el commit final de entrega.

## Documentación detallada

- [Sprint 14: datos y baseline](sprint-14/README.md)
- [Sprint 15: experimentos y selección del modelo](sprint-15/README.md)
- [Sprint 16: entrega final, evaluación y revisión con la rúbrica](sprint-16/README.md)
