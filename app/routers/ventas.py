from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.venta import Venta
from app.models.detalle_venta import DetalleVenta
from app.models.producto import Producto
from app.models.inventario import Inventario
from app.models.movimiento import Movimiento

from app.schemas.venta import (
    VentaCrear,
    VentaRespuesta,
    DetalleVentaRespuesta
)

router = APIRouter(
    prefix="/api/v1/ventas",
    tags=["Ventas"]
)


# LISTAR VENTAS

@router.get("", response_model=list[VentaRespuesta])
def listar_ventas(db: Session = Depends(get_db)):
    return db.query(Venta).order_by(
        Venta.id_venta.desc()
    ).all()


# REGISTRAR VENTA

@router.post("", response_model=VentaRespuesta, status_code=201)
def registrar_venta(
    datos: VentaCrear,
    db: Session = Depends(get_db)
):
    try:
        cliente = db.execute(
            text("""
                SELECT id_cliente FROM clientes
                WHERE id_cliente = :id AND estado = 1
            """),
            {"id": datos.id_cliente}
        ).first()

        if not cliente:
            raise HTTPException(
                status_code=404,
                detail="Cliente activo no encontrado"
            )

        usuario = db.execute(
            text("""
                SELECT id_usuario FROM usuarios
                WHERE id_usuario = :id AND estado = 1
            """),
            {"id": datos.id_usuario}
        ).first()

        if not usuario:
            raise HTTPException(
                status_code=404,
                detail="Usuario activo no encontrado"
            )

        venta = Venta(
            id_cliente=datos.id_cliente,
            id_usuario=datos.id_usuario,
            total=Decimal("0.00"),
            estado="COMPLETADA"
        )

        db.add(venta)
        db.flush()

        total = Decimal("0.00")

        for item in sorted(
            datos.productos,
            key=lambda p: p.id_producto
        ):
            producto = db.query(Producto).filter(
                Producto.id_producto == item.id_producto,
                Producto.estado == True
            ).with_for_update().first()

            if not producto:
                raise HTTPException(
                    status_code=404,
                    detail=f"Producto {item.id_producto} no encontrado"
                )

            inventario = db.query(Inventario).filter(
                Inventario.id_producto == item.id_producto
            ).with_for_update().first()

            if not inventario:
                raise HTTPException(
                    status_code=400,
                    detail=f"Producto {item.id_producto} sin inventario"
                )

            if inventario.stock_actual < item.cantidad:
                raise HTTPException(
                    status_code=400,
                    detail=f"Stock insuficiente para {producto.nombre}"
                )

            precio = Decimal(str(producto.precio))
            subtotal = precio * item.cantidad
            total += subtotal

            if total > Decimal("999999999999.99"):
                raise HTTPException(
                    status_code=400,
                    detail="Total de venta fuera del rango permitido"
                )

            detalle = DetalleVenta(
                id_venta=venta.id_venta,
                id_producto=item.id_producto,
                cantidad=item.cantidad,
                precio_unitario=precio
            )

            inventario.stock_actual -= item.cantidad

            movimiento = Movimiento(
                id_producto=item.id_producto,
                tipo="SALIDA",
                cantidad=item.cantidad,
                motivo=f"Venta #{venta.id_venta}"
            )

            db.add(detalle)
            db.add(movimiento)

        venta.total = total

        db.commit()
        db.refresh(venta)

        return venta

    except Exception:
        db.rollback()
        raise


# CONSULTAR VENTA

@router.get("/{id_venta}", response_model=VentaRespuesta)
def consultar_venta(
    id_venta: int,
    db: Session = Depends(get_db)
):
    venta = db.query(Venta).filter(
        Venta.id_venta == id_venta
    ).first()

    if not venta:
        raise HTTPException(
            status_code=404,
            detail="Venta no encontrada"
        )

    return venta


# CONSULTAR DETALLE

@router.get(
    "/{id_venta}/detalle",
    response_model=list[DetalleVentaRespuesta]
)
def consultar_detalle(
    id_venta: int,
    db: Session = Depends(get_db)
):
    venta = db.query(Venta).filter(
        Venta.id_venta == id_venta
    ).first()

    if not venta:
        raise HTTPException(
            status_code=404,
            detail="Venta no encontrada"
        )

    return db.query(DetalleVenta).filter(
        DetalleVenta.id_venta == id_venta
    ).all()


# ANULAR VENTA

@router.put("/{id_venta}/anular")
def anular_venta(
    id_venta: int,
    db: Session = Depends(get_db)
):
    try:
        venta = db.query(Venta).filter(
            Venta.id_venta == id_venta
        ).with_for_update().first()

        if not venta:
            raise HTTPException(
                status_code=404,
                detail="Venta no encontrada"
            )

        if venta.estado != "COMPLETADA":
            raise HTTPException(
                status_code=400,
                detail="Solo se pueden anular ventas completadas"
            )

        detalles = db.query(DetalleVenta).filter(
            DetalleVenta.id_venta == id_venta
        ).order_by(DetalleVenta.id_producto).all()

        for detalle in detalles:
            inventario = db.query(Inventario).filter(
                Inventario.id_producto == detalle.id_producto
            ).with_for_update().first()

            if not inventario:
                raise HTTPException(
                    status_code=400,
                    detail="Inventario no encontrado"
                )

            if inventario.stock_actual + detalle.cantidad > 2147483647:
                raise HTTPException(
                    status_code=400,
                    detail="Stock fuera del rango permitido"
                )

            inventario.stock_actual += detalle.cantidad

            movimiento = Movimiento(
                id_producto=detalle.id_producto,
                tipo="ENTRADA",
                cantidad=detalle.cantidad,
                motivo=f"Anulacion venta #{id_venta}"
            )

            db.add(movimiento)

        venta.estado = "ANULADA"

        db.commit()

        return {
            "status": "success",
            "mensaje": "Venta anulada correctamente",
            "id_venta": id_venta
        }

    except Exception:
        db.rollback()
        raise
