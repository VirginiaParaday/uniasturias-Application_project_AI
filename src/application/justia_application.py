from pathlib import Path

from src.config.settings import Settings

from src.application.loaders.corpus_loader import CorpusLoader

from src.application.services.semantic_search_service import (
    SemanticSearchService,
)

from src.application.services.legal_document_service import (
    LegalDocumentService,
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
        service = LegalDocumentService(repository)

        # Cargar el corpus
        corpus_loader = CorpusLoader()

        documents, vector_store, chunk_repository = corpus_loader.load(
            Path("data/corpus")
        )

        # Registrar documentos
        for document in documents:
            service.create_document(document)

        # Servicio de búsqueda semántica
        search_service = SemanticSearchService(vector_store)

        print("\n" + "=" * 60)
        print(Settings.APP_NAME)
        print("=" * 60)

        print(f"Documentos cargados: {len(documents)}")

        while True:

            question = input(
                "\nEscribe tu pregunta jurídica (o 'salir'): "
            )

            if question.lower() == "salir":
                break

            results = search_service.search(question)

            print("\n" + "=" * 60)
            print("RESULTADOS")
            print("=" * 60)

            for index, result in enumerate(results, start=1):

                embedding = result["embedding"]

                score = result["score"]

                chunk = chunk_repository.find_by_id(
                    embedding.chunk_id
                )

                print(f"\nResultado #{index}")
                print(f"Similitud: {score:.4f}")
                print("-" * 60)
                print(chunk.content)