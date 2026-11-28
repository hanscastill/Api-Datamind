import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Settings:

    APP_NAME = "DataMind API"
    APP_VERSION = "1.0.0"

    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))

    DB_NAME = os.environ["MYSQL_DATABASE"]
    DB_USER = os.environ["MYSQL_USER"]
    DB_PASSWORD = os.environ["MYSQL_PASSWORD"]


settings = Settings()
