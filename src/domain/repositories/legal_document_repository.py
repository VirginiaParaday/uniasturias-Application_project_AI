from abc import ABC, abstractmethod

from src.domain.entities.legal_document import LegalDocument


class LegalDocumentRepository(ABC):
    """
    Contract for legal document repositories.
    """

    @abstractmethod
    def save(self, document: LegalDocument) -> None:
        pass

    @abstractmethod
    def find_by_id(self, document_id: str) -> LegalDocument | None:
        pass

    @abstractmethod
    def find_all(self) -> list[LegalDocument]:
        pass

    @abstractmethod
    def delete(self, document_id: str) -> None:
        pass