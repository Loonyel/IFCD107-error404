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

@pytest.mark.parametrize('pregunta,isla,modalidad', [
    ('¿Dónde puedo estudiar peluquería?', None, None),
    ('¿Dónde puedo estudiar Peluquería y Cosmética Capilar en Tenerife?', 'TENERIFE', None),
    ('¿Dónde puedo estudiar DAM en Tenerife?', 'TENERIFE', None),
    ('¿Qué centros imparten Educación Infantil en Gran Canaria?', 'GRAN CANARIA', None),
    ('¿Dónde puedo estudiar informática?', None, None),
    ('¿Puedo estudiar Administración y Finanzas a distancia?', None, 'A distancia'),
])
def test_oferta_abierta(asistente, pregunta, isla, modalidad):
    r=asistente.responder(pregunta)
    assert r['estado']=='respuesta' and r['fuentes']
    for f in r['fuentes']:
        d=asistente.docs.loc[f['id']]
        assert d.tipo_documento=='oferta'
        if isla: assert d.Isla==isla
        if modalidad: assert d.Modalidad.lower()==modalidad.lower()

def test_centro_inexistente(asistente):
    assert asistente.responder('¿Dónde estudiar peluquería en el IES Inventado?')['estado']=='abstencion'

@pytest.mark.parametrize('tema,familia', [('administración','administracion y gestion'), ('sanidad','sanidad'), ('electricidad','electricidad y electronica')])
def test_familia_abierta(asistente, tema, familia):
    from logica import plegar
    r=asistente.responder(f'¿Dónde puedo estudiar {tema} en Tenerife?')
    assert r['estado']=='respuesta'
    for f in r['fuentes']:
        d=asistente.docs.loc[f['id']]
        assert d.Isla=='TENERIFE'
        assert familia in plegar(d.Familia)

@pytest.mark.parametrize('pregunta,nivel,familia', [
 ('¿Qué estudios necesito para entrar en un FP medio de sanidad?', 'medio', 'sanidad'),
 ('¿Puedo estudiar un grado superior sin Bachillerato?', 'superior', None),
 ('¿Qué salidas tiene la FP de informática?', None, 'informatica'),
])
def test_fichas_generales(asistente,pregunta,nivel,familia):
    from logica import plegar
    r=asistente.responder(pregunta)
    assert r['estado']=='respuesta' and r['fuentes']
    for f in r['fuentes']:
        d=asistente.docs.loc[f['id']]
        assert d.tipo_documento=='informacion_fp'
        if nivel: assert plegar(d.Nivel).startswith('ciclo formativo de grado '+nivel)
        if familia: assert familia in plegar(d.Familia)

@pytest.mark.parametrize('pregunta,isla,municipio', [('¿Qué puedo estudiar en Tenerife?','TENERIFE',None),('¿Qué FP hay en La Orotava?',None,'LA OROTAVA')])
def test_exploracion(asistente,pregunta,isla,municipio):
    r=asistente.responder(pregunta)
    assert r['estado']=='respuesta' and r['fuentes']
    for f in r['fuentes']:
        d=asistente.docs.loc[f['id']]
        if isla: assert d.Isla==isla
        if municipio: assert d.Municipio==municipio

def test_perfil_bachiller(asistente):
    r=asistente.responder('¿A qué FP puedo acceder teniendo solo el bachillerato de humanidades acabado?')
    assert r['estado']=='respuesta'
    assert 'Grado medio' in r['respuesta'] and 'Grado superior' in r['respuesta']
    assert 'no garantiza plaza' in r['respuesta']

def test_v7_aproximacion(asistente):
    r=asistente.responder('¿Dónde puedo hacer un FP de jardinería y floricultura en Tenerife?')
    assert r['estado']=='respuesta' and 'posible referencia' in r['respuesta']
    assert all('Jardinería y Floristería' in asistente.docs.loc[f['id']].Estudio and asistente.docs.loc[f['id']].Isla=='TENERIFE' for f in r['fuentes'])

