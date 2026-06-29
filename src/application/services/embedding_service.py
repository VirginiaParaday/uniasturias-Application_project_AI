from src.domain.entities.legal_embedding import LegalEmbedding

from src.infrastructure.ai.embeddings.embedding_generator import (
    EmbeddingGenerator,
)


class EmbeddingService:
    """
    Servicio encargado de generar embeddings.
    """

    def __init__(self):

        self.embedding_generator = EmbeddingGenerator()

    def generate(self, chunk):

        vector = self.embedding_generator.generate(
            chunk.content
        )

        return LegalEmbedding(
            chunk_id=chunk.id,
            vector=vector.tolist(),
        )