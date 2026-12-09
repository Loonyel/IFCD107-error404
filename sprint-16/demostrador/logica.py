"""OrientaFP Canarias: recuperación BM25 y respuestas extractivas."""
import re
import unicodedata
import hashlib
from pathlib import Path
import joblib
import numpy as np
import pandas as pd

def normalizar(q):
    q = unicodedata.normalize('NFKC', q).lower()
    reglas = {r'\bsmr\b':'Sistemas Microinformáticos y Redes',r'\bdam\b':'Desarrollo de Aplicaciones Multiplataforma',r'\bdaw\b':'Desarrollo de Aplicaciones Web',r'\basir\b':'Administración de Sistemas Informáticos en Red',r'\bprimero\b':'1º',r'\bsegundo\b':'2º',r'\btercero\b':'3º',r'\bcifp de adeje\b':'CIFP EN ADEJE',r'\bla laboral de la laguna\b':'IES LA LABORAL DE LA LAGUNA'}
    for patron, cambio in reglas.items(): q=re.sub(patron,cambio,q,flags=re.I)
    return q

def intencion(q):
    q=''.join(c for c in unicodedata.normalize('NFD',q.lower()) if not unicodedata.combining(c))
    oferta=bool(re.search(r'municipio|\bisla\b|\bcentro\b|\bies\b|\bcifp\b|presencial|distancia|donde|\bprimero\b|\bsegundo\b|\btercero\b',q))
    ficha=bool(re.search(r'acceder|acceso|entrar|titulo|trabaj|salidas|puesto|profesion|ficha',q))
    return 'mixta' if oferta and ficha else 'oferta' if oferta else 'informacion_fp' if ficha else 'general'


