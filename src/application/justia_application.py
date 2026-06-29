from pathlib import Path

from src.application.loaders.corpus_loader import CorpusLoader
from src.application.services.legal_document_service import LegalDocumentService

from src.config.settings import Settings

from src.infrastructure.repositories.in_memory.legal_document_memory_repository import (
    LegalDocumentMemoryRepository,
)


class JustIAApplication:
    """
    Clase principal de la aplicación.
    """

    def run(self):

        repository = LegalDocumentMemoryRepository()

        service = LegalDocumentService(repository)

        corpus_loader = CorpusLoader()

        documents = corpus_loader.load(
            Path("data/corpus")
        )

        for document in documents:
            service.create_document(document)

        print("\n" + "=" * 60)
        print(Settings.APP_NAME)
        print("=" * 60)

        print(f"Documentos cargados: {len(documents)}")