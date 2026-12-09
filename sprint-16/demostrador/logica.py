"""OrientaFP Canarias: recuperación BM25 y respuestas extractivas."""
import re
from difflib import SequenceMatcher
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
    ficha=bool(re.search(r'acceder|acceso|entrar|titulo|trabaj|salida|laboral|puesto|profesion|ficha',q))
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
        q=re.sub(r'\bpeluqueria\b(?! y cosmetica capilar)', 'peluqueria y cosmetica capilar', q)
        if re.search(r'precio|coste|cuanto cuesta|cuantas solicitudes|numero de solicitudes|plazas libres|nota de corte|salario|horario|matricula abierta|profesores|docentes|fecha de inicio|que dia empieza|abandona|porcentaje de asistencia|cuantos ordenadores|trayecto',q):
            return abstener('No disponemos de evidencia suficiente.')
        # Separar consultas coordinadas sin dividir nombres oficiales.
        nombres = sorted({nombre_ciclo(v) for v in self.corpus.Estudio if v}, key=lambda v: (-len(v), v))
        menciones = []
        for nombre in nombres:
            if not nombre: continue
            for m in re.finditer(r'(?<!\w)'+re.escape(nombre)+r'(?!\w)', q):
                if not any(m.start()<b and m.end()>a for a,b in menciones):
                    menciones.append((m.start(),m.end()))
        menciones.sort()
        if len(menciones)>1:
            cortes=[]
            for (_,fin),(inicio,_) in zip(menciones,menciones[1:]):
                enlaces=list(re.finditer(r'\s+(?:y|ademas|tambien)\s+',q[fin:inicio]))
                if enlaces: cortes.append(fin+enlaces[-1].start())
            if len(cortes)==len(menciones)-1:
                segmentos=[]; anterior=0
                for corte in cortes+[len(q)]:
                    segmentos.append(q[anterior:corte].strip()); anterior=corte
                prefijo=q[:menciones[0][0]]
                prefijo=re.sub(r'\b[123](?:o|º|°)(?!\w)\s*(?:de\s+)?','',prefijo)
                resultados=[self.responder(segmentos[0])]
                for segmento in segmentos[1:]:
                    segmento=re.sub(r'^(?:y|ademas|tambien)\s+(?:otra?\s+de\s+)?','',segmento)
                    resultados.append(self.responder(prefijo+' '+segmento))
                fuentes={f['id']:f for r in resultados for f in r['fuentes']}
                if not fuentes: return abstener('No disponemos de evidencia suficiente.')
                return dict(estado='respuesta',respuesta='\n\n'.join(r['respuesta'] for r in resultados),fuentes=list(fuentes.values()),recuperados=ids)
        # Consultas de exploración: no interpretar un tema desconocido como todo el catálogo.
        perfil=re.search(r'\b(?:tengo|teniendo|he terminado|he acabado|con|solo)\s+(?:solo\s+)?(?:el |la |un |una )?(bachillerato|bachiller|eso|educacion secundaria obligatoria)\b',q)
        exploracion=bool(re.search(r'\b(?:que|a que|cuales)\s+(?:fp |ciclos |grados )?(?:puedo estudiar|puedo acceder|hay|se imparten)\b',q))
        catalogo=self.corpus[self.corpus.tipo_documento=='oferta']
        fichas=self.corpus[self.corpus.tipo_documento=='informacion_fp']
        # Aproximación conservadora: nombre completo, candidato único y aviso explícito.
        sugerencia=''
        tema=re.search(r'(?:estudiar|cursar|hacer)\s+(?:un |una )?(?:fp de |ciclo de )?(.+?)(?:\s+en\s+|[?]|$)',q)
        if tema and not detectar_familias(q, catalogo.Familia) and not any(coincide_ciclo(q,v) for v in catalogo.Estudio.unique()):
            t=tema.group(1).strip()
            nombres={re.sub(r'\s*\([^)]*\)', '', re.sub(r'^.*? [–—-] ', '', plegar(v))).strip() for v in catalogo.Estudio.unique()}
            puntuados=sorted(((SequenceMatcher(None,t,n).ratio(),n) for n in nombres),reverse=True)
            if len(t.split())>=2 and puntuados and puntuados[0][0]>=.76 and puntuados[0][0]-puntuados[1][0]>=.08:
                n=puntuados[0][1]; q=q.replace(t,n,1)
                sugerencia=f'Interpretamos «{t}» como una posible referencia a «{n}».'
        edad=re.search(r'\b(?:mas de |mayor de |tengo |teniendo )?(\d{2})\s*anos\b',q)
        if edad and re.search(r'\b(?:fp|grado|ciclo)\b',q) and not re.search(r'prueba|universidad|sin |coste',q) and int(edad.group(1))>=18 and not any(coincide_ciclo(q,v) for v in fichas.Estudio):
            fuentes=[]; partes=['La edad indicada por sí sola no acredita una vía de acceso. Las fichas de grado medio y superior recogen requisitos académicos y pruebas de acceso. Tener más de 25 años no equivale a superar una prueba de acceso.']
            for nivel in ('medio','superior'):
                grupo=fichas[fichas.Nivel.map(plegar).str.startswith('ciclo formativo de grado '+nivel)]
                grupo=grupo[grupo.requisitos_acceso!='']
                if grupo.empty: continue
                d=grupo.iloc[0]; partes.append(f'Grado {nivel} (ejemplo: {d.Estudio}): {d.requisitos_acceso} [{d.id_documento}]'); fuentes.append(dict(id=d.id_documento,fuente=d.fuente,atribucion=d.fuente_atribucion,fuente_salidas=d.fuente_salidas))
            if fuentes: return dict(estado='respuesta',respuesta='\n\n'.join(partes+['Indica qué estudios has terminado para concretar las opciones. Cumplir los requisitos no garantiza plaza.']),fuentes=fuentes,recuperados=ids)
        if perfil and exploracion and not any(coincide_ciclo(q,v) for v in fichas.Estudio):
            niveles=['medio','superior'] if perfil.group(1).startswith('bachiller') else ['medio']
            fuentes=[]; partes=[]
            for nivel in niveles:
                grupo=fichas[fichas.Nivel.str.lower().str.startswith('ciclo formativo de grado '+nivel)]
                patron='bachiller' if nivel=='superior' else 'nivel academico superior' if perfil.group(1).startswith('bachiller') else 'educacion secundaria obligatoria'
                validas=[d for _,d in grupo.iterrows() if patron in plegar(d.requisitos_acceso)]
                if not validas: continue
                d=validas[0]
                partes.append(f'Grado {nivel}: las fichas recogen esta vía académica de acceso. Ejemplo: {d.Estudio}. {d.requisitos_acceso} [{d.id_documento}]')
                fuentes.append(dict(id=d.id_documento,fuente=d.fuente,atribucion=d.fuente_atribucion,fuente_salidas=d.fuente_salidas))
            if partes:
                return dict(estado='respuesta',respuesta='\n\n'.join(['Opciones académicas según las fichas disponibles. Cumplir el requisito no garantiza plaza.' + (' No disponemos de criterios de prioridad por modalidad de Bachillerato.' if perfil.group(1).startswith('bachiller') else '')]+partes),fuentes=fuentes,recuperados=ids)
        # Solo admitir exploración sin tema cuando la frase restante contiene filtros conocidos.
        resto=re.sub(r'^\s*[¿?]*\s*(?:que puedo estudiar|que fp hay|que ciclos hay|que grados superiores hay|que grados medios hay|que grados basicos hay)\b','',q).strip(' ?¿')
        if resto!=q.strip(' ?¿') and not perfil:
            zonas=[]; lugares=[]
            for campo, lista in [('Municipio',lugares),('Isla',zonas)]:
                for v in sorted({plegar(x) for x in catalogo[campo] if x},key=len,reverse=True):
                    if re.search(r'\ben '+re.escape(v)+r'(?!\w)',resto):
                        lista.append(v); resto=re.sub(r'\ben '+re.escape(v)+r'(?!\w)','',resto); break
            if lugares and lugares[0] in {plegar(x) for x in catalogo.Isla}: zonas+=lugares; lugares=[]
            modalidad='a distancia' if 'a distancia' in resto else 'presencial' if 'presencial' in resto else ''
            resto=resto.replace(modalidad,'').strip() if modalidad else resto.strip()
            if not resto and (zonas or lugares or modalidad or re.search(r'grados (superiores|medios|basicos)',q)):
                filas=catalogo
                if zonas: filas=filas[filas.Isla.map(plegar).isin(zonas)]
                if lugares: filas=filas[filas.Municipio.map(plegar).isin(lugares)]
                if modalidad: filas=filas[filas.Modalidad.map(plegar)==modalidad]
                if modalidad=='a distancia': filas=filas[~filas.Estudio.str.contains(r' semi\.',case=False,regex=True)]
                for plural,nivel in [('superiores','superior'),('medios','medio'),('basicos','basico')]:
                    if 'grados '+plural in q: filas=filas[filas.Nivel.map(plegar).str.startswith('ciclo formativo de grado '+nivel)]
                if filas.empty: return abstener('No encontramos ofertas para esos filtros.')
                fuentes=[]; resumen=[]
                for familia,grupo in filas.groupby('Familia',sort=True):
                    d=grupo.iloc[0]; resumen.append(f'{familia}: {len(grupo)} registros de oferta. Ejemplo: {d.Estudio}, {d.DenominacionCentro}, {d.Municipio}, {d.Isla}, {d.Modalidad}. [{d.id_documento}]')
                    fuentes.append(dict(id=d.id_documento,fuente=d.fuente,atribucion=d.fuente_atribucion,fuente_salidas=d.fuente_salidas))
                return dict(estado='respuesta',respuesta='\n\n'.join([f'Encontramos {len(filas)} registros de oferta del curso 2025/26, agrupados por familia. No equivalen a plazas ni a centros únicos. Puedes acotar por ciclo o familia.']+resumen),fuentes=fuentes,recuperados=ids)
        campos=[]
        if re.search(r'acceso|acceder|entrar|requisito|que estudios necesito|sin bachillerato|con la eso',q): campos.append('requisitos_acceso')
        if re.search(r'trabaj|salida|laboral|puesto|profesion|ocupacion',q): campos.append('salidas_profesionales')
        if re.search(r'seguir estudi|continuidad|continuar estudi',q): campos.append('continuidad_estudios')
        oferta=intencion(pregunta) in ('oferta','mixta') or bool(re.search(r'modalidad|municipio|isla|donde|imparte|estudiar|que centros',q))
        if campos and not re.search(r'\b(donde|municipio|isla|ies|cifp|cpfp|modalidad|distancia|presencial|imparte|centros)\b',q): oferta=False
        if not campos and not oferta:
            return abstener('No encontramos una consulta de oferta, acceso o salidas que podamos responder con estos datos.')
        partes=[sugerencia] if sugerencia else []; fuentes=[]
        def citar(d):
            if not any(f['id']==d.id_documento for f in fuentes):
                fuentes.append(dict(id=d.id_documento, fuente=d.fuente, atribucion=d.fuente_atribucion, fuente_salidas=d.fuente_salidas))
            return f'[{d.id_documento}]'
        candidatos=[self.docs.loc[i] for i in ids if coincide_ciclo(q,self.docs.loc[i].Estudio)]
        if oferta:
            ofertas=[d for d in candidatos if d.tipo_documento=='oferta']
            if any(coincide_centro(q,v) for v in catalogo.DenominacionCentro.unique()):
                ofertas=[d for _,d in catalogo.iterrows() if coincide_ciclo(q,d.Estudio) and coincide_centro(q,d.DenominacionCentro)]
            # Exigimos un centro mencionado para evitar atribuir una oferta a otro centro.
            ofertas=[d for d in ofertas if coincide_centro(q,d.DenominacionCentro)]
            curso=re.search(r'\b([123])(?:o|º|°)(?!\w)',q)
            if curso: ofertas=[d for d in ofertas if d.Estudio.startswith(curso.group(1)+'º')]
            if not ofertas and not re.search(r'\b(ies|cifp|cpfp|ceip|cpeips|cpes|cepa|centro)\b', q.replace('que centros','')):
                # Consulta abierta: filtrar el catálogo, no limitarse al top 5.
                catalogo=self.corpus[self.corpus.tipo_documento=='oferta']
                islas={plegar(v) for v in catalogo.Isla.unique() if v}
                zonas={v for v in islas if re.search(r'(?<!\w)'+re.escape(v)+r'(?!\w)',q)}
                municipios={plegar(v) for v in catalogo.Municipio.unique() if v and plegar(v) not in islas}
                lugares={v for v in municipios if re.search(r'\ben '+re.escape(v)+r'(?!\w)',q)}
                familia_explicita=detectar_familias(q, catalogo.Familia)
                exacto=any(coincide_ciclo(q,v) for v in catalogo.Estudio.unique())
                if any(re.search(r"(?<!\w)"+re.escape(n)+r"(?!\w)", " ".join(re.findall(r"\w+",q))) for n in familia_explicita): exacto=False
                familias=detectar_familias(q, catalogo.Familia) if not exacto else set()
                niveles=[v for v in ('basico','medio','superior') if re.search(r'\bgrado '+v+r'\b',q)]
                tema=re.search(r'(?:estudiar|imparten|cursar)\s+(.+?)(?:\s+en\s+|\s+a distancia|\s+presencial|[?]|$)',q)
                termino=tema.group(1).strip() if tema else ''
                termino=re.sub(r'^(?:un ciclo de|fp de|grado medio de|grado superior de|grado basico de)\s+', '', termino)
                for _,d in catalogo.iterrows():
                    familia_d=nombre_familia(d.Familia)
                    parcial=bool(termino and len(termino)>=4 and re.search(r'(?<!\w)'+re.escape(termino)+r'(?!\w)',plegar(d.Estudio)))
                    if not ((exacto and coincide_ciclo(q,d.Estudio)) or (not exacto and (familia_d in familias or (not familias and parcial)))): continue
                    if niveles and not any('grado '+v in plegar(d.Nivel) for v in niveles): continue
                    if zonas and plegar(d.Isla) not in zonas: continue
                    if lugares and plegar(d.Municipio) not in lugares: continue
                    if curso and not d.Estudio.startswith(curso.group(1)+'º'): continue
                    if 'a distancia' in q and (plegar(d.Modalidad)!='a distancia' or ' semi.' in d.Estudio.lower()): continue
                    if 'semipresencial' in q and ' semi.' not in d.Estudio.lower(): continue
                    if 'presencial' in q and 'semipresencial' not in q and plegar(d.Modalidad)!='presencial': continue
                    ofertas.append(d)
                ofertas.sort(key=lambda d:(d.Isla,d.Municipio,d.DenominacionCentro,d.Estudio))
                if len(ofertas)>20:
                    partes.append(f'Se muestran 20 de {len(ofertas)} ofertas coincidentes. Puedes acotar por isla, municipio o curso.')
                    ofertas=ofertas[:20]
            if not ofertas: return abstener('Chacho aprende a escribir. Revisa si se te fue el baifo.')
            for d in ofertas:
                modalidad=d.Modalidad
                if ' semi.' in d.Estudio.lower(): modalidad += ' (la denominación de la oferta indica semipresencial)'
                partes.append(f'{d.Estudio}: {d.DenominacionCentro}, {d.Municipio}, {d.Isla}. Modalidad: {modalidad}. Curso escolar: {d.CursoEscolar}. {citar(d)}')
        if campos:
            fichas=[d for d in candidatos if d.tipo_documento=='informacion_fp']
            if not fichas:
                # Respaldo por nombre exacto de ciclo, sin modificar el ranking BM25.
                fichas=[d for _, d in self.corpus[self.corpus.tipo_documento=='informacion_fp'].iterrows() if coincide_ciclo(q,d.Estudio)]
                if not fichas and not oferta:
                    catalogo=self.corpus[self.corpus.tipo_documento=='informacion_fp']
                    nivel=re.search(r'\b(?:grado|fp)\s+(basico|medio|superior)\b',q)
                    familias=detectar_familias(q, catalogo.Familia)
                    if not nivel and not familias:
                        return abstener('Indica el grado o la familia profesional que te interesa.')
                    for _, d in catalogo.iterrows():
                        if not plegar(d.Nivel).startswith('ciclo formativo de grado '): continue
                        if nivel and not plegar(d.Nivel).startswith('ciclo formativo de grado '+nivel.group(1)): continue
                        if familias and nombre_familia(d.Familia) not in familias: continue
                        fichas.append(d)
                    if not fichas: return abstener('No encontramos fichas para ese grado o familia.')
                    partes.append('Información procedente de fuentes oficiales; no garantiza la admisión. Los requisitos pueden variar según el ciclo.')
                    for campo in campos:
                        grupos={}
                        for d in fichas:
                            if d[campo]: grupos.setdefault(d[campo], []).append(d)
                        if not grupos: return abstener('Las fichas no contienen los datos solicitados.')
                        if len(grupos)>10: partes.append(f'Se muestran 10 de {len(grupos)} textos distintos; acota por ciclo.')
                        for texto, grupo in list(grupos.items())[:10]:
                            partes.append(f'{campo.replace("_"," ")} — '+ '; '.join(d.Estudio for d in grupo)+': '+texto+' '+ ' '.join(citar(d) for d in grupo))
                    return dict(estado='respuesta', respuesta='\n\n'.join(partes), fuentes=fuentes, recuperados=ids)
                if len(fichas)!=1: return abstener('No encontramos una ficha inequívoca del ciclo solicitado.')
            d=fichas[0]
            for campo in campos:
                if not d[campo]: return abstener('La ficha no contiene todos los datos solicitados.')
                partes.append(f'{d.Estudio} — {campo.replace("_"," ")}: {d[campo]} {citar(d)}')
        return dict(estado='respuesta', respuesta='\n\n'.join(partes), fuentes=fuentes, recuperados=ids)

