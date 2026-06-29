import time


class QueryView:
    """
    Vista para realizar consultas jurídicas.
    """

    def show(self, search_service, chunk_repository):

        question = input(
            "\nConsulta jurídica (escriba 'salir' para volver):\n> "
        )

        if question.lower() == "salir":
            return

        start_time = time.perf_counter()

        results = search_service.search(question)

        elapsed_time = time.perf_counter() - start_time

        print("\n" + "=" * 70)
        print("RESULTADOS".center(70))
        print("=" * 70)

        print(f"Tiempo de búsqueda : {elapsed_time:.4f} segundos")

        print("=" * 70)

        for index, result in enumerate(results, start=1):

            embedding = result["embedding"]

            score = result["score"]

            chunk = chunk_repository.find_by_id(
                embedding.chunk_id
            )

            print(f"\nRESULTADO #{index}")

            print("-" * 70)

            print(f"Documento : {chunk.document_title}")

            print(f"Tipo      : {chunk.document_type}")

            print(f"Área      : {chunk.legal_area}")

            print(f"Fuente    : {chunk.source}")

            print(f"Similitud : {score * 100:.2f}%")

            print("-" * 70)

            print(chunk.content)

        print("\n" + "=" * 70)