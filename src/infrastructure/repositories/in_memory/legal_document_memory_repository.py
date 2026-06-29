from src.domain.entities.legal_document import LegalDocument
from src.domain.repositories.legal_document_repository import (
    LegalDocumentRepository,
)


class LegalDocumentMemoryRepository(LegalDocumentRepository):
    """
    Implementación en memoria del repositorio de documentos jurídicos.
    Se utiliza durante el desarrollo y las pruebas.
    """

    def __init__(self):
        self._documents: list[LegalDocument] = []

    def save(self, document: LegalDocument) -> None:
        self._documents.append(document)

    def find_by_id(self, document_id: str) -> LegalDocument | None:
        for document in self._documents:
            if document.id == document_id:
                return document
        return None

    def find_all(self) -> list[LegalDocument]:
        return self._documents

    def delete(self, document_id: str) -> None:
        self._documents = [
            document
            for document in self._documents
            if document.id != document_id
        ]