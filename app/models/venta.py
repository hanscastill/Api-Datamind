from sqlalchemy import Column, Integer, Numeric, Enum, ForeignKey, TIMESTAMP, text
from app.database import Base


class Venta(Base):
    __tablename__ = "ventas"

    id_venta = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    id_cliente = Column(
        Integer,
        ForeignKey("clientes.id_cliente"),
        nullable=False
    )

    id_usuario = Column(
        Integer,
        ForeignKey("usuarios.id_usuario"),
        nullable=False
    )

    fecha_venta = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

    total = Column(
        Numeric(14, 2),
        nullable=False,
        default=0
    )

    estado = Column(
        Enum("PENDIENTE", "COMPLETADA", "ANULADA"),
        default="PENDIENTE"
    )
