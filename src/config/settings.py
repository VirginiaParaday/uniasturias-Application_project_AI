from pathlib import Path
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()


class Settings:
    """Configuración general de la aplicación."""

    BASE_DIR = Path(__file__).resolve().parents[2]

    APP_NAME = os.getenv("APP_NAME")
    APP_VERSION = os.getenv("APP_VERSION")
    APP_ENV = os.getenv("APP_ENV")
    APP_DEBUG = os.getenv("APP_DEBUG")

    DATA_PATH = BASE_DIR / os.getenv("DATA_PATH")
    DOCS_PATH = BASE_DIR / os.getenv("DOCS_PATH")
    LOG_LEVEL = os.getenv("LOG_LEVEL")