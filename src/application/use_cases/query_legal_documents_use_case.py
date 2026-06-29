from src.application.dto.search_result_dto import (
    SearchResultDTO,
)


class QueryLegalDocumentsUseCase:
    """
    Caso de uso para consultar documentos jurídicos.
    """

    def __init__(
        self,
        search_service,
        chunk_repository,
    ):

        self.search_service = search_service

        self.chunk_repository = chunk_repository

    def execute(self, question: str):

        results = self.search_service.search(question)

        response = []

        for result in results:

            embedding = result["embedding"]

            score = result["score"]

            chunk = self.chunk_repository.find_by_id(
                embedding.chunk_id
            )

            response.append(
                SearchResultDTO(
                    document_title=chunk.document_title,
                    document_type=chunk.document_type,
                    legal_area=chunk.legal_area,
                    source=chunk.source,
                    similarity=score,
                    content=chunk.content,
                )
            )

        return response