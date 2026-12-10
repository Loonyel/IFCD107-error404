# Autoevaluación y coevaluación · «Entrega final: evaluar, demostrar y documentar»

**Para qué sirve:** antes de entregar, cada persona se puntúa a sí misma (**autoevaluación**) y valora el trabajo de otra persona o equipo (**coevaluación**, durante la *review*). Se puntúa con la [rúbrica del reto](http://entrega_y_rubrica.md), de 1 a 4\.

> **Ojo:** la nota del **proyecto** usa la rúbrica de 100 puntos (documento de briefs). Esta hoja usa los cuatro criterios de los retos y sirve para la nota del sprint y para que reflexionéis antes de entregar.

> La coevaluación **confidencial del equipo** (Anexo B, con el reparto del trabajo) es otro documento: [`plantilla_coevaluacion.md`](../1_Trabajar/plantillas/plantilla_coevaluacion.md), que se entrega **directamente al docente**. Esta hoja es la del reto y se sube al repositorio.

**Cómo se rellena y se sube (sin instalar nada):** cada persona entrega **su propio archivo**, con su cuenta de GitHub. Es el mismo procedimiento que el del entregable ([guía completa: cómo subir a GitHub](../../../../material/5.%20Como_entregar_en_GitHub.md)).

1. **Consigue el texto de este archivo.** Elige una de las dos formas:  
   - **Copiar:** en la página del archivo pulsa el botón **Raw** (arriba a la derecha, junto a los iconos del archivo). Se abre el texto sin formato: pulsa `Ctrl + A` (seleccionar todo) y `Ctrl + C` (copiar).  
   - **Descargar:** pulsa los **tres puntos ⋯** (arriba a la derecha) → **Download**. Cambia el nombre del archivo descargado a `autoevaluacion_nombre.md` (ver el paso 3\) y salta al paso 2b.  
2. Entra en el repositorio de tu equipo → carpeta `sprint-16/` y, según lo que hayas hecho en el paso 1:  
   - **2a (copiado):** **Add file → Create new file**, escribe el nombre (paso 3\) y pega el texto con `Ctrl + V`.  
   - **2b (descargado):** **Add file → Upload files**, arrastra tu archivo ya renombrado y pulsa **Commit changes**. Después ábrelo y pulsa el lápiz ✏️ para rellenarlo.  
3. **Nombre del archivo:** `autoevaluacion_nombre.md`, con tu nombre, en minúsculas, sin espacios ni tildes (por ejemplo `autoevaluacion_marta.md`). Si dos personas usan el mismo nombre, la segunda borra lo de la primera.  
4. Sustituye los `……` por tus respuestas **sin borrar las barras `|` de las tablas**. Para ver cómo queda, pulsa **Preview**.  
5. Pulsa **Commit changes**, escribe un mensaje corto («Subo mi autoevaluación») y confirma. **Sin ese botón no se guarda nada.**  
6. Para completarlo en otro momento: abre tu archivo → lápiz ✏️ → cambia → **Commit changes**.

**Quién rellena qué:**

- **Parte 1 (autoevaluación):** la rellenas tú sobre **tu** trabajo y el de tu equipo.  
- **Parte 2 (coevaluación):** la rellenas tú, en **tu mismo archivo**, sobre el trabajo de **la persona o el equipo que te toca revisar** (el docente te lo indica en la *review*). No escribas en el archivo de otra persona: cada cual sube lo suyo, y vuestra revisión se la comentáis también de palabra.

Volver a la [ficha del reto](../3_Consultar/Reto_Sprint_16.md).

---

## 1\. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Jukeiza

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
| :---- | :---- |
| ¿La evaluación en test se hizo una sola vez, con gráficos y análisis de errores? | SI. Se incluye el notebook `04_evaluacion.ipynb` con la evaluación final.&nbsp; |
| ¿Hay rendimiento por subgrupos y una mitigación aplicada **y medida**? | SI. Se aporta evidencia del análisis de abstención/mitigación en `05_abstencion.webp`&nbsp; |
| ¿El registro de riesgos está cerrado y hay clasificación RGPD / AI Act justificada? | A MEDIAS. Se evidencia la parte de privacidad/API en `06_api_salud.webp`, pero no se adjunta el documento explícito de riesgos/AI Act en esta carpeta *(cámbialo a **Sí** si lo tenéis en `docs/`)* .&nbsp; |
| ¿El demostrador funciona desde cero, gestiona entradas erróneas y avisa de la incertidumbre? | SI. Se muestra el demostrador operativo en `04_demostrador.webp` junto con la lógica de abstención (`05_abstencion.webp`).&nbsp; |
| ¿Hay pruebas (`pytest -q`) y vídeo plan B? | A MEDIAS. Están las pruebas unitarias (`03_pytest.png` e incidencia resuelta en `03_incidencia_pytest.png`), pero falta confirmar el vídeo plan B *(pon **Sí** si ya lo tenéis grabado)*.&nbsp; |
| ¿`requirements.txt` con versiones y README probado por otra persona del equipo? | SI. Se documenta el flujo de clonación y dependencias en `01_clonacion.png` y `02_dependencias.png`.&nbsp; |
| ¿Model card y memoria (10–15 páginas) en PDF dentro de `docs/`? | A MEDIAS. No aparecen archivos PDF de `docs/` en este comprimido *(cámbialo a **Sí** si ya están subidos al repositorio)*.&nbsp; |
| ¿Etiqueta `v1.0-entrega` creada antes de las 14:30? | A MEDIAS. Pendiente de verificar en GitHub/GitLab *(cámbialo a **Sí** en cuanto lances el tag)*.&nbsp; |
| ¿Cada integrante ha entregado su coevaluación? | A MEDIAS. Pendiente de confirmar por el resto del equipo *(cámbialo a **Sí** cuando todos la envíen)*.&nbsp; |

Puntúate de 1 a 4 en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| :---- | :---- | :---- | :---- |
| Corrección técnica | 4 | El flujo de evaluación en test (`04_evaluacion.ipynb`), las pruebas (`pytest`) y el demostrador funcional están completos y verificados.&nbsp; | NADA |
| Reproducibilidad | 4 | El entorno se puede levantar desde cero siguiendo el clonado, las dependencias fijadas y el control de integridad (`03_diagnostico_sha256.png`). | NADA |
| Análisis y comunicación al cliente | 3 | Se presentan evidencias visuales claras del demostrador y la gestión de incertidumbre, aunque faltaría adjuntar la memoria final en PDF.&nbsp; | Revisar que la *Model Card* y la memoria en `docs/` traduzcan todas las métricas técnicas a impacto de negocio para el cliente.&nbsp; |
| IA responsable | 3 | Se ha implementado y medido un mecanismo de abstención ante incertidumbre (`05_abstencion.webp`) y controles de salud/datos en la API (`06_api_salud.webp`). | Documentar de forma más exhaustiva el análisis de sesgos por subgrupos y el cierre formal del registro de riesgos RGPD / AI Act.&nbsp; |

&nbsp;

**Lo que más me costó fue** resolver las incidencias en la batería de pruebas automatizadas (`03_incidencia_pytest.png`) y ajustar el umbral de abstención del modelo, **porque** asegurar que el demostrador maneje entradas erróneas sin romper el flujo requiere contemplar muchos casos límite.

**He usado IA para** redactar estructuras de pruebas unitarias, depurar errores de ejecución en `pytest` y revisar la redacción de la documentación, **y lo que he comprobado a mano es** la ejecución limpia del repositorio desde cero (`01_clonacion.png`), los hashes de diagnóstico (`03_diagnostico_sha256.png`), las métricas reales en el notebook de evaluación (`04_evaluacion.ipynb`) y el comportamiento del demostrador (`04_demostrador.webp`).

---

## 2\. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** ……  **Revisado por (yo):** ……

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| :---- | :---- | :---- |
| …… | …… | …… |
| …… | …… | …… |
| …… | …… | …… |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
| :---- | :---- | :---- |
| Corrección técnica | …… | …… |
| Reproducibilidad | …… | …… |
| Análisis y comunicación al cliente | …… | …… |
| IA responsable | …… | …… |

- **Lo que está muy bien:** ……  
- **Lo que yo cambiaría, y por qué:** ……

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».