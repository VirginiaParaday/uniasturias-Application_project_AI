from pathlib import Path

from src.application.loaders.corpus_loader import CorpusLoader

from src.application.services.semantic_search_service import (
    SemanticSearchService,
)

from src.application.services.legal_document_service import (
    LegalDocumentService,
)

from src.presentation.controllers.application_controller import (
    ApplicationController,
)

from src.infrastructure.repositories.in_memory.legal_document_memory_repository import (
    LegalDocumentMemoryRepository,
)


class Container:
    """
    Contenedor de dependencias.
    """

    def build(self):

        repository = LegalDocumentMemoryRepository()

        document_service = LegalDocumentService(repository)

        corpus_loader = CorpusLoader()

        (
            documents,
            vector_store,
            chunk_repository,
        ) = corpus_loader.load(
            Path("data/corpus")
        )

        for document in documents:

            document_service.create_document(document)

        search_service = SemanticSearchService(
            vector_store
        )

        controller = ApplicationController(
            documents=documents,
            vector_store=vector_store,
            chunk_repository=chunk_repository,
            search_service=search_service,
        )

        return controller