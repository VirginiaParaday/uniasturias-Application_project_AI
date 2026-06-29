from src.application.services.chunk_service import ChunkService

from src.application.services.embedding_service import (
    EmbeddingService,
)


class DocumentProcessingService:
    """
    Procesa un documento jurídico.
    """

    def __init__(self, vector_store, chunk_repository):

        self.chunk_service = ChunkService()

        self.embedding_service = EmbeddingService()

        self.vector_store = vector_store

        self.chunk_repository = chunk_repository

    def process(self, document):

        chunks = self.chunk_service.generate(document)

        for chunk in chunks:

            self.chunk_repository.save(chunk)

            embedding = self.embedding_service.generate(
                chunk
            )

            self.vector_store.add(embedding)