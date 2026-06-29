from src.config.settings import Settings


class JustIAApplication:
    """Clase principal de la aplicación."""

    def run(self):
        print("=" * 60)
        print(Settings.APP_NAME)
        print(f"Versión: {Settings.APP_VERSION}")
        print("=" * 60)

        print(f"Entorno : {Settings.APP_ENV}")
        print(f"Debug   : {Settings.APP_DEBUG}")
        print(f"Datos   : {Settings.DATA_PATH}")
        print(f"Docs    : {Settings.DOCS_PATH}")

        print("\nAplicación iniciada correctamente.")