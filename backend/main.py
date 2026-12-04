from contextlib import asynccontextmanager
from datetime import datetime
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

from backend.database import (init_db,guardar_consulta,obtener_ultimas_consultas)
from backend.orientation import (evaluar_consulta)

class ConsultaRequest(BaseModel):
    consulta: str = Field(...,min_length=3,description="Texto de la consulta de orientación en salud")

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db
    yield

app = FastAPI(
    title="Health Orientation Assistant API",
    version="0.1.0",
    lifespan=lifespan,
)

@app.get("/health")
def health_check():
    return {"status","ok"}

@app.post("/consultas",status_code=201)
def crear_consultas(payload: ConsultaRequest):
    texto = payload.consulta.strip()
    if not texto:
        raise HTTPException(status_code=400, detail="La consulta no puede estar vacía")
    creado_en = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    orientacion = evaluar_consulta(texto)
    resumen = orientacion["resumen"]
    nivel_urgencia = orientacion["nivel_urgencia"]
    recomendacion = orientacion["recomendacion"]

    guardar_consulta(
        consulta=texto,
        resumen=resumen,
        nivel_urgencia=nivel_urgencia,
        recomendacion=recomendacion,
        creado_en=creado_en,
    )

    return {
        "mensaje": "Consulta guardada correctamente",
        "data": {
            "consulta": texto,
            "resumen": resumen,
            "nivel_urgencia": nivel_urgencia,
            "recomendacion": recomendacion,
            "creado_en": creado_en,
        },
    }
@app.get("/consultas")
def listar_consultas(limite: int = 5):
    if limite < 1 or limite > 50:
        raise HTTPException(status_code=400, detail="El parámetro limite debe estar entre 1 y 50.")

    filas = obtener_ultimas_consultas(limite=limite)
    return{
        "total": len(filas),
        "consultas": [
            {
                "id": fila[0],
                "consulta": fila[1],
                "resumen": fila[2],
                "nivel_urgencia": fila[3],
                "recomendacion": fila[4],
                "creado_en": fila[5],
            }
            for fila in filas
        ],
    }