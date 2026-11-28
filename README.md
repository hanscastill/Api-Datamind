# DataMind API

Plataforma de servicios REST para analitica empresarial,
inteligencia artificial y Big Data.

## Objetivo

Desarrollar una plataforma de APIs que permita gestionar,
procesar y analizar informacion empresarial para apoyar
la toma de decisiones.

## Tecnologias

- Python
- FastAPI
- Uvicorn
- Swagger / OpenAPI
- GitHub Codespaces
- GitHub

## Tecnologias previstas

- MySQL
- Scikit-learn
- Apache Spark
- Databricks
- Docker
- GitLab CI/CD

## Modulos previstos

1. Autenticacion
2. Usuarios
3. Clientes
4. Productos
5. Ventas
6. Inventarios
7. Analitica
8. Predicciones
9. Agente IA
10. Reportes
11. Alertas
12. Auditoria

## Endpoints disponibles

| Metodo | Endpoint | Descripcion |
|--------|----------|-------------|
| GET | / | Inicio |
| GET | /health | Estado del servicio |
| GET | /api/v1/modulos | Listado de modulos |
| GET | /docs | Swagger UI |
| GET | /redoc | Documentacion alternativa |

## Instalacion

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Ejecucion

    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

## Estado del proyecto

Version: 1.0.0
Estado: En desarrollo

API base implementada y validada.
Modulos empresariales pendientes de implementacion.
