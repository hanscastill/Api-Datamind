from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict


class DetalleVentaCrear(BaseModel):
    id_producto: int = Field(gt=0)
    cantidad: int = Field(gt=0, le=2147483647)


class VentaCrear(BaseModel):
    id_cliente: int = Field(gt=0)
    id_usuario: int = Field(gt=0)
    productos: list[DetalleVentaCrear] = Field(min_length=1)


class DetalleVentaRespuesta(BaseModel):
    id_detalle: int
    id_venta: int
    id_producto: int
    cantidad: int
    precio_unitario: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


class VentaRespuesta(BaseModel):
    id_venta: int
    id_cliente: int
    id_usuario: int
    fecha_venta: datetime | None = None
    total: Decimal
    estado: str

    model_config = ConfigDict(from_attributes=True)
