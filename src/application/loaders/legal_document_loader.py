from pathlib import Path

from src.application.mappers.legal_document_mapper import LegalDocumentMapper
from src.application.services.semantic_search_service import (
    SemanticSearchService,
)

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

from src.infrastructure.vector_store.in_memory_vector_store import (
    InMemoryVectorStore,
)

from src.infrastructure.repositories.in_memory.legal_chunk_memory_repository import (
    LegalChunkMemoryRepository,
)


class LegalDocumentLoader:
    """
    Carga documentos jurídicos.
    """

    def __init__(self):

        self.reader = TextFileReader()
        self.parser = YamlFrontMatterParser()
        self.cleaner = TextCleaner()
        self.mapper = LegalDocumentMapper()
        self.chunker = TextChunker()

        self.embedding_generator = EmbeddingGenerator()

        self.vector_store = InMemoryVectorStore()
        self.chunk_repository = LegalChunkMemoryRepository()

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

        print("\n" + "=" * 60)
        print("JUSTIA COLOMBIA")
        print("=" * 60)

        question = input("\nEscribe tu pregunta jurídica:\n> ")

        search_service = SemanticSearchService(self.vector_store)

        result, score = search_service.search(question)

        chunk = self.chunk_repository.find_by_id(result.chunk_id)

        print("\n" + "=" * 60)
        print("RESPUESTA")
        print("=" * 60)

        print(f"Similitud: {score:.4f}")

        print("\nRespuesta:\n")

        print(chunk.content)

        return document