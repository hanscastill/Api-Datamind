from fastapi import FastAPI

app = FastAPI(
    title="DataMind API",
    description=(
        "Plataforma de servicios REST para analitica "
        "empresarial, inteligencia artificial y Big Data."
    ),
    version="1.0.0"
)


@app.get("/", tags=["Inicio"])
def inicio():
    return {
        "proyecto": "DataMind API",
        "version": "1.0.0",
        "estado": "Activo",
        "mensaje": "Bienvenido a DataMind API",
        "documentacion": "/docs"
    }


@app.get("/health", tags=["Sistema"])
def health():
    return {
        "status": "success",
        "servicio": "DataMind API",
        "estado": "operativo"
    }


@app.get("/api/v1/modulos", tags=["Sistema"])
def listar_modulos():
    modulos = [
        "Autenticacion",
        "Usuarios",
        "Clientes",
        "Productos",
        "Ventas",
        "Inventarios",
        "Analitica",
        "Predicciones",
        "Agente IA",
        "Reportes",
        "Alertas",
        "Auditoria"
    ]

    return {
        "status": "success",
        "total": len(modulos),
        "modulos": modulos
    }


from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from app.database import verificar_conexion


@app.get("/api/v1/database/status", tags=["Base de datos"])
def estado_base_datos():

    try:
        return verificar_conexion()

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Base de datos no disponible"
        )


from app.routers import clientes

app.include_router(clientes.router)


from app.routers import categorias

app.include_router(categorias.router)


from app.routers import productos

app.include_router(productos.router)


from app.routers import inventarios

app.include_router(inventarios.router)


from app.models.rol import Rol
from app.models.usuario import Usuario

from app.routers import ventas

app.include_router(ventas.router)
