class MainMenu:
    """
    Menú principal de JustIA Colombia.
    """

    def show(self):

        print("\n" + "=" * 70)
        print("JUSTIA COLOMBIA".center(70))
        print("=" * 70)

        print("1. Consultar información jurídica")

        print("2. Ver documentos cargados")

        print("3. Ver estadísticas del corpus")

        print("4. Reconstruir índice vectorial")

        print("5. Salir")

        print("=" * 70)

        return input("Seleccione una opción: ")