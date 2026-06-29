from src.config.container import Container


class JustIAApplication:
    """
    Clase principal de la aplicación.
    """

    def run(self):

        controller = Container().build()

        controller.run()