from sklearn.metrics.pairwise import cosine_similarity

from src.infrastructure.ai.embeddings.embedding_generator import (
    EmbeddingGenerator,
)


class SemanticSearchService:
    """
    Realiza búsquedas semánticas sobre el índice vectorial.
    """

    def __init__(self, vector_store):

        self.embedding_generator = EmbeddingGenerator()

        self.vector_store = vector_store

    def search(self, query: str, top_k: int = 3):

        query_vector = self.embedding_generator.generate(query)

        results = []

        for embedding in self.vector_store.get_all():

            score = cosine_similarity(
                [query_vector],
                [embedding.vector],
            )[0][0]

            results.append(
                {
                    "embedding": embedding,
                    "score": score,
                }
            )

        results.sort(
            key=lambda item: item["score"],
            reverse=True,
        )

        return results[:top_k]