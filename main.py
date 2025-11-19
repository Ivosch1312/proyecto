from fastapi import FastAPI # Importa FastAPI
from fastapi.middleware.cors import CORSMiddleware # Middleware para CORS
import models # Importa los modelos para asegurarse de que estén registrados
from database import create_db_and_tables # Asegura que la base de datos y las tablas existan
from contextlib import asynccontextmanager # Para manejar el ciclo de vida de la aplicacion
from autos import router as autos_router # Router para autos
from ventas import router as ventas_router # Router para ventas

@asynccontextmanager # Maneja el ciclo de vida de la aplicacion
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan) # Crea la aplicacion FastAPI

# Incluye los routers
app.include_router(autos_router) 
app.include_router(ventas_router)

app.add_middleware( # Agrega el middleware CORS
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
 # Endpoint raiz
@app.get("/") 
def home():
    return {"message": "Me costo mucho, porfa pongame 10!"}