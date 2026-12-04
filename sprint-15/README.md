# OrientaFP Canarias · Error404

**Brief:** 3 Asistente FP · **Curso:** IFCD107 · Especialista en IA · **Defensa:** día 2 del Sprint 17

## 1\. El problema en 3 líneas

- **Pregunta de negocio:** ¿Podemos crear un asistente que responda a dudas para que una persona interesada pueda elegir qué ciclos vale la pena considerar?  
- **Decisión que apoya y para quién:** Alumnado, familias y orientadores: localizar ciclos, centros y modalidades y consultar requisitos y salidas profesionales; no decide admisiones.  
- **Métrica de éxito:** negocio: reducir de 3,18 a 1,59 minutos (50 %; ocho búsquedas manuales, media de 190,625 s) · técnica: 36/40 respuestas completas y fundamentadas (90 %) · baseline: TF-IDF \+ coseno, Hit@1 de desarrollo 11/12 (91,67 %)

## 2\. Resultados en una tabla

| Modelo | Métrica principal (validación) | Métrica en test | Tiempo | Notas |
| :---- | :---- | :---- | :---- | :---- |
| Baseline (TF-IDF \+ coseno) | Hit@1: 11/12 (91,67 %) | Hit@1: 13/28 (46,43 %); Hit@5: 19/28 (67,86 %) | 3,82 s (cuaderno completo, Linux) | Corpus de 2.914 documentos; 12 preguntas sin respuesta/adversariales no evaluables como respuestas por el recuperador. Test ya consultado: reservar otro independiente si se usa para mejorar el modelo. |
| Baseline S15 (TF-IDF \+ coseno) | Hit@1: 72,73 %; Hit@5: 86,36 % | No evaluado (solo validación) | 1,15 s | Misma partición ampliada. |
| TF-IDF (1,2) | Hit@1: 81,82 %; Hit@5: 90,91 % | No evaluado (solo validación) | 1,20 s | N-gramas. |
| Híbrido TF-IDF \+ BM25 (25/75) | Hit@1: 86,36 %; Hit@5: 95,45 % | No evaluado (solo validación) | 2,28 s | Combina puntuaciones. |
| MiniLM multilingüe (128 tokens) | Hit@1: 18,18 %; Hit@5: 45,45 % | No evaluado (solo validación) | 407,51 s | Texto completo. |
| MiniLM limpio con ubicación | Hit@1: 40,91 %; Hit@5: 68,18 % | No evaluado (solo validación) | 145,61 s | Estudio, Titulación, Centro, Municipio e Isla. |
| MiniLM limpio reducido | Hit@1: 50,00 %; Hit@5: 77,27 % | No evaluado (solo validación) | 119,54 s | Estudio, Titulación y Centro. |
| **Candidato final: BM25** | Hit@1: 90,91 %; Hit@5: 95,45 %; Completa@5: 90,91 % | Hit@1: 53,57 %; Hit@5: 82,14 %; Completa@5: 71,43 % | 1,03 s | k1=1,5; b=0,75. Seleccionado con desarrollo. |

En S15 ampliamos desarrollo a 24 preguntas (22 evaluables). El registro original tiene 35 filas: 14 ejecuciones medidas con Hit@1 y Hit@5 (28 filas) y 7 ablaciones (7 filas); en total, 21 pruebas distintas. Añadimos 10 mediciones bootstrap y cuatro filas de dos configuraciones MiniLM: 49 filas antes de V4. Añadimos 20 mediciones de ablación de oferta: 69 filas finales. Los tiempos dependen de la máquina y no equivalen a latencia por consulta; las variantes limpias no incluyen la carga del encoder.

Con 2.000 remuestreos y semilla 42, BM25 obtiene Hit@1 de 90,91 % ± 6,17 puntos (intervalo del 95 %: 77,27–100 %) y el híbrido 86,36 % ± 7,29 puntos (72,73–100 %). El intervalo pareado de la diferencia incluye cero. Elegimos BM25 por rendimiento observado, simplicidad y explicabilidad, no por superioridad estadística demostrada.

