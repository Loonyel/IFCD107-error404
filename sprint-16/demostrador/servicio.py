"""Carga compartida y validación de entradas del demostrador."""
import os
from pathlib import Path
from logica import OrientaFP

AVISO = ('Somos un asistente de IA de orientación educativa. Utilizamos oferta de FP de Canarias del curso 2025/26 y fichas informativas. Podemos omitir ofertas o interpretar mal consultas; los datos pueden estar desactualizados. No decidimos admisiones ni garantizamos plazas. No introduzcas datos personales.')

def cargar():
    raiz = Path(os.environ.get('ORIENTAFP_S15', Path(__file__).resolve().parents[2] / 'sprint-15'))
    return OrientaFP(raiz / 'archivos_necesarios/corpus_fp_canarias_ampliado.csv', raiz / 'modelo_candidato.joblib')

def consultar(asistente, pregunta):
    if not isinstance(pregunta, str) or len(pregunta) > 1000:
        return {'estado':'abstencion','respuesta':'Introduce una pregunta de hasta 1000 caracteres.','fuentes':[], 'recuperados':[]}
    return asistente.responder(pregunta)
