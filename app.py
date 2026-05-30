from fastapi import FastAPI
from datetime import datetime
import random
import asyncio

app = FastAPI(
    title="API GPS Equipos",
    version="1.0.0"
)

equipos = ["CAM_001", "CAM_002", "CAM_003", "CAM_004", "CAM_005"]
estados = ["OPERATIVO", "DETENIDO", "FALLA"]

historico_eventos = []


def generar_eventos_gps():
    eventos = []

    for equipo in equipos:
        evento = {
            "equipo_id": equipo,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "latitud": round(random.uniform(-10, -8), 6),
            "longitud": round(random.uniform(-78, -76), 6),
            "velocidad": random.randint(0, 80),
            "estado": random.choice(estados)
        }

        eventos.append(evento)

    return eventos


@app.on_event("startup")
async def iniciar_generador():
    asyncio.create_task(generar_cada_minuto())


async def generar_cada_minuto():
    while True:
        eventos = generar_eventos_gps()
        historico_eventos.extend(eventos)

        print(f"{len(eventos)} eventos generados - {datetime.now()}")

        await asyncio.sleep(60)


@app.get("/")
def home():
    return {
        "mensaje": "API GPS funcionando"
    }


@app.get("/gps/eventos")
def obtener_ultimos_eventos():
    return historico_eventos[-len(equipos):]


@app.get("/gps/historico")
def obtener_historico():
    return historico_eventos


@app.get("/gps/historico/{equipo_id}")
def obtener_historico_equipo(equipo_id: str):
    return [
        evento for evento in historico_eventos
        if evento["equipo_id"] == equipo_id
    ]