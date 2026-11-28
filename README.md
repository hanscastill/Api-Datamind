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

## Base de datos MySQL

- Motor: MySQL 8.4
- Base de datos: datamind_db
- Total de tablas: 12
- Contenedor: datamind-mysql
- Conexion: SQLAlchemy y PyMySQL

## Configuracion de la base de datos

Crear el archivo .env utilizando .env.example como
referencia y establecer contrasenas seguras.

    docker compose up -d

Ejecutar el script database/schema.sql en MySQL.

## Endpoint de conexion

GET /api/v1/database/status

Permite verificar la conexion entre FastAPI y MySQL.

## Seguridad

Las credenciales se almacenan en variables de entorno.
El archivo .env no debe publicarse en GitHub.
El endpoint de diagnostico es para uso en desarrollo.

## Modulo de clientes

Modulo CRUD empresarial con persistencia en MySQL.

| Metodo | Endpoint | Funcion |
|---|---|---|
| GET | /api/v1/clientes | Listar clientes activos |
| GET | /api/v1/clientes/{id_cliente} | Consultar cliente |
| POST | /api/v1/clientes | Registrar cliente |
| PUT | /api/v1/clientes/{id_cliente} | Actualizar cliente |
| DELETE | /api/v1/clientes/{id_cliente} | Desactivar cliente |

### Caracteristicas

- Persistencia de datos en MySQL.
- Modelos ORM con SQLAlchemy.
- Validacion de datos con Pydantic.
- Validacion de correos electronicos.
- Control de documentos duplicados.
- Eliminacion logica de registros.
- Paginacion de resultados.
- Documentacion automatica con Swagger.
- Manejo de errores HTTP.


## Modulo de categorias

- Registro de categorias.
- Consulta individual y listado.
- Actualizacion de categorias.
- Eliminacion de categorias.

## Modulo de productos

- Registro de productos empresariales.
- Consulta individual y listado.
- Actualizacion de productos.
- Eliminacion logica.
- Busqueda por nombre y codigo.
- Filtrado por categoria.
- Control de codigos duplicados.
- Gestion de precios y costos.
- Integracion con MySQL y Swagger.

## Estado actual

- 19 endpoints REST disponibles.
- 12 tablas en MySQL.
- Modulos CRUD de clientes, categorias y productos.

