class DocumentsView:
    """
    Vista para listar los documentos cargados.
    """

    def show(self, documents):

        print("\n" + "=" * 70)
        print("DOCUMENTOS CARGADOS".center(70))
        print("=" * 70)

        for index, document in enumerate(documents, start=1):

            print(
                f"{index}. {document.title} ({document.document_type.value})"
            )

        print("=" * 70)