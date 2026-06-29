from src.domain.entities.legal_chunk import LegalChunk
from src.domain.entities.legal_document import LegalDocument


class TextChunker:
    """
    Divide un documento jurídico en fragmentos.
    """

    def chunk(
        self,
        document: LegalDocument,
        chunk_size: int = 500,
    ) -> list[LegalChunk]:

        chunks = []

        text = document.content

        for index, start in enumerate(range(0, len(text), chunk_size)):

            chunk = LegalChunk(
                document_id=document.id,

                document_title=document.title,

                document_type=document.document_type.value,

                legal_area=document.legal_area.value,

                source=document.source,

                chunk_index=index,

                content=text[start:start + chunk_size],
            )

            chunks.append(chunk)

        return chunks