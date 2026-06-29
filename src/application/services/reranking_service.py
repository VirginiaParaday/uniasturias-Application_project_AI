class ReRankingService:
    """
    Reordena resultados combinando similitud y palabras clave.
    """

    def rerank(self, semantic_results, keyword_results):

        keyword_scores = {
            item["chunk"].id: item["score"]
            for item in keyword_results
        }

        results = []

        for result in semantic_results:

            embedding = result["embedding"]

            semantic_score = result["score"]

            keyword_score = keyword_scores.get(
                embedding.chunk_id,
                0,
            )

            final_score = semantic_score + (keyword_score * 0.10)

            results.append(
                {
                    "embedding": embedding,
                    "score": final_score,
                }
            )

        results.sort(
            key=lambda x: x["score"],
            reverse=True,
        )

        return results[:3]