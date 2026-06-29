from pathlib import Path

from src.infrastructure.document_processing.readers.text_file_reader import (
    TextFileReader,
)

from src.domain.entities.legal_document import LegalDocument

from src.domain.value_objects.document_type import DocumentType
from src.domain.value_objects.legal_area import LegalArea
from src.domain.value_objects.jurisdiction import Jurisdiction
from src.domain.value_objects.document_status import DocumentStatus


class LegalDocumentLoader:
    """
    Carga documentos jurídicos.
    """

    def __init__(self):
        self.reader = TextFileReader()

    def load(self, file_path: Path) -> LegalDocument:

        content = self.reader.read(file_path)

        return LegalDocument(
            title=file_path.stem.replace("_", " ").title(),
            document_type=DocumentType.CODIGO,
            legal_area=LegalArea.LABORAL,
            jurisdiction=Jurisdiction.NACIONAL,
            status=DocumentStatus.VIGENTE,
            source=str(file_path),
            content=content,
        )