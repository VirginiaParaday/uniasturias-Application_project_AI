from src.domain.entities.legal_document import LegalDocument
from src.domain.repositories.legal_document_repository import (
    LegalDocumentRepository,
)


class LegalDocumentService:
    """
    Servicio encargado de gestionar los documentos jurídicos.
    """

    def __init__(self, repository: LegalDocumentRepository):
        self._repository = repository

    def create_document(self, document: LegalDocument) -> None:
        self._repository.save(document)

    def get_documents(self) -> list[LegalDocument]:
        return self._repository.find_all()

    def get_document_by_id(self, document_id: str) -> LegalDocument | None:
        return self._repository.find_by_id(document_id)

    def delete_document(self, document_id: str) -> None:
        self._repository.delete(document_id)