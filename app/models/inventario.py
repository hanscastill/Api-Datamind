from sqlalchemy import Column, Integer, ForeignKey, TIMESTAMP, text
from app.database import Base


class Inventario(Base):
    __tablename__ = "inventarios"

    id_inventario = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    id_producto = Column(
        Integer,
        ForeignKey("productos.id_producto"),
        nullable=False,
        unique=True
    )

    stock_actual = Column(
        Integer,
        nullable=False,
        server_default=text("0")
    )

    stock_minimo = Column(
        Integer,
        nullable=False,
        server_default=text("5")
    )

    fecha_actualizacion = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP"),
        server_onupdate=text("CURRENT_TIMESTAMP")
    )
