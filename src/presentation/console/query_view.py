import time


class QueryView:
    """
    Vista para realizar consultas jurídicas.
    """

    def show(self, query_use_case):

        question = input(
            "\nConsulta jurídica (escriba 'salir' para volver):\n> "
        )

        if question.lower() == "salir":
            return

        start_time = time.perf_counter()

        results = query_use_case.execute(question)

        elapsed_time = time.perf_counter() - start_time

        print("\n" + "=" * 70)
        print("RESULTADOS".center(70))
        print("=" * 70)

        print(f"Tiempo de búsqueda : {elapsed_time:.4f} segundos")

        print("=" * 70)

        for index, result in enumerate(results, start=1):

            print(f"\nRESULTADO #{index}")

            print("-" * 70)

            print(f"Documento : {result.document_title}")

            print(f"Tipo      : {result.document_type}")

            print(f"Área      : {result.legal_area}")

            print(f"Fuente    : {result.source}")

            print(f"Similitud : {result.similarity * 100:.2f}%")

            print("-" * 70)

            print(result.content)

        print("\n" + "=" * 70)