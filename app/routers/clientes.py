from fastapi import (
    APIRouter, Depends,
    HTTPException, Query
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.cliente import Cliente

from app.schemas.cliente import (
    ClienteCrear,
    ClienteActualizar,
    ClienteRespuesta
)


router = APIRouter(
    prefix="/api/v1/clientes",
    tags=["Clientes"]
)


# LISTAR CLIENTES

@router.get(
    "",
    response_model=list[ClienteRespuesta]
)
def listar_clientes(
    limit: int = Query(100, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):

    return (
        db.query(Cliente)
        .filter(Cliente.estado == True)
        .order_by(Cliente.id_cliente)
        .offset(offset)
        .limit(limit)
        .all()
    )


# CONSULTAR CLIENTE

@router.get(
    "/{id_cliente}",
    response_model=ClienteRespuesta
)
def consultar_cliente(
    id_cliente: int,
    db: Session = Depends(get_db)
):

    cliente = db.get(Cliente, id_cliente)

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    return cliente


# REGISTRAR CLIENTE

@router.post(
    "",
    response_model=ClienteRespuesta,
    status_code=201
)
def registrar_cliente(
    datos: ClienteCrear,
    db: Session = Depends(get_db)
):

    cliente = Cliente(**datos.model_dump())

    db.add(cliente)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Documento duplicado o datos incompatibles"
        )

    db.refresh(cliente)

    return cliente


# ACTUALIZAR CLIENTE

@router.put(
    "/{id_cliente}",
    response_model=ClienteRespuesta
)
def actualizar_cliente(
    id_cliente: int,
    datos: ClienteActualizar,
    db: Session = Depends(get_db)
):

    cliente = db.get(Cliente, id_cliente)

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    for campo, valor in datos.model_dump().items():
        setattr(cliente, campo, valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Documento duplicado o datos incompatibles"
        )

    db.refresh(cliente)

    return cliente


# DESACTIVAR CLIENTE

@router.delete("/{id_cliente}")
def eliminar_cliente(
    id_cliente: int,
    db: Session = Depends(get_db)
):

    cliente = db.get(Cliente, id_cliente)

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente no encontrado"
        )

    cliente.estado = False

    db.commit()

    return {
        "status": "success",
        "mensaje": "Cliente desactivado correctamente",
        "id_cliente": id_cliente
    }
