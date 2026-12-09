from functools import lru_cache
from fastapi import FastAPI
from pydantic import BaseModel, Field
from servicio import cargar, consultar, AVISO

app = FastAPI(title='OrientaFP Canarias', version='1.0')

class Consulta(BaseModel):
    pregunta: str = Field(max_length=1000)

@lru_cache(maxsize=1)
def asistente():
    return cargar()

@app.get('/salud')
def salud():
    return {'estado':'activo', 'aviso':AVISO}

@app.post('/consulta')
def consulta(datos: Consulta):
    return {**consultar(asistente(), datos.pregunta), 'aviso':AVISO}
