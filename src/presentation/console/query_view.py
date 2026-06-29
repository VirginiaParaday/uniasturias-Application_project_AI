import time


class QueryView:

    def show(self, query_use_case):

        question = input(
            "\nConsulta jurídica (salir para volver):\n> "
        )

        if question.lower() == "salir":
            return

        start = time.perf_counter()

        response = query_use_case.execute(question)

        elapsed = time.perf_counter() - start

        print("\n" + "=" * 70)

        print("RESULTADOS")

        print("=" * 70)

        print(f"Tiempo: {elapsed:.4f} segundos")

        print()

        for index, result in enumerate(
            response.sources,
            start=1,
        ):

            print(f"Resultado #{index}")

            print("-" * 70)

            print(f"Documento : {result.document_title}")

            print(f"Tipo      : {result.document_type}")

            print(f"Área      : {result.legal_area}")

            print(f"Fuente    : {result.source}")

            print(f"Similitud : {result.similarity*100:.2f}%")

            print()

            print(result.content)

            print()

        print("=" * 70)

        print("CONTEXTO RAG")

        print("=" * 70)

        print(response.context)