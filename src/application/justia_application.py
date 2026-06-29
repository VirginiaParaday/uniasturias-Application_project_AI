from pathlib import Path

from src.config.settings import Settings

from src.application.loaders.legal_document_loader import LegalDocumentLoader
from src.application.services.legal_document_service import LegalDocumentService

from src.infrastructure.repositories.in_memory.legal_document_memory_repository import (
    LegalDocumentMemoryRepository,
)


class JustIAApplication:
    """
    Clase principal de la aplicación.
    """

    def run(self):

        # Crear repositorio
        repository = LegalDocumentMemoryRepository()

        # Crear servicio
        service = LegalDocumentService(repository)

        # Crear cargador
        loader = LegalDocumentLoader()

        # Cargar documento
        document = loader.load(
            Path("data/corpus/labor/codigo_sustantivo_trabajo.txt")
        )

        # Guardar documento
        service.create_document(document)

        # Obtener documentos
        documents = service.get_documents()

        print("=" * 60)
        print(Settings.APP_NAME)
        print("=" * 60)

        print(f"Documentos cargados: {len(documents)}")
        print()

        for document in documents:
            print(document)