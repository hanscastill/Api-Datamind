from sqlalchemy import (
    Column, Integer, String,
    Boolean, TIMESTAMP, text
)

from app.database import Base


class Cliente(Base):

    __tablename__ = "clientes"

    id_cliente = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    nombre = Column(String(150), nullable=False)
    documento = Column(String(30), unique=True)
    correo = Column(String(150))
    telefono = Column(String(30))
    ciudad = Column(String(100))

    estado = Column(
        Boolean,
        server_default=text("1")
    )

    fecha_registro = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )
