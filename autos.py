from fastapi import APIRouter, Depends, HTTPException, status, Query # Router para autos
from sqlmodel import Session # Sesion de la base de datos
from typing import List # Tipos de datos
from database import get_session # Obtener sesion de la base de datos
from models import AutoCreate, AutoUpdate, AutoResponse, AutoResponseWithVentas, VentaResponse # Modelos de autos y ventas
from repository import AutoRepository, VentaRepository # Repositorios de autos y ventas

router = APIRouter(prefix="/autos", tags=["Autos"]) # Router para autos

@router.post("/", response_model=AutoResponse, status_code=status.HTTP_201_CREATED)
def create_auto(
    auto_create: AutoCreate,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    existing_auto = repo.get_by_chasis(auto_create.numero_chasis)
    if existing_auto: # Si ya existe un auto con ese numero de chasis
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un auto con ese número de chasis.",
        )
    auto = repo.create_auto(auto_create)
    return auto

@router.get("/", response_model=List[AutoResponse])
def get_autos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1),
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    autos = repo.get_all(skip=skip, limit=limit)
    return autos

@router.get("/{auto_id}", response_model=AutoResponseWithVentas)
def get_auto_by_id(
    auto_id: int,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    auto = repo.get_by_id(auto_id)
    if not auto: # Si no se encuentra el auto, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    return auto

@router.get("/chasis/{numero_chasis}", response_model=AutoResponseWithVentas)
def get_auto_by_chasis(
    numero_chasis: str,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    auto = repo.get_by_chasis(numero_chasis)
    if not auto: # Si no se encuentra el auto, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    return auto

@router.put("/{auto_id}", response_model=AutoResponse)
def update_auto(
    auto_id: int,
    auto_update: AutoUpdate,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    auto = repo.get_by_id(auto_id)
    if not auto: # Si no se encuentra el auto, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    if auto_update.numero_chasis: # Si se esta actualizando el numero de chasis, verificar que no exista otro auto con ese numero
        existing_auto = repo.get_by_chasis(auto_update.numero_chasis)
        if existing_auto and existing_auto.id != auto_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya existe un auto con ese número de chasis.",
            )
    updated_auto = repo.update_auto(auto_id, auto_update)
    return updated_auto

@router.delete("/{auto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_auto(
    auto_id: int,
    session: Session = Depends(get_session),
):
    repo = AutoRepository(session)
    success = repo.delete_auto(auto_id)
    if not success: # Si no se encuentra el auto, lanzar error 404
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Auto no encontrado.",
        )
    return


@router.get("/{auto_id}/with-ventas", response_model=AutoResponseWithVentas)
def get_auto_with_ventas(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    auto = repo.get_by_id_with_ventas(auto_id)
    if not auto: # Si no se encuentra el auto,
        raise HTTPException(404, "Auto no encontrado")
    return auto 

@router.get("/{auto_id}/with-ventas", response_model=List[AutoResponseWithVentas])
def get_auto_with_ventas(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository(session)
    auto = repo.get_by_id_with_ventas(auto_id)
    if not auto: # Si no se encuentra el auto,
        raise HTTPException(404, "Auto no encontrado")
    return [auto] 