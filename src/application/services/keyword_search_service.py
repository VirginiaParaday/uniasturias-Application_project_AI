class KeywordSearchService:
    """
    Búsqueda por coincidencia de palabras clave.
    """

    def search(self, query: str, chunks: list):

        query_words = set(query.lower().split())

        results = []

        for chunk in chunks:

            chunk_words = set(chunk.content.lower().split())

            score = len(query_words.intersection(chunk_words))

            if score > 0:

                results.append(
                    {
                        "chunk": chunk,
                        "score": score,
                    }
                )

        results.sort(
            key=lambda x: x["score"],
            reverse=True,
        )

        return results