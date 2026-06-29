from pathlib import Path

from src.application.mappers.legal_document_mapper import LegalDocumentMapper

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

    def load(self, file_path: Path):

        text = self.reader.read(file_path)

        metadata, content = self.parser.parse(text)

        content = self.cleaner.clean(content)

        document = self.mapper.map(metadata, content)

        chunks = self.chunker.chunk(document)

        print(f"Documento: {document.title}")
        print(f"Chunks generados: {len(chunks)}")

        return document