def plegar(texto):
    return ''.join(c for c in unicodedata.normalize('NFD',unicodedata.normalize('NFKC',texto).lower()) if not unicodedata.combining(c))

def nombre_ciclo(estudio):
    nombre=re.sub(r'^(?:tecnico(?: superior| basico)?|curso de especializacion) en ', '', plegar(estudio))
    nombre=re.sub(r'^.*? [–—-] ', '', nombre)
    nombre=re.sub(r'\s*\([^)]*\)', '', nombre).strip()
    return nombre

def coincide_ciclo(q, estudio):
    nombre=nombre_ciclo(estudio)
    return bool(nombre and re.search(r'(?<!\w)'+re.escape(nombre)+r'(?!\w)',q))

def coincide_centro(q, centro):
    nombre=re.sub(r'^(ies|cifp|cpfp|ceip|cpeips)\s+', '', plegar(centro)).strip()
    return bool(nombre and re.search(r'(?<!\w)'+re.escape(nombre)+r'(?!\w)',q))


def nombre_familia(valor):
    return ' '.join(re.findall(r'\w+', re.sub(r'\s*\([^)]*\)', '', plegar(valor.split('|')[0]))))


def detectar_familias(q, valores):
    nombres={nombre_familia(v) for v in valores if v}
    consulta=' '.join(re.findall(r'\w+', plegar(q)))
    def contiene(t):
        return bool(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',consulta))
    alias={'maritimo pesquera': ['maritimo y pesca','maritimo pesquero','pesca'],
           'agraria':['agricultura'], 'imagen personal':['peluqueria y estetica'],
           'transporte y mantenimiento de vehiculos':['mecanica de coches','mecanica de vehiculos']}
    exactas={n for n in nombres if contiene(n) or any(contiene(a) for a in alias.get(n,[]))}
    if exactas: return exactas
    # Solo términos distintivos: una palabra compartida no identifica una familia.
    palabras={n:set(n.split())-{'medio','superior','basico','grado','servicios','personal','mantenimiento'} for n in nombres}
    return {n for n,ws in palabras.items() if any(len(w)>=5 and contiene(w) and sum(w in otros for otros in palabras.values())==1 for w in ws)}
