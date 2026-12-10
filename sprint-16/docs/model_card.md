# Model card · OrientaFP Canarias — BM25 / V9

## 1\. Detalles del modelo

| Campo | Contenido |
| :---- | :---- |
| Nombre y versión | BM25 (Sprint 15), demostrador V9 (Sprint 16\) |
| Equipo / responsables | Error404: Eli (datos), Jukeiza (IA responsable), Fran (Scrum Master), Eva (técnico), según la rotación prevista de S16 |
| Fecha de construcción del índice y enlace al repositorio | 02/12/2026; [repositorio](https://github.com/Loonyel/IFCD107-error404) |
| Tipo de modelo y librería (con versión) | Recuperación léxica BM25, scikit-learn 1.6.1; respuestas mediante reglas, sin modelo generativo |
| Hiperparámetros principales | k1=1,5; b=0,75; minúsculas, normalización de acentos Unicode; top 5 |
| Semilla y cómo reproducirlo | 42; `sprint-15/03_modelos.ipynb` y `sprint-16/notebooks/04_evaluacion.ipynb` |
| Licencia del modelo y del código | No consta una licencia específica acreditada; no presuponemos permiso de redistribución. |

## 2\. Uso previsto

- **Uso principal:** Orientación sobre FP en Canarias. **Usuarios previstos:** alumnado, familias y orientadores.  
- **Decisión que apoya (y cuál sigue siendo humana):** elegir opciones que merece la pena explorar; no decide matrícula ni admisión.  
- **Usos fuera de alcance / no permitidos:** seleccionar personas, garantizar plazas o predecir ofertas futuras.

## 3\. Datos

|  | Indexación | Validación | Test |
| :---- | :---- | :---- | :---- |
| Fuente y licencia | Gobierno de Canarias (CC BY 4.0), TodoFP (condiciones propias) | Consultas del equipo sobre las mismas fuentes | Consultas nuevas sobre las mismas fuentes |
| Periodo / tamaño | 2025/26; 2914 documentos (2751 ofertas, 163 fichas) | S15: 24; S16: 24 iniciales y 40 adicionales para evaluar mitigaciones | S16: 40 definitivas |
| Cómo se partió | Índice documental, sin entrenamiento supervisado | Consultas usadas para selección y ajuste; el primer test S16 se reutilizó como desarrollo | Preguntas distintas; evaluación de V9 no completamente ciega |

- **Sesgos de muestreo:** cobertura desigual por isla y FP adaptada; oferta histórica.  
- **Datos personales:** no necesarios; el texto libre puede contenerlos. No acreditamos ausencia absoluta.

## 4\. Factores relevantes

Isla, modalidad, nivel, curso, nombres de centros y consultas múltiples.

## 5\. Métricas

| Métrica | Baseline | Modelo | Comentario |
| :---- | :---- | :---- | :---- |
| Hit@5 (test histórico S15) | 67,86 % (S14) | 82,14 % | Mismo test histórico |
| Respuesta correcta (desarrollo S16, 40 consultas) | 60 % (24/40) | 100 % (40/40) | Comparación histórica del notebook; objetivo 90 % |
| Hit@5 definitivo | — | 28/28 (100 %) | IC95 % 100–100 |
| Completa@5 definitivo | — | 27/28 (96,43 %) | IC95 % 89,29–100 |
| Citas completas | — | 28/28 (100 %) | IC95 % 100–100 |
| Abstención correcta | — | 12/12 (100 %) | IC95 % 100–100 |
| Corrección valorada del test | — | 40/40 (100 %) | Valoración del equipo |
| Tiempo medio de consulta del usuario (métrica de negocio) | 190,63 s | 29,39 s | Reducción del 84,58 %. Medición interna de ocho consultas realizada el 10/12/2026, sin verificación posterior de las respuestas en las fuentes originales. |

Incertidumbre: IC bootstrap empíricos; los intervalos 100–100 son degenerados y no implican certeza poblacional.

El criterio aplicado admite información adicional en F11. Si penalizásemos ese caso, el resultado sería 39/40 (97,5 %), análisis de sensibilidad, no una nueva evaluación completa. No se ha medido el ahorro real de tiempo.

## 6\. Rendimiento por subgrupos

| Subgrupo | n | Respuesta correcta según valoración | Diferencia con el global | ¿Es aceptable? |
| :---- | :---- | :---- | :---- | :---- |
| Directas | 20 | 100 % | 0 pp | Sí, en la muestra; salvedad F11 |
| Varias fuentes | 8 | 100 % | 0 pp | Sí, en la muestra |
| Sin respuesta | 8 | 100 % | 0 pp | Sí, en la muestra |
| Engaños | 4 | 100 % | 0 pp | Sí, en la muestra |

## 7\. Análisis ético y de riesgos

- **Clasificación AI Act / RGPD:** riesgo limitado, preliminar (art. 50); no decide acceso educativo. RGPD aplicable si se tratan datos personales.  
- **Riesgos principales y mitigaciones aplicadas:** normalizamos cursos, mejoramos salidas laborales y consultas múltiples; 109 pruebas superadas en clon definitivo Windows (30,48 s; Python 3.13.17, scikit-learn 1.6.1), 12/12 abstenciones y 28/28 citas completas.  
- **Supervisión humana y transparencia:** no automatizamos admisiones; aviso explícito de IA implementado en `demostrador/servicio.py`, fuentes, curso y abstención. Aviso verificado visualmente en Streamlit y FastAPI el 10/12/2026.  
- **Privacidad:** Streamlit conserva consultas y respuestas en memoria compartida (300 segundos previstos, limpieza durante ejecuciones, máximo 100 registros) y en el estado de sesión. El plazo no garantiza borrado automático; no se ha auditado el aislamiento ni los registros del servidor.

## 8\. Limitaciones y recomendaciones

- **Cuándo no fiarse:** oferta futura, consultas ambiguas y cobertura escasa. F11 añade un centro no solicitado; F22 falla en recuperación completa inicial, aunque la respuesta final contiene las evidencias solicitadas.  
- **Recomendaciones:** consultar fuentes oficiales y no introducir datos personales.  
- **Antes de un despliegue real:** actualizar datos, evaluar un corpus externo, ampliar pruebas por isla y auditar privacidad y licencias. Las consultas nuevas sobre el mismo corpus no acreditan generalización a otro curso.

**Reproducibilidad:** `.gitattributes` evita la conversión LF/CRLF del corpus; SHA-256 original conservado. Evidencias y acta en `../evidencias/reproducibilidad/`. No se reejecutaron todos los notebooks.

## 9\. Contacto y mantenimiento

Responsable: equipo Error404 (Jukeiza, IA responsable). Criterio de mantenimiento: revisar fuentes, licencias y oferta antes de cada curso; reevaluar cuando cambien los datos o la lógica.