# Visto bueno final · Error404 (OrientaFP Canarias) · 13/12/2026

Repo `Loonyel/IFCD107-error404`, HEAD `5a90a97` (11/12, 14:28 UTC). Clon limpio anónimo, solo lectura. Python 3.13.18 con `sprint-16/demostrador/requirements.txt`.

## Veredicto: VISTO BUENO (concedido por el docente el 13/12/2026)

Lo técnico está cerrado y se reproduce. Queda una nota, que no bloquea el visto bueno:

> **Nota sobre las autoevaluaciones S16:** siguen sin corregir desde el 11/12. Eli, Eva y Fran contestan «Sí» a la coevaluación con la parte 2 en blanco; reproducibilidad = 4 con el texto «falta confirmar la etiqueta» (ya existe); quedan huecos y textos de plantilla (Eva, Eli, Jukeiza). Conviene que las rehagan antes de la defensa.

## Arreglado desde el 11/12
- **Etiqueta `v1.0-entrega` creada** (apunta a `f8d5dac`, 11/12 12:25 UTC, antes de las 14:30). Contiene el demostrador completo. Los commits posteriores solo cambian 2 README, `sprint-17/Storytelling.md` y `sprint-17/presentacion_defensa.pptx.pdf`; el código no cambia.
- **`requirements.txt` de la raíz** ya es real (9 paquetes fijados, igual que el del demostrador).
- **Licencia**: `LICENSE` creado y README dice MIT. Sin huecos «[MIT / propia]».
- **Limpieza**: borrados `old/`, `revision_docente/` de S14/S15 y los `__pycache__`.
- **Sección «Revisión con la rúbrica» sin firmar**: ya no está en el README; ahora hay «Verificación externa del docente» con mis cifras.
- **S17**: `Storytelling.md` y `presentacion_defensa.pptx.pdf` subidos; el árbol del README ya cita `storytelling.md`.
- `pytest -q` desde clon limpio: **109 pasan** en 15,4 s.

## Sigue pendiente
1. **Autoevaluaciones S16 sin cambios** (`sprint-16/autoevaluacion_*.md`):
   - Eli, Eva y Fran: «Sí» a «¿Cada integrante ha entregado su coevaluación?» mientras su parte 2 está toda en «……». La etiqueta ya existe, así que ese «Sí» ahora es cierto.
   - Reproducibilidad = 4 en las cuatro, pero Eli, Eva y Fran escriben que «falta confirmar el README y la etiqueta» (la etiqueta ya existe) y Jukeiza conserva los textos de ayuda de la plantilla («cámbialo a Sí…»).
   - Eva deja `[Eva: concretar las comprobaciones…]` y Eli «lo que he comprobado a mano es concretar las comprobaciones personales» (frase sin sentido).
   - Fix: rellenar o marcar «no procede» la parte 2, quitar textos de ayuda/huecos, y alinear el «Sí» de coevaluación con lo que se entregue al docente.
2. **Vídeo plan B** (Drive): sigue sin poder abrirse desde aquí (proxy). Comprobar en ventana de incógnito.
3. Menores: quedan dos `.zip` antiguos (`sprint-12/…zip`, `sprint-14/…/resultados_contraste.zip`); en `sprint-17/` siguen los PDF de la prueba objetiva Modelo A/B/C/A_Eli, que no parecen de la entrega; memoria de 17 páginas frente a 10–15 (decisión tuya); la independencia de la prueba en limpio (acta de «Eli», commit `0f395b5`) no se puede verificar desde GitHub.

## Límites
No abrí el vídeo ni probé Windows; Streamlit/FastAPI no se rearrancaron hoy (el código del demostrador no cambia desde el 11/12; commit `c5a99d1`). No leí la presentación ni el storytelling nuevos con detalle.
