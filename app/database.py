from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings


DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=settings.DB_USER,
    password=settings.DB_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    database=settings.DB_NAME,
    query={"charset": "utf8mb4"}
)


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    connect_args={"connect_timeout": 5}
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def verificar_conexion():

    with engine.connect() as conexion:

        base_datos = conexion.execute(
            text("SELECT DATABASE()")
        ).scalar()

        version = conexion.execute(
            text("SELECT VERSION()")
        ).scalar()

        total_tablas = conexion.execute(
            text(
                "SELECT COUNT(*) "
                "FROM information_schema.tables "
                "WHERE table_schema = DATABASE() "
                "AND table_type = 'BASE TABLE'"
            )
        ).scalar()

        return {
            "status": "success",
            "estado": "Conectado",
            "motor": "MySQL",
            "base_datos": base_datos,
            "version_mysql": version,
            "total_tablas": total_tablas
        }
