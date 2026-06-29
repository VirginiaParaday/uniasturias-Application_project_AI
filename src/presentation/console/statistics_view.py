class StatisticsView:
    """
    Vista de estadísticas del corpus.
    """

    def show(self, documents, chunk_repository, vector_store):

        print("\n" + "=" * 70)
        print("ESTADÍSTICAS".center(70))
        print("=" * 70)

        print(f"Documentos : {len(documents)}")

        print(f"Chunks     : {len(chunk_repository.find_all())}")

        print(f"Embeddings : {len(vector_store.get_all())}")

        print("=" * 70)