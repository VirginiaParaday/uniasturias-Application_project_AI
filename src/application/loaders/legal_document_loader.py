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

    def load(self, file_path: Path):

        text = self.reader.read(file_path)

        metadata, content = self.parser.parse(text)

        content = self.cleaner.clean(content)

        document = self.mapper.map(metadata, content)

        chunks = self.chunker.chunk(document)

        print("\n" + "=" * 60)
        print("CHUNKS")
        print("=" * 60)

        for chunk in chunks:

            print(f"\nChunk #{chunk.chunk_index}")
            print("-" * 60)
            print(chunk.content)

            vector = self.embedding_generator.generate(
                chunk.content
            )

            embedding = LegalEmbedding(
                chunk_id=chunk.id,
                vector=vector.tolist(),
            )

            self.vector_store.add(embedding)

            print("\nEmbedding generado")
            print(f"Dimensiones: {len(vector)}")

        print("\n" + "=" * 60)
        print("VECTOR STORE")
        print("=" * 60)
        print(
            f"Embeddings almacenados: {len(self.vector_store.get_all())}"
        )

        search_service = SemanticSearchService(
            self.vector_store
        )

        question = "¿Qué dice la ley sobre vacaciones?"

        result, score = search_service.search(question)

        print("\n" + "=" * 60)
        print("BÚSQUEDA SEMÁNTICA")
        print("=" * 60)

        print(f"Pregunta : {question}")
        print(f"Similitud: {score:.4f}")
        print(f"Chunk ID : {result.chunk_id}")

        return document