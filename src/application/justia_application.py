from src.config.settings import Settings
from src.domain.entities.legal_document import LegalDocument


class JustIAApplication:

    def run(self):

        document = LegalDocument(
            id="DOC-001",
            title="Código Sustantivo del Trabajo",
            document_type="Código",
            topic="Derecho Laboral",
            content="Todo trabajador tiene derecho a vacaciones remuneradas.",
            source="Ministerio de Justicia"
        )

        print("=" * 60)
        print(Settings.APP_NAME)
        print("=" * 60)

        print(document)