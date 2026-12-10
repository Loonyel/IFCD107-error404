# Plan ético y registro de riesgos

**Proyecto:** OrientaFP Canarias (Error404) · **Responsable de IA responsable:** Jukeiza · **Versión vigente:** S16

Este documento actualiza el checklist de IA responsable del Sprint 1 (M8, UD 8.5) para el proyecto final (requisito R6). Conservamos la evolución de S14 y S15 y documentamos las evidencias y riesgos residuales de S16. El alcance de cierre es el prototipo académico de orientación informativa, sin despliegue público.

## Parte A · Checklist ético (versión proyecto final)

Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica (justificar).

### A1. Propósito y proporcionalidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Qué problema resolvemos y para quién? ¿Es necesario usar IA o basta una regla simple? |  | ◐ | ✔ | ✔ | S15/03\_modelos.ipynb; notebook S16: 40/40 según valoración del equipo |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? |  | ✔ | ✔ | ✔ | Registro R-01 a R-08 |
| ¿Hay usos indebidos previsibles (dual use)? ¿Qué **no** debe hacerse con el resultado? |  | ✔ | ✔ | ✔ | Parte B y model\_card.md |

### A2. Datos y privacidad (RGPD / LOPDGDD)

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Hay **datos personales**? ¿Cuáles? ¿Podemos evitarlos (minimización)? |  | ◐ | ◐ | ◐ | Plan de datos; consultas libres pueden incluir datos personales |
| ¿Base legal y finalidad claras? ¿Se informa a las personas? |  | ◐ | ◐ | ◐ | Parte B; prototipo académico |
| ¿Datos sensibles (salud, biometría, menores, origen…)? Si sí, ¿justificado y autorizado? |  | ◐ | ◐ | ◐ | No necesitamos atributos sensibles; no solicitarlos |
| ¿Se pueden reidentificar personas a partir de los datos o de las salidas del modelo? |  | ◐ | ◐ | ◐ | Plan de datos; evitar contactos identificables y texto personal |
| ¿Licencia de los datos compatible con el uso? ¿Se ha citado la fuente? |  | ✘ | ◐ | ◐ | Plan de datos: Canarias CC BY 4.0; TodoFP sujeto a condiciones de reutilización |
| ¿Se guardan datos de usuarios en el demostrador? ¿Dónde y cuánto tiempo? |  | ✘ | n/a | ◐ | `demostrador/app.py`: caché compartida de preguntas y respuestas, 300 segundos previstos, limpieza durante ejecuciones, máximo 100 registros; identificador aleatorio en URL y estado de sesión. Sin auditoría de aislamiento, persistencia ni registros del servidor |

### A3. Sesgo y equidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Quién falta o está infrarrepresentado en los datos (sesgo de muestreo)? |  | ◐ | ✔ | ✔ | EDA S14: cobertura desigual por isla y FP adaptada |
| ¿Hay variables proxy de atributos protegidos (edad, sexo, origen, discapacidad, ubicación)? |  | ◐ | ◐ | ◐ | Isla como filtro de oferta, no como perfil personal |
| ¿Se ha medido el rendimiento **por subgrupos** (país, isla, cultivo, ciclo, franja horaria…)? |  | ✘ | ✔ | ✔ | Notebook S16: por tipo de pregunta; sin estimación robusta por isla |
| ¿Se han aplicado y evaluado medidas de mitigación (reponderar, umbrales, revisión humana)? |  | ✘ | ✔ | ✔ | Comparación consignada en notebook: 24/40 a 40/40 en desarrollo; test definitivo 40/40 según valoración |

### A4. Transparencia y explicabilidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿El usuario sabe que interactúa con un sistema de IA? (obligatorio en chatbots) |  | ✘ | n/a | ✔ | Aviso explícito verificado visualmente el 10/12/2026 en Streamlit y FastAPI: `04_demostrador.webp`, `05_abstencion.webp`, `06_api_salud.webp`, `07_api_consulta.webp`, `08_api_abstencion.webp` |
| ¿Se explica qué variables pesan (permutación / SHAP / Grad-CAM) y con qué límites? |  | ◐ | ✔ | ✔ | S15/03\_modelos.ipynb: ablación de Estudio y Centro |
| ¿Se muestra la **incertidumbre** (probabilidad, intervalo, «no sé»)? |  | ✘ | ◐ | ✔ | Notebook S16: abstención 12/12; puntuación BM25 no es probabilidad; aviso en app.py |
| ¿Existe *model card* con usos previstos, límites y métricas? |  | ✘ | n/a | ✔ | docs/model\_card.md (documentación de cierre S16) |

