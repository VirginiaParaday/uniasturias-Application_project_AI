from src.infrastructure.document_processing.chunkers.text_chunker import (
    TextChunker,
)


class ChunkService:
    """
    Servicio encargado de generar los chunks de un documento.
    """

    def __init__(self):

        self.chunker = TextChunker()

    def generate(self, document):

        return self.chunker.chunk(document)