# Acta de verificación de reproducibilidad — Sprint 16

**Proyecto:** OrientaFP Canarias · Error404 · BM25 / V9  
**Fecha:** 10/12/2026  
**Persona verificadora:** Eli  
**Entorno:** Windows, Python 3.13.17, scikit-learn 1.6.1.  
**Repositorio:** [https\://github.com/Loonyel/IFCD107-error404](https://github.com/Loonyel/IFCD107-error404)  
**Commit verificado**: 0f395b5825329787a01eb64c6bceca832822d227

## Procedimiento y resultados

Se clonó el repositorio en una carpeta nueva, se creó un entorno virtual y se instalaron las dependencias del demostrador. `pip check` no detectó incompatibilidades. La primera ejecución obtuvo 1 prueba superada y 108 errores por la huella del corpus. El diagnóstico mostró `core.autocrlf=true` y `i/lf w/crlf`. Se desactivó la conversión local y se restauró el CSV desde Git: 109 pruebas superadas en 29,54 s.

Se incorporó `.gitattributes` para preservar el corpus y se realizó una nueva clonación con `core.autocrlf=true`. La huella original se conservó. Se verificó el entorno virtual del nuevo clon mediante `sys.executable`, se instalaron dependencias y se ejecutó `python -m pytest -q`: **109 pruebas superadas en 30,48 s**, sin errores ni advertencias mostradas. Streamlit arrancó; FastAPI devolvió HTTP 200 en salud, consulta con fuentes y abstención.

## Evidencias

- [01\_clonacion.png](http://01_clonacion.png): Clon inicial y Python.  
- [02\_dependencias.png](http://02_dependencias.png): Instalación y pip check.  
- [03\_incidencia\_pytest.png](http://03_incidencia_pytest.png): Error inicial.  
- [03\_diagnostico\_sha256.png](http://03_diagnostico_sha256.png): Diagnóstico de huellas y saltos de línea.  
- [03\_pytest.png](http://03_pytest.png): Corrección local y pytest.  
- [04\_demostrador.webp](http://04_demostrador.webp): Respuesta Streamlit (primer clon corregido).  
- [05\_abstencion.webp](http://05_abstencion.webp): Abstención Streamlit (primer clon corregido).  
- [06\_api\_salud.webp](http://06_api_salud.webp): Salud API (captura sustituida).  
- [07\_api\_consulta.webp](http://07_api_consulta.webp): Consulta API (captura sustituida).  
- [08\_api\_abstencion.webp](http://08_api_abstencion.webp): Abstención API (captura sustituida).  
- [09\_clonacion\_final.png](http://09_clonacion_final.png): Nuevo clon y SHA-256.  
- [10\_pytest\_final.png](http://10_pytest_final.png): Pytest definitivo.  
- [11\_demostrador\_final.png](http://11_demostrador_final.png): Ruta del entorno y arranque Streamlit definitivo.  
- [12\_api\_final.webp](http://12_api_final.webp): Swagger definitivo.

## Alcance y conclusión

Reproducción del demostrador y sus pruebas acreditada tras la corrección de Git, sin reentrenar ni modificar las huellas esperadas. Las respuestas visuales de Streamlit pertenecen al primer clon corregido; la última captura acredita el arranque en el definitivo. No se acredita la ejecución integral de los notebooks ni se repitió el test reservado. No se dispone de medición del tiempo total de reproducción.

**Firma o confirmación:** Eli, 10/12/2026.