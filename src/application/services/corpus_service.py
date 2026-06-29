from src.infrastructure.vector_store.in_memory_vector_store import (
    InMemoryVectorStore,
)


class CorpusService:
    """
    Servicio que administra el corpus jurídico.
    """

    def __init__(self):

        self.vector_store = InMemoryVectorStore()