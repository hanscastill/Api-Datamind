from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.inventario import Inventario
from app.models.movimiento import Movimiento
from app.schemas.inventario import (
    InventarioRespuesta,
    MovimientoRespuesta
)

router = APIRouter(
    prefix="/api/v1/inventarios",
    tags=["Inventarios"]
)


@router.get("", response_model=list[InventarioRespuesta])
def listar_inventarios(db: Session = Depends(get_db)):
    return db.query(Inventario).all()


@router.get("/stock-bajo", response_model=list[InventarioRespuesta])
def consultar_stock_bajo(db: Session = Depends(get_db)):
    return db.query(Inventario).filter(
        Inventario.stock_actual <= Inventario.stock_minimo
    ).all()


@router.get("/movimientos", response_model=list[MovimientoRespuesta])
def listar_movimientos(db: Session = Depends(get_db)):
    return db.query(Movimiento).order_by(
        Movimiento.id_movimiento.desc()
    ).all()


@router.get("/{id_producto}", response_model=InventarioRespuesta)
def consultar_inventario(
    id_producto: int,
    db: Session = Depends(get_db)
):
    inventario = db.query(Inventario).filter(
        Inventario.id_producto == id_producto
    ).first()

    if inventario is None:
        raise HTTPException(
            status_code=404,
            detail="Inventario no encontrado"
        )

    return inventario


from fastapi import Query
from sqlalchemy.exc import IntegrityError
from app.models.producto import Producto
from app.schemas.inventario import InventarioCrear, MovimientoCrear


# REGISTRAR INVENTARIO

@router.post("", response_model=InventarioRespuesta, status_code=201)
def registrar_inventario(
    datos: InventarioCrear,
    db: Session = Depends(get_db)
):
    producto = db.query(Producto).filter(
        Producto.id_producto == datos.id_producto,
        Producto.estado == True
    ).first()

    if producto is None:
        raise HTTPException(404, "Producto activo no encontrado")

    existente = db.query(Inventario).filter(
        Inventario.id_producto == datos.id_producto
    ).first()

    if existente:
        raise HTTPException(409, "El producto ya tiene inventario")

    inventario = Inventario(
        id_producto=datos.id_producto,
        stock_actual=datos.stock_actual,
        stock_minimo=datos.stock_minimo
    )

    db.add(inventario)

    if datos.stock_actual > 0:
        db.add(Movimiento(
            id_producto=datos.id_producto,
            tipo="ENTRADA",
            cantidad=datos.stock_actual,
            motivo="Inventario inicial"
        ))

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Conflicto al registrar inventario")

    db.refresh(inventario)

    return inventario


# ACTUALIZAR STOCK MINIMO

@router.put("/{id_producto}", response_model=InventarioRespuesta)
def actualizar_stock_minimo(
    id_producto: int,
    stock_minimo: int = Query(ge=0, le=2147483647),
    db: Session = Depends(get_db)
):
    inventario = db.query(Inventario).filter(
        Inventario.id_producto == id_producto
    ).with_for_update().first()

    if inventario is None:
        raise HTTPException(404, "Inventario no encontrado")

    inventario.stock_minimo = stock_minimo

    db.commit()
    db.refresh(inventario)

    return inventario


# PROCESAR MOVIMIENTOS

def procesar_movimiento(datos, tipo, db):

    producto = db.query(Producto).filter(
        Producto.id_producto == datos.id_producto,
        Producto.estado == True
    ).first()

    if producto is None:
        raise HTTPException(404, "Producto activo no encontrado")

    inventario = db.query(Inventario).filter(
        Inventario.id_producto == datos.id_producto
    ).with_for_update().first()

    if inventario is None:
        raise HTTPException(404, "Inventario no encontrado")

    if tipo == "ENTRADA":

        if inventario.stock_actual + datos.cantidad > 2147483647:
            raise HTTPException(400, "Limite de stock excedido")

        inventario.stock_actual += datos.cantidad

    elif tipo == "SALIDA":

        if inventario.stock_actual < datos.cantidad:
            raise HTTPException(400, "Stock insuficiente")

        inventario.stock_actual -= datos.cantidad

    movimiento = Movimiento(
        id_producto=datos.id_producto,
        tipo=tipo,
        cantidad=datos.cantidad,
        motivo=datos.motivo
    )

    db.add(movimiento)
    db.commit()
    db.refresh(movimiento)

    return movimiento


# REGISTRAR ENTRADA

@router.post("/entradas", response_model=MovimientoRespuesta, status_code=201)
def registrar_entrada(
    datos: MovimientoCrear,
    db: Session = Depends(get_db)
):
    return procesar_movimiento(datos, "ENTRADA", db)


# REGISTRAR SALIDA

@router.post("/salidas", response_model=MovimientoRespuesta, status_code=201)
def registrar_salida(
    datos: MovimientoCrear,
    db: Session = Depends(get_db)
):
    return procesar_movimiento(datos, "SALIDA", db)
