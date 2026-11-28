from pydantic import BaseModel, Field, ConfigDict


class CategoriaBase(BaseModel):

    nombre: str = Field(
        min_length=2,
        max_length=100
    )

    descripcion: str | None = Field(
        default=None,
        max_length=255
    )


class CategoriaCrear(CategoriaBase):
    pass


class CategoriaActualizar(CategoriaBase):
    pass


class CategoriaRespuesta(CategoriaBase):

    id_categoria: int

    model_config = ConfigDict(
        from_attributes=True
    )
