from src.domain.entities.legal_chunk import LegalChunk


class LegalChunkMemoryRepository:
    """
    Repositorio en memoria de fragmentos jurídicos.
    """

    def __init__(self):
        self._chunks: list[LegalChunk] = []

    def save(self, chunk: LegalChunk):

        self._chunks.append(chunk)

    def find_by_id(self, chunk_id: str) -> LegalChunk | None:

        for chunk in self._chunks:

            if chunk.id == chunk_id:
                return chunk

        return None

    def find_all(self) -> list[LegalChunk]:

        return self._chunks