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


class JustIAApplication:
    """
    Clase principal de la aplicación.
    """

    def run(self):

        # Repositorio de documentos
        repository = LegalDocumentMemoryRepository()

        # Servicio de documentos
        document_service = LegalDocumentService(repository)

        # Cargar el corpus
        corpus_loader = CorpusLoader()

        documents, vector_store, chunk_repository = corpus_loader.load(
            Path("data/corpus")
        )

        # Registrar documentos
        for document in documents:
            document_service.create_document(document)

        # Servicio de búsqueda
        search_service = SemanticSearchService(vector_store)

        # Controlador principal
        controller = ApplicationController(
            documents=documents,
            vector_store=vector_store,
            chunk_repository=chunk_repository,
            search_service=search_service,
        )

        # Iniciar aplicación
        controller.run()