from src.domain.entities.legal_document import LegalDocument

from src.domain.value_objects.document_type import DocumentType
from src.domain.value_objects.legal_area import LegalArea
from src.domain.value_objects.jurisdiction import Jurisdiction
from src.domain.value_objects.document_status import DocumentStatus


class LegalDocumentMapper:
    """
    Convierte metadatos y contenido en una entidad LegalDocument.
    """

    def map(self, metadata: dict, content: str) -> LegalDocument:

        return LegalDocument(
            title=metadata["title"],
            document_type=DocumentType.CODIGO,
            legal_area=LegalArea.LABORAL,
            jurisdiction=Jurisdiction.NACIONAL,
            status=DocumentStatus.VIGENTE,
            source=metadata["source"],
            content=content,
        )