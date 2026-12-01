# Plan de datos y licencias

**Proyecto:** OrientaFP Canarias (Error404) · **Responsable de datos:** Fran (Sprint 14\) · **Última actualización:** 30/11/2026

> Sin licencia clara no hay proyecto (R2). Si un dato no tiene licencia, no lo uséis: preguntad al docente.

## 1\. Inventario de fuentes

| ID | Nombre del conjunto | Fuente / enlace | Fecha de descarga / actualización | Licencia | ¿Permite uso académico / redistribución? | Formato y tamaño | ¿Datos personales? |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| D1 | centros.csv | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | Actualizado en portal el 09/11/2026; descarga verificada el 30/11/2026.&nbsp; | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), según el [aviso legal del Gobierno de Canarias](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) (apartado 3\) | Sí, con atribución, indicación de cambios y condiciones del portal | CSV; 1472 filas × 33 columnas; 1233240 bytes | Posibles contactos o titulares identificables |
| D2 | ensenanzas-autorizadas-por-centro.csv | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | Actualizado en portal antes del 09/11/2026; descarga verificada el 30/11/2026. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), según el [aviso legal del Gobierno de Canarias](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) (apartado 3\) | Sí, con atribución, indicación de cambios y condiciones del portal | CSV; 14138 filas × 22 columnas; 6671034 bytes | No previstos |
| D3 | ensenanzas-impartidas-por-centro.csv | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | Actualizado en portal antes del 09/11/2026; descarga verificada el 30/11/2026.&nbsp; | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), según el [aviso legal del Gobierno de Canarias](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) (apartado 3\) | Sí, con atribución, indicación de cambios y condiciones del portal | CSV; 18324 filas × 11 columnas; 3901309 bytes | No previstos |
| D4 | servicios-complementarios-por-centro.csv | [Gobierno de Canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias) | Actualizado en portal antes del 09/11/2026; descarga verificada el 30/11/2026.&nbsp; | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), según el [aviso legal del Gobierno de Canarias](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso) (apartado 3\) | Sí, con atribución, indicación de cambios y condiciones del portal | CSV; 972 filas × 5 columnas; 27334 bytes | No previstos |
| D5 | Fichas TodoFP | [Ministerio de Educación, FP y Deportes](https://www.todofp.es/que-estudiar/familias-profesionales.html) | 26/11/2026 | &nbsp;\[Aviso legal de TodoFP\](https\://www\.todofp.es/comunes/aviso-legal.html), apartado 1\. Reproducción total o parcial de textos autorizada, manteniendo su integridad y citando expresamente al Ministerio de Educación, Formación Profesional y Deportes. Condiciones verificadas el 30/11/2026.&nbsp; | Uso académico condicionado; no redistribuir las fichas sin confirmar autorización | HTML; 156 fichas ordinarias consolidadas | No previstos |
| D6 | Normativa FP Adaptada | [BOC, Resolución de 21/02/2025](https://www.gobiernodecanarias.org/boc/2025/046/918.html) | 26/11/2026 | Textos normativos, art. 13 TRLPI | Sí, resúmenes propios con cita | HTML; 7 fichas adaptadas | No |
| D7 | Cualificaciones profesionales | [BOE](https://www.boe.es/) (URL individual en `fuente_salidas`) | 26/11/2026 | Textos normativos, art. 13 TRLPI | Sí, resúmenes propios con cita | HTML/PDF; 6 cualificaciones | No |
| D8 | Catálogos y folletos TodoFP 2026 | TodoFP | Aportados 26/11/2026 | Condiciones específicas pendientes | Solo apoyo de identificación; no redistribuir PDF sin verificar | PDF; 4 catálogos y 26 folletos | No previstos |

Licencias frecuentes (orientativo, léelas siempre en la fuente):

- **CC BY 4.0:** libre uso con atribución. **CC BY-SA:** además, misma licencia al redistribuir. **CC BY-NC:** solo uso no comercial. **CC0:** dominio público.  
- **Licencias de datos abiertos de administraciones:** normalmente exigen citar la fuente y la fecha.  
- **Kaggle / Hugging Face:** cada conjunto tiene su propia licencia; **no asumas** que es libre.

## 2\. Descripción de las variables (diccionario de datos)

| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
| :---- | :---- | :---- | :---- | :---- | ----: |
| CodigoCentro | Identificador | — | Código del centro | Código oficial | 5.59 % |
| CodigoEstudio | Identificador | — | Código de enseñanza | Código oficial | 5.59 % |
| DenominacionCentro | Texto | — | Nombre del centro | Denominación oficial | 5.59 % |
| Isla | Texto | — | Isla del centro | Islas de Canarias | 9.68 % |
| Municipio | Texto | — | Municipio del centro | Municipios de Canarias | 9.68 % |
| Nivel | Texto | — | Nivel formativo | Niveles FP | 0.00 % |
| Familia | Texto | — | Familia profesional | Familias oficiales | 0.00 % |
| Estudio | Texto | — | Enseñanza o ciclo | Títulos oficiales | 0.00 % |
| Modalidad | Texto | — | Modalidad de impartición | Valores originales | 5.59 % |
| CursoEscolar | Texto | Curso | Periodo de oferta | Curso registrado | 5.59 % |
| texto | Texto | — | Documento indexado | Texto no vacío | 0.00 % |
| palabras | Entero | Palabras | Longitud del documento | Entero positivo | 0.00 % |
| id\_documento | Texto | — | Identificador único | ID de oferta o FPINFO | 0.00 % |
| tipo\_documento | Texto | — | Clase documental | `oferta` / `informacion_fp` | 0.00 % |
| fuente | Texto | — | Procedencia | Fuente registrada | 0.00 % |
| licencia | Texto | — | Condiciones de reutilización | Licencia o régimen aplicable | 0.00 % |
| fuente\_atribucion | Texto | — | Referencia de atribución | Referencia registrada | 0.24 % |
| fecha\_consulta | Fecha | Día | Consulta de ficha | Fecha ISO | 94.41 % |
| fuente\_salidas | Texto | — | Fuente normativa de ocupaciones | URL oficial | 99.76 % |
| alcance\_aprobacion | Texto | — | Alcance de revisión | Estructural o normativa | 94.41 % |
| codigo\_cualificacion | Texto | — | Código de cualificación | Código oficial | 99.76 % |
| requisitos\_acceso | Texto | — | Vías de acceso | Información oficial | 94.41 % |
| salidas\_profesionales | Texto | — | Ocupaciones relacionadas | Información oficial | 94.41 % |
| continuidad\_estudios | Texto | — | Opciones posteriores | Información disponible | 94.65 % |

## 3\. Informe de calidad del dato (resumen del EDA)

| Aspecto | Hallazgo | Acción tomada y justificación |
| :---- | :---- | :---- |
| Nulos | 119 documentos de oferta sin isla ni municipio (4,33 %); los centros IES Noroeste, IES Profesor Antonio Cabrera Pérez e IES San Marcos carecen de fila en `centros.csv`; 7 fichas adaptadas sin continuidad; nulos estructurales según tipo documental. | Conservamos los nulos sin inferir ni inventar datos; documentamos el hueco del portal en `centros.csv`. Los porcentajes del diccionario corresponden al corpus completo. |
| Duplicados y claves | 2.914 IDs únicos; 419 combinaciones asociadas a 163 fichas; 0 filas duplicadas exactas. Dos programas de FP Adaptada de Comercio comparten `clave`, aunque tienen identificadores distintos. | Deduplicamos fichas conservando el mapa de correspondencias y empleamos siempre el identificador único (`id_documento`), no `clave`. |
| Validación de fichas y ambigüedad | El campo `aprobada = SI` en las 163 fichas indica validación automática/estructural (con alcance normativo cuando procede), pero 154 fichas siguen pendientes de revisión humana y 153 de cotejo externo directo. Además, `requisitos_acceso` tiene solo 22 textos distintos (uno repetido 73 veces). | Documentamos el alcance real de `aprobada` para evitar falsas garantías; en las preguntas y consultas sobre acceso identificamos explícitamente el ciclo. |
| Formatos y tipos | CSV y texto; identificadores y fechas diferenciados; 288 ratios fuera de rango intercuartílico y 192 denominaciones con «Semi.». | Normalizamos claves y conservamos curso, ratios y denominaciones originales para revisión humana. |
| **Sesgo de muestreo** (¿quién o qué falta en los datos?) | Oferta principalmente 2025/26 (18.323 registros de 2025/26 y 1 de 2024/25 en impartidas); cobertura desigual por isla; sin resultados laborales individuales. | Mostramos el curso por registro y no inferimos plazas actuales ni empleabilidad. |
| Desequilibrio de clases / periodos | 2.751 documentos de oferta y 163 fichas informativas consultadas en 2026\. | Diferenciamos tipos documentales y fechas de consulta frente al curso académico. |
| **Fuga de datos potencial** (variables que no se conocen al decidir) | Riesgo de ajustar la recuperación con las preguntas finales de test ya consultadas. | No ajustamos con el test; antes del S15 añadiremos al menos 12 preguntas nuevas de desarrollo y, si se usa el test para ajustar, se creará uno nuevo independiente. |

## 4\. Linaje del dato (de dónde viene y qué le hemos hecho)

```
Fuente original → descarga (fecha, versión) → limpieza (script) → variables derivadas (script) → partición train / val / test → modelo
```

- **Script de descarga / preparación:** `sprint-14/descargar_datos.py` para descargar los cuatro CSV originales, registrar fuentes, fechas y licencias, y verificar sus huellas SHA-256 sin sobrescribir las copias originales.&nbsp;  
- Hemos verificado los archivos locales con \`python descargar\_datos.py \--solo-verificar\` (1,59 s). El 30/11/2026 hemos comprobado la descarga directa de los cuatro CSV originales desde Google Colab en una carpeta vacía, con un tiempo total de 6,90 s, código de salida 0 y coincidencia de las cuatro huellas SHA-256.  
- Utilizamos `01_eda.ipynb` para la limpieza, preparación y análisis, y `00_recopilacion_todofp.ipynb` y `00b_contraste_todofp.ipynb` para recopilar y contrastar las fichas; revisión estructural en `revision_aprobada.csv` y consolidación en los CSV definitivos (`informacion_fp_oficial.csv`, `mapa_ensenanzas_fichas.csv` y `corpus_fp_canarias_ampliado.csv`). El script de descarga no reconstruye por sí solo el corpus ampliado.  
- **Huella (hash) del conjunto final:** `be86c43d3f3604ff07fafebb13acba86a2899f19af6cf1eea4d0099445e9765f` (SHA-256 de `corpus_fp_canarias_ampliado.csv`, 2.914 × 24, 3.012.712 bytes).  
- **¿Se puede recrear todo desde el README?** Sí, partiendo de los CSV verificados en el repositorio y ejecutando en orden verificación, `01_eda.ipynb` y `02_baseline.ipynb` (\~13,64 s).

## 5\. Partición de datos

- **Estrategia:** Separación de preguntas de desarrollo y test por grupos de intención; corpus fijo indexado con TF-IDF. No hay entrenamiento supervisado.  
- **Tamaños:** Entrenamiento no aplica (2.914 documentos indexados) · desarrollo/validación 12 preguntas · test 40 preguntas (20 directas, 8 de varias fuentes, 8 sin respuesta y 4 de intento de engaño).  
- **Justificación de por qué evita fugas:** Mantenemos conjuntos separados sin preguntas literalmente idénticas, sin evidencias compartidas y con similitud máxima de 0,24 entre preguntas de ambos conjuntos. El test se consultó una sola vez para medir el baseline sin ajustar el modelo: **Hit@1 13/28 (46,43 %)** y **Hit@5 19/28 (67,86 %)** sobre las 28 preguntas evaluables por recuperación (las 12 preguntas sin respuesta o de engaño no aplican a estas métricas). Esta medición queda registrada con su salida trazable en `02_baseline.ipynb` y no se volverá a usar el test para ajustar modelos; si se empleara para mejorar el sistema, se creará otro test independiente. Antes de ajustar en S15 añadiremos al menos 12 preguntas nuevas de desarrollo sobre acceso, salidas, varias fuentes y sin respuesta.  
- **Huellas de partición (SHA-256)**:  
- Test corregido: \`77aa84dfc51fcff8ab02982660bdd047e69cbdf45c40618a5448dfbe0ef13250\`.  
- Desarrollo: \`6c51ff8f951c6ed44ecfddb430085a8cd5953fce75fcb86fe18082fc0d3155ee\`.  
- Test actualizado el 30/11/2026 según las correcciones del docente, sin volver a ejecutar la evaluación. Ratificación pendiente.

## 6\. Privacidad y RGPD

- **¿Hay datos personales?** Posibles datos identificativos en contactos y titularidad de centros originales; no previstos en el corpus. Excluimos contactos innecesarios; si detectamos datos personales, consultaremos la base legal con el docente y restringiremos el acceso.  
- **¿Hay datos de menores, salud, biometría u otras categorías especiales?** No recogemos datos individuales de menores ni categorías especiales; la normativa de FP Adaptada es información general. No solicitaremos ni persistiremos datos sensibles en las consultas al asistente.  
- **Datos que no subiremos al repositorio:** Consultas identificables, contactos personales innecesarios, diagnósticos, fotografías y archivos con datos sensibles (excluidos mediante `.gitignore`).

## 7\. Atribución y cita (pegar tal cual en la memoria)

> Gobierno de Canarias, Centros educativos de Canarias, oferta principalmente 2025/26, copias revisadas el 26/11/2026 (`centros.csv` actualizado en portal el 09/11/2026 y los tres recursos restantes antes de esa fecha; no se atribuye automáticamente la fecha general de actualización del catálogo del 10/11/2026 a la copia local), [https\://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias](https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias), CC BY 4.0 según el aviso legal del Gobierno de Canarias (apartado 3): [https\://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/) y [https\://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso](https://datos.canarias.es/portal/aviso-legal-y-condiciones-de-uso). Hemos filtrado, limpiado, unido y transformado los datos. Conservaremos atribución, metadatos y fechas de actualización disponibles, sin alterar su significado ni insinuar respaldo oficial. Ministerio de Educación, Formación Profesional y Deportes, TodoFP, fichas consultadas el 26/11/2026, [https\://www\.todofp.es/que-estudiar/familias-profesionales.html](https://www.todofp.es/que-estudiar/familias-profesionales.html); aviso legal propio, no CC BY 4.0; copias de trabajo locales sin redistribuir. Gobierno de Canarias, BOC n.º 46, Resolución de 21/02/2025, [https\://www\.gobiernodecanarias.org/boc/2025/046/918.html](https://www.gobiernodecanarias.org/boc/2025/046/918.html); BOE, disposiciones de cualificaciones enlazadas en las fichas; resúmenes propios de textos normativos (art. 13 TRLPI). Proyecto independiente, sin patrocinio oficial.
