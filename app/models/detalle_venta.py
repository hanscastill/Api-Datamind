from sqlalchemy import Column, Integer, Numeric, ForeignKey, Computed
from app.database import Base


class DetalleVenta(Base):
    __tablename__ = "detalle_ventas"

    id_detalle = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    id_venta = Column(
        Integer,
        ForeignKey("ventas.id_venta"),
        nullable=False
    )

    id_producto = Column(
        Integer,
        ForeignKey("productos.id_producto"),
        nullable=False
    )

    cantidad = Column(
        Integer,
        nullable=False
    )

    precio_unitario = Column(
        Numeric(12, 2),
        nullable=False
    )

    subtotal = Column(
        Numeric(14, 2),
        Computed("cantidad * precio_unitario", persisted=True)
    )
