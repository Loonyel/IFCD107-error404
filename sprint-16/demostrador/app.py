import streamlit as st
from servicio import cargar, consultar, AVISO

import re
import html
import inspect
import secrets
import time
import json

TIPOS = r'salidas profesionales|requisitos acceso|continuidad estudios'
ETIQUETAS = {'salidas profesionales': 'Salidas profesionales', 'requisitos acceso': 'Requisitos de acceso', 'continuidad estudios': 'Continuidad de estudios'}

def interpretar_bloque(texto):
    izquierda, separador, derecha = texto.partition(' — ')
    if separador:
        encabezado, dos_puntos, cuerpo = derecha.partition(':')
        if dos_puntos:
            if izquierda.strip() in ETIQUETAS:
                return encabezado.strip(), izquierda.strip(), cuerpo.strip()
            if encabezado.strip() in ETIQUETAS:
                return izquierda.strip(), encabezado.strip(), cuerpo.strip()
    return None

def mostrar_respuesta(st, respuesta):
    for bloque in re.split(r'\n\s*\n', respuesta):
        if not bloque.strip():
            continue
        citas = re.findall(r'\[([^\[\]\n]+)\]', bloque)
        texto = re.sub(r'\[([^\[\]\n]+)\]', '', bloque).strip()
        ficha = interpretar_bloque(texto)
        oferta = re.fullmatch(r'(.+?):\s*(.*?)\. Modalidad:\s*(.*?)\. Curso escolar:\s*(.*?)\.?', texto, re.S)
        with st.container(border=True):
            if ficha:
                titulo, tipo, cuerpo = ficha
                st.markdown('<div style="font-size:1.45rem;font-weight:700;margin-bottom:0.6rem">' + html.escape(titulo) + '</div>', unsafe_allow_html=True)
                st.markdown('**' + ETIQUETAS[tipo] + '**')
                mostrar_detalle(st, cuerpo)
            elif oferta:
                titulo, centro, modalidad, curso = oferta.groups()
                st.markdown('**' + titulo + '**')
                st.write(centro)
                st.caption(f'Modalidad: {modalidad} · Curso escolar: {curso}')
            else:
                mostrar_detalle(st, texto)
            if citas:
                st.caption('Evidencia: ' + ' · '.join(citas))

def mostrar_detalle(st, texto):
    # Separa encabezados y frases completas, sin resumir ni eliminar requisitos.
    texto = re.sub(r'^(Perfiles Profesionales Ficha de inserción laboral)\s*', r'\1\n', texto)
    texto = re.sub(r'\s*(Trabajar como:|Puedes trabajar en|Debes cumplir alguno de los siguientes requisitos:|Tener alguno de los siguientes títulos:|Haber superado:)', r'\n\1', texto)
    lista = False
    for linea in texto.splitlines():
        linea = linea.strip()
        if not linea: continue
        if linea.startswith('Puedes trabajar en'):
            st.markdown('**Entorno laboral**')
            st.write(linea)
            lista = False
        elif linea.startswith(('Trabajar como:', 'Tener alguno de los siguientes títulos:', 'Haber superado:')):
            encabezado, resto = linea.split(':', 1)
            st.markdown('**' + encabezado + ':**')
            lista = True
            if resto.strip():
                for frase in re.split(r'(?<=\.)\s+(?=[A-ZÁÉÍÓÚÑ])', resto.strip()):
                    st.markdown('- ' + frase)
        elif lista:
            for frase in re.split(r'(?<=\.)\s+(?=[A-ZÁÉÍÓÚÑ])', linea):
                st.markdown('- ' + frase)
        else:
            st.write(linea)


st.set_page_config(page_title='OrientaFP Canarias', page_icon='🎓', layout='wide')
st.title('OrientaFP Canarias')
st.caption('Error404 · Orientación de Formación Profesional · Interfaz 09/12 — recarga del navegador')
st.info(AVISO)

@st.cache_resource
def asistente():
    return cargar()

@st.cache_resource
def resultados_temporales():
    return {}

# El enlace contiene solo un identificador aleatorio, nunca la pregunta.
almacen = resultados_temporales()
ahora = time.monotonic()
for clave, valor in list(almacen.items()):
    if ahora - valor[0] > 300:
        almacen.pop(clave, None)
token = st.query_params.get('consulta', '')
if token in almacen and 'resultado_actual' not in st.session_state:
    _, pregunta_guardada, resultado_guardado = almacen[token]
    st.session_state['resultado_actual'] = (pregunta_guardada, resultado_guardado)
    st.session_state['numero_consulta'] = token

with st.expander('Ejemplos de preguntas'):
    st.write('¿En qué municipio está primero de Gestión Administrativa en el IES El Chapatal?')
    st.write('¿Qué salidas profesionales tiene Educación Infantil?')
    st.write('¿Dónde puedo estudiar administración en Tenerife?')
    st.write('¿Qué puedo estudiar en Tenerife?')
    st.write('¿A qué FP puedo acceder teniendo Bachillerato de Humanidades acabado?')
    st.write('¿Qué requisitos de acceso tiene Administración y Finanzas?')
with st.form('consulta'):
    pregunta = st.text_area('¿Qué quieres saber sobre FP?', max_chars=1000, value=st.session_state.get('resultado_actual', ('', None))[0])
    enviar = st.form_submit_button('Consultar')
if enviar:
    st.session_state.pop('resultado_actual', None)
    nuevo_token = secrets.token_urlsafe(24)
    st.session_state['numero_consulta'] = nuevo_token
    try:
        resultado = consultar(asistente(), pregunta)
    except (OSError, ValueError) as exc:
        st.error('No se han podido cargar los datos o el modelo. Revisa las rutas y versiones indicadas en el README.')
        st.stop()
    st.session_state['resultado_actual'] = (pregunta, resultado)
    almacen.pop(token, None)
    almacen[nuevo_token] = (time.monotonic(), pregunta, resultado)
    if len(almacen) > 100:
        almacen.pop(next(iter(almacen)), None)
    if hasattr(st, 'html') and 'unsafe_allow_javascript' in inspect.signature(st.html).parameters:
        st.html('<script>const u = new URL(window.location.href); u.searchParams.set("consulta", ' + json.dumps(nuevo_token) + '); u.hash = ""; window.location.replace(u.toString());</script>', unsafe_allow_javascript=True)
        st.stop()
    else:
        st.query_params['consulta'] = nuevo_token
        st.rerun()

if 'resultado_actual' in st.session_state:
    pregunta, resultado = st.session_state['resultado_actual']
    if resultado['estado'] == 'abstencion':
        st.warning(resultado['respuesta'])
    else:
        st.subheader('Resultado de la consulta', anchor=False)
        st.caption(pregunta)
        with st.container(key="resultado_" + str(st.session_state["numero_consulta"])):
            mostrar_respuesta(st, resultado['respuesta'])
        with st.expander('Fuentes oficiales'):
            for fuente in resultado['fuentes']:
                st.markdown('**' + fuente['id'] + '**')
                for campo in ('fuente', 'atribucion', 'fuente_salidas'):
                    if fuente.get(campo): st.write(fuente[campo])
                st.divider()
    st.caption('No ofrecemos una probabilidad calibrada de acierto para cada respuesta.')
