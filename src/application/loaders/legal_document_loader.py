from pathlib import Path

from src.application.mappers.legal_document_mapper import LegalDocumentMapper

from src.domain.entities.legal_embedding import LegalEmbedding

from src.infrastructure.document_processing.readers.text_file_reader import (
    TextFileReader,
)

from src.infrastructure.document_processing.parsers.yaml_front_matter_parser import (
    YamlFrontMatterParser,
)

from src.infrastructure.document_processing.cleaners.text_cleaner import (
    TextCleaner,
)

from src.infrastructure.document_processing.chunkers.text_chunker import (
    TextChunker,
)

from src.infrastructure.ai.embeddings.embedding_generator import (
    EmbeddingGenerator,
)


class LegalDocumentLoader:
    """
    Carga un documento jurídico y lo indexa.
    """

    def __init__(self, vector_store, chunk_repository):

        self.reader = TextFileReader()
        self.parser = YamlFrontMatterParser()
        self.cleaner = TextCleaner()
        self.mapper = LegalDocumentMapper()
        self.chunker = TextChunker()
        self.embedding_generator = EmbeddingGenerator()

        self.vector_store = vector_store
        self.chunk_repository = chunk_repository

    def load(self, file_path: Path):

        text = self.reader.read(file_path)

        metadata, content = self.parser.parse(text)

        content = self.cleaner.clean(content)

        document = self.mapper.map(metadata, content)

        chunks = self.chunker.chunk(document)

        for chunk in chunks:

            self.chunk_repository.save(chunk)

            vector = self.embedding_generator.generate(chunk.content)

            embedding = LegalEmbedding(
                chunk_id=chunk.id,
                vector=vector.tolist(),
            )

            self.vector_store.add(embedding)

        return document