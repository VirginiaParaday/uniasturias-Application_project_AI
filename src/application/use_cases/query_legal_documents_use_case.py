from src.application.dto.search_result_dto import SearchResultDTO
from src.application.dto.rag_response_dto import RagResponseDTO

from src.application.services.context_builder_service import (
    ContextBuilderService,
)

from src.application.services.rag_service import (
    RAGService,
)


class QueryLegalDocumentsUseCase:

    def __init__(
        self,
        hybrid_search_service,
        chunk_repository,
    ):

        self.hybrid_search = hybrid_search_service

        self.chunk_repository = chunk_repository

        self.context_builder = ContextBuilderService()

        self.rag = RAGService()

    def execute(self, question):

        search_results = self.hybrid_search.search(question)

        sources = []

        chunks = []

        for result in search_results:

            embedding = result["embedding"]

            score = result["score"]

            chunk = self.chunk_repository.find_by_id(
                embedding.chunk_id
            )

            chunks.append(
                {
                    "chunk": chunk
                }
            )

            sources.append(

                SearchResultDTO(

                    document_title=chunk.document_title,

                    document_type=chunk.document_type,

                    legal_area=chunk.legal_area,

                    source=chunk.source,

                    similarity=score,

                    content=chunk.content,
                )
            )

        context = self.context_builder.build(chunks)

        answer = self.rag.answer(
            question,
            context,
        )

        return RagResponseDTO(
            answer=answer,
            context=context,
            sources=sources,
        )