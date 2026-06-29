from src.domain.entities.legal_embedding import LegalEmbedding

from src.infrastructure.document_processing.chunkers.text_chunker import (
    TextChunker,
)

from src.infrastructure.ai.embeddings.embedding_generator import (
    EmbeddingGenerator,
)


class DocumentProcessingService:
    """
    Procesa un documento jurídico.
    """

    def __init__(self, vector_store, chunk_repository):

        self.chunker = TextChunker()
        self.embedding_generator = EmbeddingGenerator()

        self.vector_store = vector_store
        self.chunk_repository = chunk_repository

    def process(self, document):

        chunks = self.chunker.chunk(document)

        for chunk in chunks:

            self.chunk_repository.save(chunk)

            vector = self.embedding_generator.generate(
                chunk.content
            )

            embedding = LegalEmbedding(
                chunk_id=chunk.id,
                vector=vector.tolist(),
            )

            self.vector_store.add(embedding)