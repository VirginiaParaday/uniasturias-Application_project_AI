from pathlib import Path
import time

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

        repository = LegalDocumentMemoryRepository()

        service = LegalDocumentService(repository)

        corpus_loader = CorpusLoader()

        documents, vector_store, chunk_repository = corpus_loader.load(
            Path("data/corpus")
        )

        for document in documents:
            service.create_document(document)

        search_service = SemanticSearchService(vector_store)

        print("\n" + "=" * 70)
        print(Settings.APP_NAME.center(70))
        print("=" * 70)

        print(f"Corpus cargado     : {len(documents)} documentos")
        print(f"Chunks indexados   : {len(chunk_repository.find_all())}")
        print(f"Embeddings         : {len(vector_store.get_all())}")
        print("Modelo IA          : paraphrase-multilingual-MiniLM-L12-v2")

        print("=" * 70)

        while True:

            question = input(
                "\nConsulta jurídica (escriba 'salir' para finalizar):\n> "
            )

            if question.lower() == "salir":
                break

            start_time = time.perf_counter()

            results = search_service.search(question)

            elapsed_time = time.perf_counter() - start_time

            print("\n" + "=" * 70)
            print("RESULTADOS DE LA BÚSQUEDA".center(70))
            print("=" * 70)

            print(f"Tiempo de búsqueda : {elapsed_time:.4f} segundos")

            print("=" * 70)

            for index, result in enumerate(results, start=1):

                embedding = result["embedding"]

                score = result["score"]

                chunk = chunk_repository.find_by_id(
                    embedding.chunk_id
                )

                print(f"\nRESULTADO #{index}")

                print("-" * 70)

                print(f"Documento : {chunk.document_title}")

                print(f"Tipo      : {chunk.document_type}")

                print(f"Área      : {chunk.legal_area}")

                print(f"Fuente    : {chunk.source}")

                print(f"Similitud : {score * 100:.2f}%")

                print("-" * 70)

                print(chunk.content)

            print("\n" + "=" * 70)