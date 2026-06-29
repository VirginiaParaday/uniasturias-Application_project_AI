from pathlib import Path

from src.application.loaders.legal_document_loader import (
    LegalDocumentLoader,
)

from src.infrastructure.vector_store.in_memory_vector_store import (
    InMemoryVectorStore,
)

from src.infrastructure.repositories.in_memory.legal_chunk_memory_repository import (
    LegalChunkMemoryRepository,
)


class CorpusLoader:
    """
    Carga todos los documentos del corpus.
    """

    def __init__(self):

        self.vector_store = InMemoryVectorStore()

        self.chunk_repository = LegalChunkMemoryRepository()

        self.document_loader = LegalDocumentLoader(
            self.vector_store,
            self.chunk_repository,
        )

    def load(self, corpus_path: Path):

        documents = []

        for file in corpus_path.rglob("*.txt"):

            print(f"Cargando: {file.name}")

            document = self.document_loader.load(file)

            documents.append(document)

        return (
            documents,
            self.vector_store,
            self.chunk_repository,
        )