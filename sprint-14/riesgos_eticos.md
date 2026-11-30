# 

# Plan ético y registro de riesgos

**Proyecto:** OrientaFP Canarias (Error404) · **Responsable de IA responsable:** Eva · **Versión vigente:** S14

> Este documento **actualiza el checklist de IA responsable del Sprint 1** (M8, UD 8.5) para el proyecto final (requisito **R6**). Se rellena en el Sprint 14 (plan inicial), se revisa al final del Sprint 15 y se **cierra al final del Sprint 16** (congelación) con evidencias. No es un trámite: cada respuesta debe apoyarse en algo que se pueda comprobar en el repositorio. **Cómo se actualiza:** conserva vuestras respuestas del Sprint 1 (columna «S1» si las tenéis), y en cada sprint anota en la columna correspondiente qué ha cambiado y la evidencia.

## Parte A · Checklist ético (versión proyecto final)

Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica (justificar).

### A1. Propósito y proporcionalidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Qué problema resolvemos y para quién? ¿Es necesario usar IA o basta una regla simple? |  | ◐ |  |  | Ficha: orientación; comparar con búsqueda simple |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? |  | ✔ |  |  | Registro R-01 a R-08 |
| ¿Hay usos indebidos previsibles (dual use)? ¿Qué **no** debe hacerse con el resultado? |  | ✔ |  |  | Parte B y registro R-05 |

### A2. Datos y privacidad (RGPD / LOPDGDD)

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Hay **datos personales**? ¿Cuáles? ¿Podemos evitarlos (minimización)? |  | ◐ |  |  | Corpus sin datos de alumnado; revisar contactos y consultas |
| ¿Base legal y finalidad claras? ¿Se informa a las personas? |  | ◐ |  |  | Parte B; proveedor pendiente |
| ¿Datos sensibles (salud, biometría, menores, origen…)? Si sí, ¿justificado y autorizado? |  | ◐ |  |  | No solicitar datos de menores; controles pendientes |
| ¿Se pueden reidentificar personas a partir de los datos o de las salidas del modelo? |  | ◐ |  |  | Revisar texto libre y contactos antes de publicar |
| ¿Licencia de los datos compatible con el uso? ¿Se ha citado la fuente? |  | ✔ |  |  | Plan de datos: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), según el [aviso legal del Gobierno de Canarias](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso)&nbsp; |
| ¿Se guardan datos de usuarios en el demostrador? ¿Dónde y cuánto tiempo? |  | ✘ |  |  | Demo aún no creada; no persistir consultas |

A3. Sesgo y equidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Quién falta o está infrarrepresentado en los datos (sesgo de muestreo)? |  | ◐ |  |  | EDA: distribución desigual por isla |
| ¿Hay variables proxy de atributos protegidos (edad, sexo, origen, discapacidad, ubicación)? |  | ◐ |  |  | Isla puede afectar cobertura; no perfilar usuarios |
| ¿Se ha medido el rendimiento **por subgrupos** (país, isla, cultivo, ciclo, franja horaria…)? |  | ✘ |  |  | Evaluación por isla pendiente |
| ¿Se han aplicado y evaluado medidas de mitigación (reponderar, umbrales, revisión humana)? |  | ✘ |  |  | Mitigaciones aún sin evaluar |

### A4. Transparencia y explicabilidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿El usuario sabe que interactúa con un sistema de IA? (obligatorio en chatbots) |  | ✘ |  |  | Aviso previsto en demo |
| ¿Se explica qué variables pesan (permutación / SHAP / Grad-CAM) y con qué límites? |  | ◐ |  |  | Baseline TF-IDF; explicación de recuperación pendiente |
| ¿Se muestra la **incertidumbre** (probabilidad, intervalo, «no sé»)? |  | ✘ |  |  | Abstención pendiente |
| ¿Existe *model card* con usos previstos, límites y métricas? |  | ✘ |  |  | Model card pendiente |

### A5. Supervisión humana y robustez

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Hay una persona que revisa las decisiones importantes y puede corregir? |  | ◐ |  |  | Derivar a orientación humana; mecanismo pendiente |
| ¿Qué ocurre con entradas fuera de distribución, errores del usuario o eventos atípicos? |  | ◐ |  |  | Set de preguntas incluye engaños; pruebas pendientes |
| ¿Se ha probado con datos reales distintos a los de entrenamiento (generalización)? |  | ✘ |  |  | Test reservado |
| ¿Hay riesgo de sobreconfianza del usuario en la salida del modelo? ¿Cómo se avisa? |  | ◐ |  |  | Avisos previstos; R-01 y R-05 |

### A6. Impacto y sostenibilidad

| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
| :---- | :---- | :---- | :---- | :---- | :---- |
| ¿Impacto social, laboral o ambiental (coste de cómputo, energía)? |  | ◐ |  |  | Beneficio y coste de cómputo por medir |
| ¿Se ha elegido el modelo más simple que cumple el objetivo? |  | ◐ |  |  | Baseline disponible; comparación pendiente |

## Parte B · Clasificación normativa preliminar