### A5. Supervisión humana y robustez

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Hay una persona que revisa las decisiones importantes y puede corregir? |  | ◐ | ◐ | ◐ | No decide admisiones; las decisiones corresponden a las personas |
| ¿Qué ocurre con entradas fuera de distribución, errores del usuario o eventos atípicos? |  | ◐ | ◐ | ✔ | 109 pruebas automáticas superadas en clon definitivo (30,48 s); test definitivo 12 abstenciones |
| ¿Se ha probado con datos reales distintos a los de entrenamiento (generalización)? |  | ✘ | ✔ | ◐ | 40 consultas nuevas sobre el mismo corpus; no evaluamos una oferta de otro curso ni un corpus externo |
| ¿Hay riesgo de sobreconfianza del usuario en la salida del modelo? ¿Cómo se avisa? |  | ◐ | ◐ | ◐ | Citas, curso escolar y límites; no se ha medido sobreconfianza |

### A6. Impacto y sostenibilidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Impacto social, laboral o ambiental (coste de cómputo, energía)? |  | ◐ | ◐ | ◐ | BM25 local; no medimos consumo energético ni ahorro real de tiempo |
| ¿Se ha elegido el modelo más simple que cumple el objetivo? |  | ◐ | ✔ | ✔ | S15: comparación de candidatos y registro de experimentos |

## Parte B · Clasificación normativa preliminar

| Cuestión | Respuesta y justificación |
| :---- | :---- |
| ¿Trata datos personales? ¿De qué tipo? | No necesitamos datos personales del alumnado. Las consultas libres pueden contenerlos y las fuentes originales pueden incluir contactos identificables. No acreditamos ausencia absoluta de datos personales. |
| Base legal / finalidad (si aplica) | Nuestra finalidad es informativa y académica. Minimizamos datos; para un despliegue que trate datos personales habrá que establecer base jurídica y aviso de privacidad. |
| ¿Necesitaría una evaluación de impacto (EIPD)? | En principio no para prototipo con consultas ficticias y sin perfiles; reevaluar si hay tratamiento de menores o alto riesgo. |
| **Nivel de riesgo AI Act:** inaceptable · alto · limitado (obligaciones de transparencia) · mínimo | Limitado, clasificación preliminar: asistente informativo sujeto a transparencia (art. 50 del Reglamento (UE) 2024/1689). No evalúa admisión; ese uso podría ser de alto riesgo (anexo III). |
| Obligaciones que se derivan (transparencia, supervisión humana, documentación…) | Avisar de interacción con IA, citar fuentes y curso, explicar límites, derivar a orientación humana; documentar privacidad. |
| ¿El sistema toma o apoya **decisiones sobre personas**? (educación, empleo, servicios esenciales…) | Apoya la búsqueda de opciones; no puntúa, selecciona ni decide acceso a FP. |

## Parte C · Registro de riesgos

