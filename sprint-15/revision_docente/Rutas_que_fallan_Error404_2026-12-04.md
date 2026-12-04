# Rutas que fallan · Error404 · 04/12/2026

Repo `Loonyel/IFCD107-error404`, commit `2a5d87c`. Los datos reales están en `sprint-14/archivos_necesarios/`:

- 4 CSV originales (`centros.csv`, `ensenanzas-autorizadas-por-centro.csv`, `ensenanzas-impartidas-por-centro.csv`, `servicios-complementarios-por-centro.csv`)
- `corpus_fp_canarias_ampliado.csv`
- `informacion_fp_oficial.csv`
- `mapa_ensenanzas_fichas.csv`
- `control_consolidacion.json`

`preguntas_desarrollo.csv` y `set_preguntas.csv` sí están en `sprint-14/`.

## S14: falla

| Fichero | Dónde busca | Error |
|---|---|---|
| `sprint-14/descargar_datos.py --solo-verificar` | junto al script (`--destino` por defecto = `sprint-14/`) | `FileNotFoundError: sprint-14/centros.csv`. Igual desde la raíz o desde `sprint-14/`. Con `--destino archivos_necesarios` verifica 4/4 SHA-256 |
| `sprint-14/01_eda.ipynb` | `RUTA = Path('.')`, los 4 CSV junto al cuaderno | Si no están, intenta `google.colab.files.upload()` y falla con `ModuleNotFoundError: google` |
| `sprint-14/02_baseline.ipynb` | `.`, `corpus_definitivo/`, `..`, `../corpus_definitivo/` para `corpus_fp_canarias_ampliado.csv` y `preguntas_desarrollo.csv` | No mira `archivos_necesarios/`; mismo error de `google.colab` |

Los dos cuadernos funcionan si se copia el contenido de `archivos_necesarios/` a `sprint-14/`. El README lo manda hacer («Coloca … en `sprint-14/`»), pero en el repo no está hecho.

## S15: el cuaderno funciona, falla el README

- `sprint-15/03_modelos.ipynb` busca en `.`, `archivos_necesarios/` y `../sprint-14/`, y encuentra `sprint-15/archivos_necesarios/` (corpus y preguntas).
- El README de `sprint-15` repite las instrucciones de S14 («colocar los CSV en `sprint-14/`»), que no cuadran con lo que hace el cuaderno.

## Raíz

- `pip install -r requirements.txt` desde la raíz no instala nada: el fichero es la plantilla (el real está en `sprint-15/requirements.txt`).

## Arreglo propuesto

Lo más corto: que `descargar_datos.py` y los dos cuadernos de S14 busquen también en `archivos_necesarios/`, como ya hace el de S15. Alternativa: copiar los ficheros de `archivos_necesarios/` a `sprint-14/`.

Para S14, probar desde una carpeta limpia que `python sprint-14/descargar_datos.py --solo-verificar` funciona, tal como dice el README.