def test_v7_edad(asistente):
    r=asistente.responder('¿Puedo hacer un FP teniendo mas de 25 años?')
    assert r['estado']=='respuesta' and 'no equivale' in r['respuesta'] and len(r['fuentes'])==2

def test_v7_eso(asistente):
    r=asistente.responder('¿Qué FP puedo estudiar teniendo la ESO?')
    assert r['estado']=='respuesta' and 'prioridad por modalidad' not in r['respuesta']

def test_v7_distancia(asistente):
    r=asistente.responder('¿Qué grados superiores hay en Tenerife a distancia?')
    assert r['estado']=='respuesta' and all(' semi.' not in asistente.docs.loc[f['id']].Estudio.lower() for f in r['fuentes'])

@pytest.mark.parametrize('familia', ['actividades fisicas y deportivas','administracion y gestion','agraria','artes graficas','comercio y marketing','edificacion y obra civil','electricidad y electronica','energia y agua','fabricacion mecanica','hosteleria y turismo','imagen personal','imagen y sonido','industrias alimentarias','informatica y comunicaciones','instalacion y mantenimiento','madera mueble y corcho','mantenimiento y servicios a la produccion','maritimo pesquera','quimica','sanidad','seguridad y medio ambiente','servicios socioculturales y a la comunidad','textil confeccion y piel','transporte y mantenimiento de vehiculos'])
@pytest.mark.parametrize('tipo', ['oferta','acceso','salidas'])
def test_v8_familias(asistente,familia,tipo):
    from logica import nombre_familia
    c=asistente.corpus
    grupo=c[c.Familia.map(nombre_familia)==familia]
    if tipo=='oferta':
        pregunta=f'¿Dónde puedo estudiar FP de {familia}?'; disponibles=grupo[grupo.tipo_documento=='oferta']
    else:
        campo='requisitos_acceso' if tipo=='acceso' else 'salidas_profesionales'
        pregunta=f'¿Qué {"requisitos de acceso" if tipo=="acceso" else "salidas"} tiene la FP de {familia}?'
        disponibles=grupo[(grupo.tipo_documento=='informacion_fp') & (grupo[campo]!='') & grupo.Nivel.str.lower().str.startswith('ciclo formativo de grado ')]
    if disponibles.empty: pytest.skip('Sin documentos aplicables en el corpus')
    r=asistente.responder(pregunta)
    assert r['estado']=='respuesta' and r['fuentes']
    assert all(f['id'] in set(disponibles.id_documento) for f in r['fuentes'])

@pytest.mark.parametrize('tipo', ['salidas','requisitos de acceso'])
def test_v8_pesca(asistente,tipo):
    from logica import nombre_familia
    r=asistente.responder(f'¿Qué {tipo} tiene un FP de marítimo y pesca?')
    assert r['estado']=='respuesta' and r['fuentes']
    assert all(nombre_familia(asistente.docs.loc[f['id']].Familia)=='maritimo pesquera' for f in r['fuentes'])

@pytest.mark.parametrize('pregunta,evidencias', [
    ('¿Qué salida laboral tiene Preimpresión Digital?', ['FPINFO-b79e72ffa756']),
    ('¿Qué salida laboral tiene Desarrollo de videojuegos y realidad virtual?', ['FPINFO-60fc6b7e1e69']),
    ('Dime una salida profesional de Preimpresión Digital y otra de Agencias de Viajes y Gestión de Eventos.', ['FPINFO-b79e72ffa756','FPINFO-765d01b445ad']),
    ('¿En qué modalidad se ofrecían segundo de Emergencias Sanitarias en IES Garoé y primero de Energías Renovables en CIFP Majada Marcial?', ['38011303/4814/2025/26','35014676/8670/2025/26']),
])
def test_v9_regresion(asistente,pregunta,evidencias):
    r=asistente.responder(pregunta)
    assert r['estado']=='respuesta'
    assert set(evidencias) <= {f['id'] for f in r['fuentes']}
    assert all(i in r['respuesta'] for i in evidencias)


def test_v9_profesores(asistente):
    assert asistente.responder('¿Qué profesores imparten Mantenimiento Electrónico este año?')['estado']=='abstencion'
