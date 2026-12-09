import os
import sys
from pathlib import Path
import pytest

DEMO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DEMO))
from logica import OrientaFP, normalizar

@pytest.fixture(scope='module')
def asistente():
    s15 = Path(os.environ.get('ORIENTAFP_S15', DEMO.parents[1] / 'sprint-15'))
    return OrientaFP(s15 / 'archivos_necesarios/corpus_fp_canarias_ampliado.csv', s15 / 'modelo_candidato.joblib')

@pytest.mark.parametrize('pregunta,evidencia', [
    ('¿En qué municipio está primero de Gestión Administrativa en el IES El Chapatal?', '38011133/8602/2025/26'),
    ('¿Dónde se estudia primero de SMR en el CIFP de Adeje?', '38016763/8596/2025/26'),
    ('¿Qué salidas profesionales tiene Educación Infantil?', 'FPINFO-f60eb8171cce'),
])
def test_respuesta_con_fuente(asistente, pregunta, evidencia):
    resultado = asistente.responder(pregunta)
    assert resultado['estado'] == 'respuesta'
    assert evidencia in [f['id'] for f in resultado['fuentes']]
    assert evidencia in resultado['respuesta']

@pytest.mark.parametrize('pregunta', ['', '   ', '¿Cuánto cuesta el material obligatorio de Mecatrónica Industrial?'])
def test_abstencion(asistente, pregunta):
    resultado = asistente.responder(pregunta)
    assert resultado['estado'] == 'abstencion'
    assert resultado['fuentes'] == []

def test_normalizacion():
    assert 'Sistemas Microinformáticos y Redes' in normalizar('SMR')
    assert '1º' in normalizar('primero')

@pytest.mark.parametrize('pregunta,evidencia', [
    ('¿En qué municipio está primero de Comercio Internacional semipresencial en el IES Agustín de Betancourt?', '38003963/8733/2025/26'),
    ('¿Puedo acceder a Administración y Finanzas con un título de Técnico de grado medio?', 'FPINFO-a51266219676'),
])
def test_regresion_v2(asistente, pregunta, evidencia):
    resultado = asistente.responder(pregunta)
    assert resultado['estado'] == 'respuesta'
    assert evidencia in [f['id'] for f in resultado['fuentes']]

def test_longitud(asistente):
    from servicio import consultar
    assert consultar(asistente, 'x' * 1001)['estado'] == 'abstencion'
