from pathlib import Path

from src.application.mappers.legal_document_mapper import (
    LegalDocumentMapper,
)

from src.application.services.document_processing_service import (
    DocumentProcessingService,
)

from src.infrastructure.document_processing.readers.text_file_reader import (
    TextFileReader,
)

from src.infrastructure.document_processing.parsers.yaml_front_matter_parser import (
    YamlFrontMatterParser,
)

from src.infrastructure.document_processing.cleaners.text_cleaner import (
    TextCleaner,
)


class LegalDocumentLoader:
    """
    Carga un documento jurídico.
    """

    def __init__(self, vector_store, chunk_repository):

        self.reader = TextFileReader()
        self.parser = YamlFrontMatterParser()
        self.cleaner = TextCleaner()
        self.mapper = LegalDocumentMapper()

        self.processing_service = DocumentProcessingService(
            vector_store,
            chunk_repository,
        )

    def load(self, file_path: Path):

        # Leer archivo
        text = self.reader.read(file_path)

        # Separar metadatos y contenido
        metadata, content = self.parser.parse(text)

        # Limpiar contenido
        content = self.cleaner.clean(content)

        # Crear entidad
        document = self.mapper.map(metadata, content)

        # Procesar documento
        self.processing_service.process(document)

        return document