from sqlalchemy import Column, Integer, String
from app.models.venta import Base


class Rol(Base):
    __tablename__ = "roles"

    id_rol = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = Column(
        String(50),
        unique=True,
        nullable=False
    )

    descripcion = Column(
        String(255),
        nullable=True
    )
