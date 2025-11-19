from functools import lru_cache # Para cachear configuraciones
from typing import Generator # Para tipar generadores
from sqlmodel import SQLModel, Session, create_engine # SQLModel y creacion de motor de base de datos
from urllib.parse import quote_plus # Para manejar caracteres especiales en la URL de la base de datos

DATABASE_URL = f"postgresql+psycopg://postgres:{quote_plus('41817616')}@localhost:5432/autos" # URL de la base de datos, solucion a mi problema conectandome a postgtresql

engine = create_engine(DATABASE_URL, echo=True) # Crea el motor de la base de datos con echo para ver las consultas SQL en consola

def create_db_and_tables(): # Crea la base de datos y las tablas
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]: 
    """Get database session"""
    with Session(engine) as session:
        yield session

@lru_cache() # Cachea la configuracion de la base de datos
def get_settings():
    """Get database settings"""
    return {
        "database_url": DATABASE_URL
    }