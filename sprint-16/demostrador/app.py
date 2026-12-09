import streamlit as st
from servicio import cargar, consultar, AVISO

st.set_page_config(page_title='OrientaFP Canarias', page_icon='🎓')
st.title('OrientaFP Canarias')
st.caption('Error404 · Orientación de Formación Profesional')
st.info(AVISO)

@st.cache_resource
def asistente():
    return cargar()

with st.expander('Ejemplos de preguntas'):
    st.write('¿En qué municipio está primero de Gestión Administrativa en el IES El Chapatal?')
    st.write('¿Qué salidas profesionales tiene Educación Infantil?')
    st.write('¿Qué requisitos de acceso tiene Administración y Finanzas?')
with st.form('consulta'):
    pregunta = st.text_area('¿Qué quieres saber sobre FP?', max_chars=1000)
    enviar = st.form_submit_button('Consultar')
if enviar:
    try:
        resultado = consultar(asistente(), pregunta)
    except (OSError, ValueError) as exc:
        st.error('No se han podido cargar los datos o el modelo. Revisa las rutas y versiones indicadas en el README.')
        st.stop()
    if resultado['estado'] == 'abstencion':
        st.warning(resultado['respuesta'])
    else:
        st.subheader('Respuesta')
        st.text(resultado['respuesta'])
        st.subheader('Fuentes')
        for fuente in resultado['fuentes']:
            st.text(fuente['id'])
            for campo in ('fuente', 'atribucion', 'fuente_salidas'):
                if fuente.get(campo): st.write(fuente[campo])
    st.caption('No ofrecemos una probabilidad calibrada de acierto para cada respuesta.')
