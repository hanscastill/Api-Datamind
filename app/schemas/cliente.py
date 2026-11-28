from datetime import datetime
from pydantic import (
    BaseModel, EmailStr,
    Field, ConfigDict
)


class ClienteBase(BaseModel):

    nombre: str = Field(
        min_length=2,
        max_length=150
    )

    documento: str | None = Field(
        default=None,
        max_length=30
    )

    correo: EmailStr | None = Field(
        default=None,
        max_length=150
    )

    telefono: str | None = Field(
        default=None,
        max_length=30
    )

    ciudad: str | None = Field(
        default=None,
        max_length=100
    )


class ClienteCrear(ClienteBase):
    pass


class ClienteActualizar(ClienteBase):
    estado: bool = True


class ClienteRespuesta(ClienteBase):

    id_cliente: int
    estado: bool
    fecha_registro: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
