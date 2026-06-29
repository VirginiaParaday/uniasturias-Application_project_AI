from datetime import date
from pathlib import Path

from src.domain.entities.legal_document import LegalDocument

from src.domain.value_objects.document_type import DocumentType
from src.domain.value_objects.legal_area import LegalArea
from src.domain.value_objects.jurisdiction import Jurisdiction
from src.domain.value_objects.document_status import DocumentStatus


class LegalDocumentLoader:
    """
    Carga documentos jurídicos desde archivos de texto.
    """

    def load(self, file_path: Path) -> LegalDocument:

        content = file_path.read_text(encoding="utf-8")

        return LegalDocument(
            title=file_path.stem.replace("_", " ").title(),
            document_type=DocumentType.CODIGO,
            legal_area=LegalArea.LABORAL,
            jurisdiction=Jurisdiction.NACIONAL,
            status=DocumentStatus.VIGENTE,
            source=str(file_path),
            language="es",
            country="Colombia",
            version="1.0",
            published_at=date(1950, 3, 5),
            content=content,
        )