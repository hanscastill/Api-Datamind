from fastapi import APIRouter, Depends, HTTPException, Query

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_

from app.database import get_db
from app.models.producto import Producto
from app.models.categoria import Categoria

from app.schemas.producto import (
    ProductoCrear,
    ProductoActualizar,
    ProductoRespuesta
)


router = APIRouter(
    prefix="/api/v1/productos",
    tags=["Productos"]
)


# LISTAR PRODUCTOS

@router.get("", response_model=list[ProductoRespuesta])
def listar_productos(
    buscar: str | None = None,
    id_categoria: int | None = None,
    limit: int = Query(100, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):

    consulta = db.query(Producto).filter(
        Producto.estado == True
    )

    if buscar:
        consulta = consulta.filter(
            or_(
                Producto.nombre.contains(buscar),
                Producto.codigo.contains(buscar)
            )
        )

    if id_categoria:
        consulta = consulta.filter(
            Producto.id_categoria == id_categoria
        )

    return (
        consulta
        .order_by(Producto.id_producto)
        .offset(offset)
        .limit(limit)
        .all()
    )


# CONSULTAR PRODUCTO

@router.get(
    "/{id_producto}",
    response_model=ProductoRespuesta
)
def consultar_producto(
    id_producto: int,
    db: Session = Depends(get_db)
):

    producto = db.get(Producto, id_producto)

    if not producto:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return producto


# REGISTRAR PRODUCTO

@router.post(
    "",
    response_model=ProductoRespuesta,
    status_code=201
)
def registrar_producto(
    datos: ProductoCrear,
    db: Session = Depends(get_db)
):

    categoria = db.get(
        Categoria,
        datos.id_categoria
    )

    if not categoria:
        raise HTTPException(
            status_code=404,
            detail="Categoria no encontrada"
        )

    producto = Producto(**datos.model_dump())

    db.add(producto)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Codigo duplicado o datos incompatibles"
        )

    db.refresh(producto)

    return producto


# ACTUALIZAR PRODUCTO

@router.put(
    "/{id_producto}",
    response_model=ProductoRespuesta
)
def actualizar_producto(
    id_producto: int,
    datos: ProductoActualizar,
    db: Session = Depends(get_db)
):

    producto = db.get(Producto, id_producto)

    if not producto:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    if not db.get(Categoria, datos.id_categoria):
        raise HTTPException(
            status_code=404,
            detail="Categoria no encontrada"
        )

    for campo, valor in datos.model_dump().items():
        setattr(producto, campo, valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Codigo duplicado o datos incompatibles"
        )

    db.refresh(producto)

    return producto


# ELIMINACION LOGICA

@router.delete("/{id_producto}")
def eliminar_producto(
    id_producto: int,
    db: Session = Depends(get_db)
):

    producto = db.get(Producto, id_producto)

    if not producto:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    producto.estado = False

    db.commit()

    return {
        "status": "success",
        "mensaje": "Producto desactivado correctamente",
        "id_producto": id_producto
    }
