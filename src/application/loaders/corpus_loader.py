from pathlib import Path

from src.application.loaders.legal_document_loader import LegalDocumentLoader


class CorpusLoader:
    """
    Carga todos los documentos del corpus.
    """

    def __init__(self):
        self.document_loader = LegalDocumentLoader()

    def load(self, corpus_path: Path):

        documents = []

        for file in corpus_path.rglob("*.txt"):

            print(f"\nCargando: {file.name}")

            document = self.document_loader.load(file)

            documents.append(document)

        return documents