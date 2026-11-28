from sqlalchemy import (
    Column, Integer, String, Text,
    Numeric, Boolean, DateTime, ForeignKey
)
from sqlalchemy.sql import func

from app.database import Base
from app.models.categoria import Categoria


class Producto(Base):

    __tablename__ = "productos"

    id_producto = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    codigo = Column(
        String(50),
        nullable=False,
        unique=True
    )

    nombre = Column(
        String(150),
        nullable=False
    )

    descripcion = Column(Text)

    id_categoria = Column(
        Integer,
        ForeignKey("categorias.id_categoria"),
        nullable=False
    )

    precio = Column(Numeric(12, 2), nullable=False)

    costo = Column(Numeric(12, 2), nullable=False)

    estado = Column(Boolean, default=True)

    fecha_creacion = Column(
        DateTime,
        server_default=func.now()
    )