La limpieza del texto mejora MiniLM del 18,18 % al 50,00 % en nuestra variante reducida. El docente obtuvo 63,64 % con solo Estudio y Centro, una configuración distinta. La representación del texto condiciona el rendimiento; las variantes cortas pierden información de acceso y salidas.

El Hit@1 de BM25 baja 37,34 puntos en test. Según el informe docente, desarrollo contiene nombres literales del corpus (140 caracteres de media) y test usa lenguaje más natural (93 caracteres). Esto puede favorecer a BM25 en desarrollo. En S14 fijamos 36/40 respuestas completas y fundamentadas; en S15 medimos recuperación porque aún no hay generador de respuestas. En S16 retomaremos la evaluación de respuestas completas, incluidas las 12 consultas originales sin respuesta o de engaño. El test original ya se utilizó en S14 y S15: reservaremos preguntas nuevas para la medida final independiente.

La ablación en desarrollo muestra caídas de Hit@1 de 40,91 puntos al retirar Estudio/Titulación, 27,27 al retirar Denominación Centro, 18,18 al retirar Salidas profesionales y 9,09 al retirar Requisitos de acceso. Familia, Nivel y Modalidad no muestran caída individual en estas consultas.

*(Detalle en `sprint-15/registro.csv` y `sprint-15/justificacion_candidato.md`; la memoria técnica corresponde al S16.)*

## 3\. Estructura del repositorio

```
.                              # raíz del repositorio IFCD107-error404
├── README.md                  # puerta de entrada del proyecto
├── requirements.txt           # versiones fijas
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
│   ├── README.md              # documentación final prevista
│   ├── notebooks/04_evaluacion.ipynb
│   ├── demostrador/           # logica.py, app.py, tests/, requirements.txt
│   └── docs/                  # memoria_tecnica.pdf, model_card.md, riesgos_eticos.md, demo.mp4 (si pesa poco)
└── sprint-17/                 # defensa
    └── presentacion_defensa.pdf, plantilla_storytelling.md
```

*(Cada `sprint-NN/` lleva además una hoja `autoevaluacion_nombre.md` por persona. La coevaluación confidencial del anexo B **no se sube**: se entrega al docente.)*

## 4\. Cómo reproducirlo (pasos exactos)

**Requisitos:** Python 3.13.5 en S14 y 3.13.18 en S15 · Linux / Google Colab y Windows / Visual Studio Code (Python 3.13.17) · GPU: no necesaria para baseline, BM25 ni las pruebas MiniLM ejecutadas en CPU

### 4.1. Reproducción del Sprint 14

**Visual Studio Code / entorno local:**

```sh
git clone https://github.com/Loonyel/IFCD107-error404.git
cd IFCD107-error404
python -m venv .venv-s14
source .venv-s14/bin/activate          # Windows: .venv-s14\Scripts\activate
python -m pip install -r sprint-14/requirements.txt
python sprint-14/descargar_datos.py --solo-verificar
# Abre sprint-14/01_eda.ipynb y después sprint-14/02_baseline.ipynb
# Selecciona el entorno .venv-s14 como kernel y ejecuta todas las celdas.
```

Los cuatro CSV originales y los cuatro archivos consolidados están en `sprint-14/archivos_necesarios/`. Las preguntas de desarrollo y test están en `sprint-14/`. El script verifica por defecto los CSV originales de `archivos_necesarios/`; no reconstruye las fichas consolidadas.

