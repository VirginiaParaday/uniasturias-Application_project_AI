from src.application.dto.search_result_dto import SearchResultDTO
from src.application.dto.context_dto import ContextDTO

from src.application.services.context_builder_service import (
    ContextBuilderService,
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

    def execute(self, question):

        search_results = self.hybrid_search.search(question)

        results = []

        for item in search_results:

            embedding = item["embedding"]

            score = item["score"]

            chunk = self.chunk_repository.find_by_id(
                embedding.chunk_id
            )

            results.append(
                SearchResultDTO(
                    document_title=chunk.document_title,
                    document_type=chunk.document_type,
                    legal_area=chunk.legal_area,
                    source=chunk.source,
                    similarity=score,
                    content=chunk.content,
                )
            )

        context = self.context_builder.build(
            [
                {
                    "chunk": self.chunk_repository.find_by_id(
                        item["embedding"].chunk_id
                    )
                }
                for item in search_results
            ]
        )

        return ContextDTO(
            context=context,
            sources=results,
        )