class OrientaFP:
    def __init__(self, corpus_path, modelo_path):
        for ruta, esperado in [(corpus_path, 'be86c43d3f3604ff07fafebb13acba86a2899f19af6cf1eea4d0099445e9765f'), (modelo_path, 'd2fad6d201820e25fdd2b4322656c2da8fbbcb58eafcd363772b61a6b68a6ed2')]:
            if hashlib.sha256(Path(ruta).read_bytes()).hexdigest() != esperado:
                raise ValueError(f'Archivo distinto del candidato: {ruta}')
        self.corpus = pd.read_csv(corpus_path, dtype=str).fillna('')
        self.modelo = joblib.load(modelo_path)
        if [d['id_documento'] for d in self.modelo['documentos']] != self.corpus.id_documento.tolist():
            raise ValueError('Corpus e índice incompatibles')
        self.docs = self.corpus.set_index('id_documento', drop=False)

    def puntuaciones(self,q):
        modelo=self.modelo
        X=modelo['indice']; Q=modelo['vectorizador'].transform([q]).tocsr(); s=np.zeros(X.shape[0])
        for t in Q[0].indices:
            col=X[:,t]; ix=col.indices; tf=col.data
            s[ix]+=modelo['idf'][t]*tf*(modelo['k1']+1)/(tf+modelo['norma'][ix])
        return s

    def recuperar_config(self,q,a=True,b=True):
        corpus=self.corpus
        s=self.puntuaciones(normalizar(q) if a else q)
        orden=[i for i in np.argsort(-s,kind='stable') if s[i]>0]
        tipos=corpus.tipo_documento.to_numpy(); modo=intencion(q) if b else 'general'
        if modo=='mixta':
            elegidos=[i for i in orden if tipos[i]=='oferta'][:3]+[i for i in orden if tipos[i]=='informacion_fp'][:2]
            elegidos=sorted(elegidos,key=lambda i:(-s[i],i))
        elif modo in ('oferta','informacion_fp'):
            elegidos=[i for i in orden if tipos[i]==modo][:5]
        else: elegidos=orden[:5]
        elegidos=(elegidos+[i for i in orden if i not in elegidos])[:5]
        return corpus.id_documento.iloc[elegidos].tolist()


    def responder(self, pregunta):
        def abstener(motivo):
            return dict(estado='abstencion', respuesta=motivo, fuentes=[], recuperados=ids)
        ids=[]
        if not pregunta or not pregunta.strip():
            return abstener('Escribe una pregunta sobre Formación Profesional.')
        ids=self.recuperar_config(pregunta)
        q=plegar(normalizar(pregunta))
        if re.search(r'precio|coste|cuanto cuesta|cuantas solicitudes|numero de solicitudes|plazas libres|nota de corte|salario|horario|matricula abierta',q):
            return abstener('No disponemos de evidencia suficiente sobre ese dato en el corpus.')
        campos=[]
        if re.search(r'acceso|acceder|entrar|requisito',q): campos.append('requisitos_acceso')
        if re.search(r'trabaj|salidas|puesto|profesion|ocupacion',q): campos.append('salidas_profesionales')
        if re.search(r'seguir estudi|continuidad|continuar estudi',q): campos.append('continuidad_estudios')
        oferta=intencion(pregunta) in ('oferta','mixta') or bool(re.search(r'modalidad|municipio|isla|donde|imparte',q))
        if not campos and not oferta:
            return abstener('No encontramos una consulta de oferta, acceso o salidas que podamos responder con estos datos.')
        partes=[]; fuentes=[]
        def citar(d):
            if not any(f['id']==d.id_documento for f in fuentes):
                fuentes.append(dict(id=d.id_documento, fuente=d.fuente, atribucion=d.fuente_atribucion, fuente_salidas=d.fuente_salidas))
            return f'[{d.id_documento}]'
        candidatos=[self.docs.loc[i] for i in ids if coincide_ciclo(q,self.docs.loc[i].Estudio)]
        if oferta:
            ofertas=[d for d in candidatos if d.tipo_documento=='oferta']
            # Exigimos un centro mencionado para evitar atribuir una oferta a otro centro.
            ofertas=[d for d in ofertas if coincide_centro(q,d.DenominacionCentro)]
            curso=re.search(r'\b([123])(?:o|º|°)\b',q)
            if curso: ofertas=[d for d in ofertas if d.Estudio.startswith(curso.group(1)+'º')]
            if not ofertas: return abstener('No encontramos una oferta que coincida con el ciclo y centro solicitados.')
            for d in ofertas:
                modalidad=d.Modalidad
                if ' semi.' in d.Estudio.lower(): modalidad += ' (la denominación de la oferta indica semipresencial)'
                partes.append(f'{d.Estudio}: {d.DenominacionCentro}, {d.Municipio}, {d.Isla}. Modalidad: {modalidad}. Curso escolar: {d.CursoEscolar}. {citar(d)}')
        if campos:
            fichas=[d for d in candidatos if d.tipo_documento=='informacion_fp']
            if not fichas:
                # Respaldo por nombre exacto de ciclo, sin modificar el ranking BM25.
                fichas=[d for _, d in self.corpus[self.corpus.tipo_documento=='informacion_fp'].iterrows() if coincide_ciclo(q,d.Estudio)]
                if len(fichas)!=1: return abstener('No encontramos una ficha inequívoca del ciclo solicitado.')
            d=fichas[0]
            for campo in campos:
                if not d[campo]: return abstener('La ficha no contiene todos los datos solicitados.')
                partes.append(f'{d.Estudio} — {campo.replace("_"," ")}: {d[campo]} {citar(d)}')
        return dict(estado='respuesta', respuesta='\n\n'.join(partes), fuentes=fuentes, recuperados=ids)

def plegar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD',unicodedata.normalize('NFKC',texto).lower()) if not unicodedata.combining(c))

def coincide_ciclo(q, estudio):
    nombre=re.sub(r'^tecnico(?: superior| basico)? en ', '', plegar(estudio))
    nombre=re.sub(r'^.*? [–—-] ', '', nombre)
    nombre=re.sub(r'\s*\([^)]*\)', '', nombre).strip()
    return bool(nombre and re.search(r'(?<!\w)'+re.escape(nombre)+r'(?!\w)',q))

def coincide_centro(q, centro):
    nombre=re.sub(r'^(ies|cifp|cpfp|ceip|cpeips)\s+', '', plegar(centro)).strip()
    return bool(nombre and re.search(r'(?<!\w)'+re.escape(nombre)+r'(?!\w)',q))
