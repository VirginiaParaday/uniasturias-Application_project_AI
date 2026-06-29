from src.config.settings import Settings

from src.domain.entities.legal_document import LegalDocument

from src.domain.value_objects.document_type import DocumentType
from src.domain.value_objects.legal_area import LegalArea
from src.domain.value_objects.jurisdiction import Jurisdiction
from src.domain.value_objects.document_status import DocumentStatus

from src.infrastructure.repositories.in_memory.legal_document_memory_repository import (
    LegalDocumentMemoryRepository,
)


class JustIAApplication:

    def run(self):

        repository = LegalDocumentMemoryRepository()

        document = LegalDocument(
            title="Código Sustantivo del Trabajo",
            document_type=DocumentType.CODIGO,
            legal_area=LegalArea.LABORAL,
            jurisdiction=Jurisdiction.NACIONAL,
            status=DocumentStatus.VIGENTE,
            content="Todo trabajador tiene derecho a vacaciones remuneradas.",
            source="Ministerio de Justicia",
        )

        repository.save(document)

        print("=" * 60)
        print(Settings.APP_NAME)
        print("=" * 60)

        print(f"Documentos cargados: {len(repository.find_all())}")

        print()

        print(repository.find_all()[0])