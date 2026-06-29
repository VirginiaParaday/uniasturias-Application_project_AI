from src.domain.entities.legal_embedding import LegalEmbedding


class InMemoryVectorStore:
    """
    Almacena embeddings en memoria.
    """

    def __init__(self):

        self._embeddings: list[LegalEmbedding] = []

    def add(self, embedding: LegalEmbedding):

        self._embeddings.append(embedding)

    def get_all(self) -> list[LegalEmbedding]:

        return self._embeddings