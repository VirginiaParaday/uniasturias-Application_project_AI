from pathlib import Path

from src.application.mappers.legal_document_mapper import LegalDocumentMapper

from src.infrastructure.document_processing.readers.text_file_reader import (
    TextFileReader,
)

from src.infrastructure.document_processing.parsers.yaml_front_matter_parser import (
    YamlFrontMatterParser,
)


class LegalDocumentLoader:
    """
    Carga documentos jurídicos desde archivos de texto.
    """

    def __init__(self):
        self.reader = TextFileReader()
        self.parser = YamlFrontMatterParser()
        self.mapper = LegalDocumentMapper()

    def load(self, file_path: Path):

        # Leer el archivo
        text = self.reader.read(file_path)

        # Separar metadatos y contenido
        metadata, content = self.parser.parse(text)

        # Convertir a entidad del dominio
        return self.mapper.map(metadata, content)