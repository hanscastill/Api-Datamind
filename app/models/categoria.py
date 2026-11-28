from sqlalchemy import Column, Integer, String

from app.database import Base


class Categoria(Base):

    __tablename__ = "categorias"

    id_categoria = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = Column(
        String(100),
        nullable=False,
        unique=True
    )

    descripcion = Column(String(255))
