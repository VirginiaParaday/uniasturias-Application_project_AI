from src.config.settings import Settings

from src.domain.entities.legal_document import LegalDocument

from src.domain.value_objects.document_type import DocumentType
from src.domain.value_objects.legal_area import LegalArea
from src.domain.value_objects.jurisdiction import Jurisdiction
from src.domain.value_objects.document_status import DocumentStatus


class JustIAApplication:

    def run(self):

        document = LegalDocument(
            title="Código Sustantivo del Trabajo",
            document_type=DocumentType.CODIGO,
            legal_area=LegalArea.LABORAL,
            jurisdiction=Jurisdiction.NACIONAL,
            status=DocumentStatus.VIGENTE,
            content="Todo trabajador tiene derecho a vacaciones remuneradas.",
            source="Ministerio de Justicia"
        )

        print("=" * 60)
        print(Settings.APP_NAME)
        print("=" * 60)

        print(document)