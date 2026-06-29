from sklearn.metrics.pairwise import cosine_similarity

from src.infrastructure.ai.embeddings.embedding_generator import (
    EmbeddingGenerator,
)

from src.infrastructure.vector_store.in_memory_vector_store import (
    InMemoryVectorStore,
)


class SemanticSearchService:
    """
    Realiza búsquedas semánticas sobre los embeddings.
    """

    def __init__(self, vector_store: InMemoryVectorStore):

        self.embedding_generator = EmbeddingGenerator()
        self.vector_store = vector_store

    def search(self, query: str):

        query_vector = self.embedding_generator.generate(query)

        best_embedding = None
        best_score = -1

        for embedding in self.vector_store.get_all():

            score = cosine_similarity(
                [query_vector],
                [embedding.vector],
            )[0][0]

            if score > best_score:
                best_score = score
                best_embedding = embedding

        return best_embedding, best_score