**En Colab:** abre los cuadernos desde GitHub, inicia un entorno limpio e instala las versiones de S14 con `%pip install -r https://raw.githubusercontent.com/Loonyel/IFCD107-error404/main/sprint-14/requirements.txt`. Reinicia la sesión si la instalación lo requiere y ejecuta todas las celdas en orden (EDA y baseline). Los cuadernos buscan los archivos locales y descargan los que falten desde [el repositorio de S14](https://github.com/Loonyel/IFCD107-error404/tree/main/sprint-14), sin subida manual. El 04/12/2026 ejecutamos ambos cuadernos corregidos en Colab. La prueba integral desde un clon limpio es una comprobación distinta.


Tiempo total medido del Sprint 14 con datos locales y dependencias instaladas: 13,64 s (0,23 minutos): verificación 1,59 s, EDA 8,23 s y baseline 3,82 s. Una ejecución por etapa en Linux con Python 3.13.5, incluyendo arranque de los cuadernos. No incluye descarga, instalación, preparación inicial de fichas ni sprints posteriores. **Semilla fija:** `SEMILLA = 42` (definida en la primera celda de cada cuaderno).

### 4.2. Reproducción del Sprint 15

Podemos reproducir S15 de forma independiente, sin ejecutar previamente S14: los tres CSV necesarios están en `sprint-15/archivos_necesarios/`.

**Google Colab:**

1. Abrimos [03_modelos.ipynb en Colab](https://colab.research.google.com/github/Loonyel/IFCD107-error404/blob/main/sprint-15/03_modelos.ipynb).
2. Iniciamos una sesión limpia e instalamos las dependencias en una celda temporal:

```python
%pip install -r https://raw.githubusercontent.com/Loonyel/IFCD107-error404/main/sprint-15/requirements.txt
```

3. Reiniciamos la sesión si la instalación lo requiere y ejecutamos todas las celdas del cuaderno en orden.
4. El cuaderno descarga automáticamente los tres CSV desde GitHub si no los encuentra localmente. No necesitamos subir archivos manualmente ni introducir nombres por teclado. MiniLM necesita conexión a Internet para descargar sus pesos la primera vez.
5. Guardamos el cuaderno ejecutado y los archivos generados.

**Visual Studio Code / entorno local:**

Desde una terminal nueva, clonamos el repositorio si todavía no lo tenemos y creamos un entorno independiente de S14:

```sh
git clone https://github.com/Loonyel/IFCD107-error404.git
cd IFCD107-error404
python -m venv .venv-s15
```

Si ya tenemos un clon, usamos su carpeta sin volver a clonarlo. Activamos el entorno según el sistema operativo:

```sh
# Linux
source .venv-s15/bin/activate
# Windows PowerShell (en lugar del comando anterior):
# .\.venv-s15\Scripts\Activate.ps1
```

```sh
python -m pip install -r sprint-15/requirements.txt
python -m pip install ipykernel
```

Abrimos `sprint-15/03_modelos.ipynb` en Visual Studio Code con la extensión Jupyter, seleccionamos `.venv-s15` como kernel, usamos `sprint-15/` como directorio de trabajo y ejecutamos todas las celdas (Run All). Trabajamos sobre una copia para conservar los entregables originales.

**Datos y resultados esperados:**

El cuaderno busca los CSV en el directorio actual, `archivos_necesarios/` y `../sprint-14/`. La fuente remota es [archivos_necesarios de S15](https://github.com/Loonyel/IFCD107-error404/tree/main/sprint-15/archivos_necesarios). Conservamos las 12 preguntas originales de S14 y usamos 24 en S15.

Al finalizar, comprobamos las 26 celdas de código sin errores, las 69 filas de `registro.csv`, el modelo `modelo_candidato.joblib`, `metadatos.json` y los gráficos `explicacion_modelo.png` y `recuperacion_por_tipo.png`. BM25 debe reproducir Hit@1 de 20/22 (90,91 %) y Hit@5 de 21/22 (95,45 %) en desarrollo; en test, Hit@1 de 15/28 (53,57 %), Hit@5 de 23/28 (82,14 %) y Completa@5 de 20/28 (71,43 %). Los tiempos pueden variar entre equipos.

| Archivo de entrada | SHA-256 |
| :---- | :---- |
| `corpus_fp_canarias_ampliado.csv` | `be86c43d3f3604ff07fafebb13acba86a2899f19af6cf1eea4d0099445e9765f` |
| `preguntas_desarrollo.csv` (24 preguntas) | `6791cb2ea71fe6a85b3064819d7e81f31b2d658bd94197b3f3a37ecb1cfbae26` |
| `set_preguntas.csv` (40 preguntas, versión corregida) | `fe081a5ae082ead0158a4fa1a33b38a852503e3830feb3e725cab59ce2f240f1` |

Para reproducir los experimentos usamos una copia de trabajo, sin sobrescribir los entregables definitivos. Los responsables se definen en una configuración inicial sin entradas por teclado. MiniLM requiere descargar sus pesos en la primera ejecución. El docente reprodujo las 35 filas originales; la ejecución corregida se realizó en Colab. También ejecutamos el cuaderno en Windows mediante Visual Studio Code y comparamos los resultados con Colab. El registro se reinicia al ejecutar desde el principio. Para revisar el candidato ya evaluado conservamos `metadatos.json` y `modelo_candidato.joblib`; no repetimos el test para ajustar el modelo. Las ablaciones complementarias y las diez ablaciones de oferta se realizan únicamente sobre desarrollo.

**Tiempo medido en S15 (Colab V4, 04/12/2026):** 879,36 s en las 14 ejecuciones originales, 2,97 s en las siete ablaciones y 265,15 s en las dos variantes limpias. Sumamos cada ejecución una sola vez; no es el tiempo total del cuaderno.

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
| 128 tokens | 407,51 s | 94,03 s |
| 256 tokens | 407,15 s | 110,97 s |
| Texto limpio con ubicación | 145,61 s | 35,27 s |
| Texto limpio reducido | 119,54 s | 22,02 s |

Los tiempos dependen del equipo y de la carga del modelo. La coincidencia de resultados con versiones distintas aporta evidencia de reproducibilidad, pero no demuestra una instalación limpia de todas las versiones fijadas en requirements.txt. Las evidencias con esos nombres se actualizaron posteriormente a V4; conservamos el registro de Colab y el modelo candidato.

### Prueba de descarga en directo (30/11/2026)

Ejecutamos el script `descargar_datos.py` desde Google Colab utilizando una carpeta vacía.

| Archivo | Filas | SHA-256 |
| :---- | ----: | :---- |
| centros.csv | 1.472 | Correcto |
| ensenanzas-autorizadas-por-centro.csv | 14.138 | Correcto |
| ensenanzas-impartidas-por-centro.csv | 18.324 | Correcto |
| servicios-complementarios-por-centro.csv | 972 | Correcto |
| **Total** | **34.906** | **4/4 correctos** |

**Tiempo real de descarga y verificación:** 3,532 segundos.

La ejecución finalizó sin errores y generó un registro JSON como evidencia de reproducibilidad.

## 5\. Cómo lanzar el demostrador

```sh
cd sprint-16/demostrador
streamlit run app.py               # o: uvicorn api:app --reload
```

Se abre en [http\://localhost:8501](http://localhost:8501). **Plan B:** vídeo en `sprint-16/docs/demo.mp4` \[o enlace\]. **Qué probar:** Ejemplos previstos (demostrador aún no implementado): «¿Dónde estudiar DAW en Tenerife?» (centros y curso con citas); «¿Qué requisitos tiene Farmacia y Parafarmacia?» (vías de acceso, sin garantizar plaza); «¿Qué salidas tiene Educación Infantil?» (ocupaciones con fuente).. **Entradas que no admite y qué mensaje muestra:** Ejemplo previsto: pedir una tasa de empleo no disponible o inventar una fuente; debe indicar que no dispone de evidencia suficiente, sin inventar datos.

## 6\. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
| :---- | :---- | :---- | :---- |
| Cuatro CSV originales: centros, enseñanzas autorizadas, impartidas y servicios complementarios | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) y [condiciones del portal](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) | Sí, en `sprint-14/archivos_necesarios/`. |
| Fichas TodoFP | [TodoFP](https://www.todofp.es/que-estudiar/familias-profesionales.html) | [Aviso legal propio](https://www.todofp.es/comunes/aviso-legal.html); redistribución sujeta a sus condiciones | Incluidas en el corpus del repositorio. |
| Normativa FP Adaptada y cualificaciones | [BOC](https://www.gobiernodecanarias.org/boc/2025/046/918.html) y [BOE](https://www.boe.es/) | Resúmenes propios de textos normativos con cita; no se atribuye CC BY automáticamente | Incluidos en el corpus del repositorio. |

**No hay datos personales** **en el repositorio:** No podemos afirmar su ausencia en todos los archivos. Los CSV originales pueden contener contactos o titulares identificables; excluimos contactos innecesarios del corpus y no solicitaremos ni persistiremos datos personales de usuarios.

## 7\. IA responsable (resumen)

- **Clasificación de riesgo (AI Act):** limitado (clasificación preliminar de chatbot informativo con obligaciones de transparencia). Datos personales: posibles en fuentes originales y consultas; no previstos en corpus.  
- **Principales riesgos y medidas:** Oferta histórica: mostrar curso y advertir vigencia. Alucinaciones y engaños: citar fuentes y abstenerse sin evidencia. Cobertura desigual y limitaciones de las fichas: comunicar límites y revisar por isla y tipo de pregunta. Privacidad: no solicitar ni guardar datos personales.. Detalle en `sprint-16/docs/riesgos_eticos.md` y `sprint-16/docs/model_card.md`.  
- **Limitaciones y usos no permitidos:** No garantiza admisión, empleo ni vigencia de la oferta; no sustituye orientación profesional. Oferta 2025/26 y fichas consultadas en noviembre de 2026; 154 fichas ordinarias sin revisión individual. No inventar fuentes ni tratar datos sensibles..  
- **Uso de IA:** Hemos pedido ayuda a la IA para preparar código, cuadernos, contraste de fichas, documentación y preguntas. Fran verificó CC BY 4.0 de los cuatro CSV originales; se documentaron las condiciones propias de TodoFP, BOE y BOC. Registramos ocho tiempos manuales y adaptamos el corpus y las preguntas. En S15 utilizamos IA para preparar código de comparación y registro, contrastamos las métricas y adaptamos la evaluación a recuperación documental. BM25 obtiene Hit@1 de 53,57 % en test; no garantiza respuestas correctas. Las condiciones de redistribución de las fichas se detallan en el plan de datos.

## 8\. Equipo y contribuciones

| Persona | Roles (S14 / S15 / S16) | Contribución principal (enlaces a commits / PR) |
| :---- | :---- | :---- |
| Eli | Scrum Master / Técnico / Datos | Coordinación del sprint; `docs: definir la ficha del proyecto y los objetivos` · `docs: organizar el backlog y la planificación del sprint` · `docs: coordinar y revisar los entregables del equipo` |
| Jukeiza | Técnico / Datos / IA responsable | Desarrollo técnico del EDA y baseline; `feat: implementar el análisis exploratorio de datos` · `feat: desarrollar el baseline TF-IDF` · `exp: calcular las métricas de evaluación inicial` |
| Fran | Datos / IA responsable / Scrum Master | Verificación de licencias, consolidación del corpus, preparación de preguntas y prueba de descarga; `data: recopilar, limpiar y consolidar las fuentes oficiales` · `data: ampliar el corpus de FP` · `docs: verificar fuentes y licencias` · `data: preparar y corregir las preguntas de evaluación` · `feat: implementar y verificar el script de descarga de datos` |
| Eva | IA responsable / Scrum Master / Técnico | Gestión del registro de riesgos; `docs: elaborar el registro de riesgos éticos` · `docs: justificar la clasificación RGPD y AI Act` · `docs: definir las medidas de mitigación y privacidad` |

**Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`). **Todas las personas** deben tener commits propios.

## 9\. Evidencias de metodología

- **Tablero:** Tablero Scrum del Sprint 14.  
- **Backlog:** backlog\_y\_sprints.md. Hemos organizado el trabajo mediante Scrum, con asignación y rotación de roles.  
- **Planning:** Sprint Planning del Sprint 14.  
- **Review:** el docente ha validado S14 y ha reproducido las 35 filas originales de S15 en su informe del 03/12/2026.  
- **Retrospectiva:**

## 10\. Créditos y licencia del código

**Datos:**

- Gobierno de Canarias, Centros educativos de Canarias, oferta 2025/26, [fuente](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Hemos filtrado, limpiado, unido y transformado los datos.  
- Ministerio de Educación, Formación Profesional y Deportes, TodoFP, consulta 26/11/2026, [aviso legal propio](https://www.todofp.es/comunes/aviso-legal.html).  
- BOC y BOE, resúmenes normativos con cita.

Proyecto independiente, sin respaldo institucional.

Detalle en [plan\_datos\_licencias.md](../sprint-14/plan_datos_licencias.md).

**Librerías principales:**

- pandas 2.2.3  
- numpy 2.3.5  
- scikit-learn 1.8.0  
- matplotlib 3.10.8

Versiones registradas en S14 (entorno original).

**Librerías principales de S15:** numpy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, scipy 1.16.3, joblib 1.6.0 y matplotlib 3.10.0, según `metadatos.json`. También utilizamos sentence-transformers 5.7.0 y torch 2.14.1, fijadas en `sprint-15/requirements.txt`.

**Licencia del código:** \[MIT / propia\].

### Revisión del método S15 (04/12/2026)

La versión V3 añade comprobaciones automáticas de separación entre desarrollo y test: cero preguntas exactas, evidencias y centros asociados compartidos. Las 25 celdas se ejecutaron sin salidas de error y las 49 filas conservan las métricas y desviaciones anteriores. Las variantes de k1 y b empatan (20/22); no constituyen una mejora. En desarrollo obtenemos 12/12 en consultas literales de oferta y 8/10 en las restantes; en test, 15/28. Conservamos el candidato y el test histórico sin reajustes. Detalle en `sprint-15/justificacion_candidato.md`.

### Ablación completa de los campos de oferta (V4, 04/12/2026)

Repetimos la ablación retirando individualmente cada uno de los diez campos de los 2.751 documentos de oferta y manteniendo intactas las 163 fichas informativas. Reconstruimos el índice BM25 con k1=1,5 y b=0,75 en cada prueba y medimos únicamente las 22 consultas evaluables de desarrollo. La referencia es 20/22 en Hit@1 y 21/22 en Hit@5. Las comprobaciones automáticas verifican que las fichas no cambian y que el campo retirado desaparece de la oferta.

| Campo eliminado | Hit@1 | Hit@5 | Caída Hit@1 (pp) | Caída Hit@5 (pp) |
| :---- | ----: | ----: | ----: | ----: |
| Código Centro | 20/22 | 21/22 | 0,00 | 0,00 |
| Codigo Estudio | 20/22 | 21/22 | 0,00 | 0,00 |
| Denominación Centro | 14/22 | 16/22 | 27,27 | 22,73 |
| Isla | 20/22 | 21/22 | 0,00 | 0,00 |
| Municipio | 19/22 | 21/22 | 4,55 | 0,00 |
| Nivel | 20/22 | 21/22 | 0,00 | 0,00 |
| Familia | 20/22 | 21/22 | 0,00 | 0,00 |
| Estudio | 11/22 | 20/22 | 40,91 | 4,55 |
| Modalidad | 20/22 | 21/22 | 0,00 | 0,00 |
| Curso Escolar | 20/22 | 21/22 | 0,00 | 0,00 |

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
| Reproducibilidad | 3 | Hemos ejecutado las 24 celdas de código en Colab y Windows sin errores registrados y comprobado que coinciden las métricas y desviaciones de las 49 filas, las huellas del corpus y las tres métricas de test. V4 añade 20 mediciones y reproduce las 69 filas en Colab y Windows, con 26 celdas sin salidas de error en ambos entornos. La prueba integral desde un clon limpio aún no se ha realizado. |
| Análisis y comunicación al cliente | 4 | Hemos justificado la elección de BM25 considerando su rendimiento, coste y explicabilidad, contrastando nuestra hipótesis mediante ablaciones, bootstrap, limpieza del texto y el análisis de la caída en test. |
| IA responsable | 3 | Hemos documentado el uso de IA como herramienta de apoyo, comprobado los resultados mediante ejecuciones reales y analizado las limitaciones del modelo.&nbsp; |

**Lo primero que mejoraríamos:** reescribir las consultas de desarrollo con lenguaje natural, normalizar siglas y nombres de centros y evaluar respuestas con citas sobre preguntas nuevas reservadas.
