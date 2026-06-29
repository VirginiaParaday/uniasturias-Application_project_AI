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
                {
                    "chunk": chunk,
                    "score": score,
                }
            )

        return response