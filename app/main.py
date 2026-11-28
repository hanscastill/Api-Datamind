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
