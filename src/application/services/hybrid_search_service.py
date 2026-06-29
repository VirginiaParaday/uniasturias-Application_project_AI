from src.application.services.keyword_search_service import (
    KeywordSearchService,
)

from src.application.services.reranking_service import (
    ReRankingService,
)


class HybridSearchService:

    def __init__(
        self,
        semantic_search_service,
        chunk_repository,
    ):

        self.semantic = semantic_search_service

        self.keyword = KeywordSearchService()

        self.reranking = ReRankingService()

        self.chunk_repository = chunk_repository

    def search(self, query):

        semantic_results = self.semantic.search(
            query,
            top_k=10,
        )

        chunks = self.chunk_repository.find_all()

        keyword_results = self.keyword.search(
            query,
            chunks,
        )

        return self.reranking.rerank(
            semantic_results,
            keyword_results,
        )