| Cuestión | Respuesta y justificación |
| :---- | :---- |
| ¿Trata datos personales? ¿De qué tipo? | No se necesitan datos personales del alumnado; las consultas podrían incluirlos y los CSV originales pueden contener contactos identificables. Revisar antes de publicar. |
| Base legal / finalidad (si aplica) | Finalidad informativa académica; no recoger datos personales. Si se tratan, determinar base legal y aviso con docente antes de desplegar. |
| ¿Necesitaría una evaluación de impacto (EIPD)? | En principio no para prototipo con consultas ficticias y sin perfiles; reevaluar si hay tratamiento de menores o alto riesgo. |
| **Nivel de riesgo AI Act:** inaceptable · alto · limitado (obligaciones de transparencia) · mínimo | Limitado, preliminar: chatbot informativo, sin evaluación de admisión. Confirmar con docente. |
| Obligaciones que se derivan (transparencia, supervisión humana, documentación…) | Avisar de interacción con IA, citar fuentes y curso, explicar límites, derivar a orientación humana; documentar privacidad. |
| ¿El sistema toma o apoya **decisiones sobre personas**? (educación, empleo, servicios esenciales…) | Apoya la búsqueda de opciones; no puntúa, selecciona ni decide acceso a FP. |

*Orientación general (verifica el calendario y el texto vigente con el docente antes de fijar la clasificación): un sistema que solo predice demanda agregada suele ser de riesgo **mínimo**; un chatbot que informa a personas tiene obligaciones de **transparencia** (riesgo limitado); un sistema que evalúe o decida sobre el acceso de personas a la educación, al empleo o a servicios esenciales entra en el ámbito de **alto riesgo**.*

## Parte C · Registro de riesgos

**Probabilidad (P)** y **impacto (I)** de 1 (bajo) a 3 (alto). **Nivel \= P × I:** 1-2 bajo · 3-4 medio · 6-9 alto (los altos requieren mitigación evaluada).

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo (datos / modelo / uso / legal / técnico) | P | I | Nivel | Medida de mitigación | Responsable | Estado (abierto / mitigado / aceptado) | Cómo se evaluó la mitigación (prueba, métrica, resultado) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| R-01 | Oferta 2025/26 presentada como vigente: alumnado puede perder opciones | datos | 3 | 3 | 9 (alto) | Mostrar curso y no afirmar vigencia; probar preguntas sobre 2026/27 | Fran | abierto |  |
| R-02 | Inventar requisitos o salidas no presentes en corpus | modelo | 3 | 3 | 9 (alto) | Exigir evidencia y abstención; probar preguntas sin respuesta | Jukeiza | abierto |  |
| R-03 | Confundir enseñanza autorizada con impartida | datos | 2 | 3 | 6 (alto) | Usar impartidas para oferta y etiquetar autorización; contrastar registros | Fran | abierto |  |
| R-04 | Menor introduce nombre, DNI o notas en chat | legal | 2 | 3 | 6 (alto) | Aviso, no persistir consultas y revisar proveedor; probar con datos ficticios | Eva | abierto |  |
| R-05 | Usar chatbot como decisión de admisión | uso | 2 | 3 | 6 (alto) | Aviso explícito y derivación a orientación; probar solicitudes de admisión | Eva | abierto |  |
| R-06 | Menor cobertura de islas pequeñas o FP adaptada (52 registros) | modelo | 2 | 3 | 6 (alto) | Medir recuperación por isla y nivel; mostrar límites | Jukeiza | abierto |  |
| R-07 | Redistribuir CSV o corpus sin respetar atribución | legal | 3 | 3 | 9 (alto) | Verificar aviso legal y conservar atribución | Fran | abierto | Licencia revisada; comprobar atribución en publicación final |
| R-08 | Instrucciones maliciosas en preguntas para inventar centros | modelo | 2 | 3 | 6 (alto) | Ignorar instrucciones ajenas al objetivo; probar cuatro ataques reservados | Jukeiza | abierto |  |

**Ejemplos de riesgos según el brief (no los copies: adáptalos con vuestras cifras):**

- *Brief 1 / 4 (series):* rotura de la serie por un suceso atípico; uso de la previsión para restringir el acceso o discriminar mercados; errores de sobrepredicción con coste en infraestructura.  
- *Brief 2 (cultivos):* fotos de laboratorio con fondo uniforme que no generalizan; sobreconfianza en un diagnóstico que es solo orientativo; sesgo por cultivos o enfermedades infrarrepresentadas.  
- *Brief 3 (asistente FP):* alucinaciones y desinformación al alumnado; falta de transparencia sobre el asistente; que se use para tomar decisiones sobre personas; datos personales en las preguntas de los usuarios.  
- *Libre:* \_\_\_\_\_\_

## Parte D · Cierre (final del Sprint 16\)

- ¿Qué riesgos altos quedaron mitigados y con qué evidencia? \_\_\_\_\_\_  
- ¿Qué riesgos **residuales** aceptamos y se comunican al cliente? \_\_\_\_\_\_  
- Limitaciones y usos no permitidos (pasan a la *model card* y a la memoria): \_\_\_\_\_\_  
- Fecha y firmas del responsable de IA responsable y del equipo: \_\_\_\_\_\_