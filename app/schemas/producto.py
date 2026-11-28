from decimal import Decimal
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class ProductoBase(BaseModel):

    codigo: str = Field(min_length=1, max_length=50)

    nombre: str = Field(min_length=2, max_length=150)

    descripcion: str | None = None

    id_categoria: int = Field(gt=0)

    precio: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    costo: Decimal = Field(
        ge=0,
        max_digits=12,
        decimal_places=2
    )


class ProductoCrear(ProductoBase):
    pass


class ProductoActualizar(ProductoBase):

    estado: bool = True


class ProductoRespuesta(ProductoBase):

    id_producto: int

    estado: bool

    fecha_creacion: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
