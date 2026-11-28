from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


class InventarioCrear(BaseModel):
    id_producto: int = Field(gt=0)
    stock_actual: int = Field(default=0, ge=0, le=2147483647)
    stock_minimo: int = Field(default=5, ge=0, le=2147483647)


class MovimientoCrear(BaseModel):
    id_producto: int = Field(gt=0)
    cantidad: int = Field(gt=0, le=2147483647)
    motivo: str | None = Field(default=None, max_length=255)


class InventarioRespuesta(BaseModel):
    id_inventario: int
    id_producto: int
    stock_actual: int
    stock_minimo: int
    fecha_actualizacion: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class MovimientoRespuesta(BaseModel):
    id_movimiento: int
    id_producto: int
    tipo: str
    cantidad: int
    motivo: str | None = None
    fecha_movimiento: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