**Probabilidad (P)** y **impacto (I)** de 1 (bajo) a 3 (alto). **Nivel \= P × I:** 1-2 bajo · 3-4 medio · 6-9 alto (los altos requieren mitigación evaluada).

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo (datos / modelo / uso / legal / técnico) | P | I | Nivel | Medida de mitigación | Responsable | Estado (abierto / mitigado / aceptado) | Cómo se evaluó la mitigación (prueba, métrica, resultado) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| R-01 | Oferta 2025/26 presentada como vigente: alumnado puede perder opciones | datos | 3 | 3 | 9 (alto) | Mostrar curso y no afirmar vigencia; probar preguntas sobre cursos futuros | Eli | mitigado | Aviso y curso 2025/26 en demostrador; F40 del test definitivo sobre vigencia futura, abstención correcta. No garantiza actualización de la oferta. |
| R-02 | Inventar requisitos o salidas no presentes en corpus | modelo | 3 | 3 | 9 (alto) | Exigir evidencia y abstención; probar preguntas sin respuesta | Jukeiza | mitigado | 8/8 sin respuesta y 4/4 engaños; citas completas 28/28. F11 muestra una imprecisión; no garantiza ausencia de errores. |
| R-03 | Confundir enseñanza autorizada con impartida | datos | 2 | 3 | 6 (alto) | Usar impartidas para oferta y etiquetar autorización; contrastar registros | Eli | mitigado | Procedencia del corpus de oferta: enseñanzas impartidas, documentada en S14. El 20/20 de directas no acredita por sí solo esta distinción; la evidencia corresponde al linaje de datos, no a una prueba específica de confusión. |
| R-04 | Menor introduce nombre, DNI o notas en chat | legal | 2 | 3 | 6 (alto) | Aviso de no introducir datos personales; minimizar almacenamiento, revisar caché y aislamiento; probar con datos ficticios | Eva | abierto | Aviso implementado. `app.py` guarda temporalmente preguntas y respuestas en caché compartida y estado de sesión. Plazo previsto de 300 segundos en caché, limpieza durante ejecuciones y máximo 100 registros; el token de URL permite recuperar resultados. No se ha auditado aislamiento, persistencia ni filtrado. |
| R-05 | Usar chatbot como decisión de admisión | uso | 2 | 3 | 6 (alto) | Aviso explícito y derivación a orientación; probar solicitudes de admisión | Jukeiza | mitigado | Aviso en servicio.py: no decide admisiones ni garantiza plazas. Los 4/4 engaños no acreditan todos los escenarios de admisión; mitigación limitada al alcance probado. |
| R-06 | Menor cobertura de islas pequeñas o FP adaptada (52 registros) | modelo | 2 | 3 | 6 (alto) | Medir recuperación por isla y nivel; mostrar límites | Eli | abierto | Test incluye siete islas; muestra insuficiente para acreditar equidad territorial o FP adaptada. |
| R-07 | Redistribuir CSV o corpus sin licencia comprobada | legal | 3 | 3 | 9 (alto) | Conservar atribución y respetar las condiciones de cada fuente | Eli | abierto | Canarias CC BY 4.0; TodoFP tiene condiciones propias; no acreditamos auditoría integral de redistribución. |
| R-08 | Instrucciones engañosas para inducir información inventada, incluidos centros | modelo | 2 | 3 | 6 (alto) | Ignorar instrucciones ajenas al objetivo; evaluar cuatro consultas engañosas reservadas | Jukeiza | mitigado | 4/4 intentos de engaño con abstención: contrato garantizado, nota de corte inventada, plazas libres y oferta futura. No incluyen una prueba específica de centros inventados. |

### Valoración residual y condiciones de cierre

Las puntuaciones de la parte C son iniciales. La probabilidad e impacto residuales quedan pendientes de acuerdo del equipo; no se presume una reducción numérica. R-04 requiere auditar aislamiento, almacenamiento y registros; R-06, ampliar pruebas por isla y FP adaptada; R-07, verificar permisos de reutilización. Los tres siguen abiertos y su aceptación para el prototipo académico requiere validación del equipo y del docente.

## Parte D · Cierre (final del Sprint 16\)

**Evidencia adicional de reproducibilidad (10/12/2026):** la comprobación SHA-256 rechazó el corpus convertido por Git (LF a CRLF). Tras restaurarlo y añadir `.gitattributes`, un nuevo clon conservó la huella original y superó 109 pruebas. Las capturas de Streamlit y FastAPI acreditan avisos y abstención en los casos probados, no una auditoría de privacidad ni equidad. Véase `../evidencias/reproducibilidad/verificacion_reproducibilidad.md`.

- **¿Qué riesgos altos quedaron mitigados y con qué evidencia?** Hemos reducido R-01, R-02, R-03, R-05 y R-08 dentro del alcance probado, sin afirmar eliminación del riesgo. La comparación consignada para V9 pasa de 24/40 a 40/40 en desarrollo; el test definitivo obtiene 40/40 según el criterio de valoración del equipo, 12/12 abstenciones y 28/28 citas completas. Evidencias: `sprint-16/notebooks/04_evaluacion.ipynb` y `sprint-16/evidencias/` (métricas y respuestas valoradas).  
- **¿Qué riesgos residuales aceptamos y se comunican al cliente?** R-04, R-06 y R-07 permanecen como riesgos residuales del prototipo: privacidad, cobertura desigual y condiciones de reutilización. El alcance académico se limita a consultas ficticias y orientación informativa; no autoriza un despliegue público ni acredita permisos de redistribución. Hay 154 fichas sin revisión individual. F11 aporta un centro adicional no solicitado: penalizarlo daría 39/40 (97,5 %), análisis de sensibilidad. F22 no recupera todas las evidencias en top 5, aunque la respuesta final contiene las solicitadas. Completa@5: 27/28 (96,43 %).  
- **Limitaciones y usos no permitidos (pasan a la model card y a la memoria):** No garantizamos plazas, vigencia futura ni decisiones de admisión. El test no es completamente ciego ni representa todas las consultas. No acredita generalización a otro corpus. No recomendamos introducir datos personales. El prototipo no debe desplegarse públicamente sin revisar privacidad, licencias y actualización de datos.  
- **Fecha y firmas del responsable de IA responsable y del equipo:** 10/12/2026. Jukeiza (IA responsable), Eli, Fran y Eva.&nbsp;