from fastapi import APIRouter, Depends, HTTPException, Query

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.categoria import Categoria

from app.schemas.categoria import (
    CategoriaCrear,
    CategoriaActualizar,
    CategoriaRespuesta
)


router = APIRouter(
    prefix="/api/v1/categorias",
    tags=["Categorias"]
)


# LISTAR CATEGORIAS

@router.get("", response_model=list[CategoriaRespuesta])
def listar_categorias(
    limit: int = Query(100, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):

    return (
        db.query(Categoria)
        .order_by(Categoria.id_categoria)
        .offset(offset)
        .limit(limit)
        .all()
    )


# CONSULTAR CATEGORIA

@router.get(
    "/{id_categoria}",
    response_model=CategoriaRespuesta
)
def consultar_categoria(
    id_categoria: int,
    db: Session = Depends(get_db)
):

    categoria = db.get(Categoria, id_categoria)

    if not categoria:
        raise HTTPException(
            status_code=404,
            detail="Categoria no encontrada"
        )

    return categoria


# REGISTRAR CATEGORIA

@router.post(
    "",
    response_model=CategoriaRespuesta,
    status_code=201
)
def registrar_categoria(
    datos: CategoriaCrear,
    db: Session = Depends(get_db)
):

    categoria = Categoria(**datos.model_dump())

    db.add(categoria)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="La categoria ya existe o los datos son incompatibles"
        )

    db.refresh(categoria)

    return categoria


# ACTUALIZAR CATEGORIA

@router.put(
    "/{id_categoria}",
    response_model=CategoriaRespuesta
)
def actualizar_categoria(
    id_categoria: int,
    datos: CategoriaActualizar,
    db: Session = Depends(get_db)
):

    categoria = db.get(Categoria, id_categoria)

    if not categoria:
        raise HTTPException(
            status_code=404,
            detail="Categoria no encontrada"
        )

    for campo, valor in datos.model_dump().items():
        setattr(categoria, campo, valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Nombre duplicado o datos incompatibles"
        )

    db.refresh(categoria)

    return categoria


# ELIMINAR CATEGORIA

@router.delete("/{id_categoria}")
def eliminar_categoria(
    id_categoria: int,
    db: Session = Depends(get_db)
):

    categoria = db.get(Categoria, id_categoria)

    if not categoria:
        raise HTTPException(
            status_code=404,
            detail="Categoria no encontrada"
        )

    db.delete(categoria)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="No se puede eliminar una categoria relacionada con productos"
        )

    return {
        "status": "success",
        "mensaje": "Categoria eliminada correctamente",
        "id_categoria": id_categoria
    }
