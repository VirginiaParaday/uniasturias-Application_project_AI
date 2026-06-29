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

        print("\n" + "=" * 80)
        print("RESPUESTA IA")
        print("=" * 80)

        print(response.answer)

        print("\n" + "=" * 80)
        print("FUENTES")
        print("=" * 80)

        for index, source in enumerate(
            response.sources,
            start=1,
        ):

            print(f"\n{index}.")

            print(f"Documento : {source.document_title}")

            print(f"Tipo      : {source.document_type}")

            print(f"Área      : {source.legal_area}")

            print(f"Fuente    : {source.source}")

            print(f"Similitud : {source.similarity*100:.2f}%")

        print("\nTiempo:", round(elapsed, 3), "segundos")