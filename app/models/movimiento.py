from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP, Enum, text
from app.database import Base


class Movimiento(Base):
    __tablename__ = "movimientos"

    id_movimiento = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    id_producto = Column(
        Integer,
        ForeignKey("productos.id_producto"),
        nullable=False
    )

    tipo = Column(
        Enum("ENTRADA", "SALIDA"),
        nullable=False
    )

    cantidad = Column(
        Integer,
        nullable=False
    )

    motivo = Column(
        String(255),
        nullable=True
    )

    fecha_movimiento = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )
