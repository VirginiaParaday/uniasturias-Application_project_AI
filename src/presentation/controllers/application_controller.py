from src.presentation.console.main_menu import MainMenu
from src.presentation.console.query_view import QueryView
from src.presentation.console.documents_view import DocumentsView
from src.presentation.console.statistics_view import StatisticsView
from src.presentation.console.rebuild_index_view import RebuildIndexView

from src.application.use_cases.query_legal_documents_use_case import (
    QueryLegalDocumentsUseCase,
)

from src.application.services.hybrid_search_service import (
    HybridSearchService,
)


class ApplicationController:
    """
    Controlador principal de la aplicación.
    """

    def __init__(
        self,
        documents,
        vector_store,
        chunk_repository,
        search_service,
    ):

        self.documents = documents
        self.vector_store = vector_store
        self.chunk_repository = chunk_repository

        hybrid = HybridSearchService(
            search_service,
            chunk_repository,
        )

        self.query_use_case = QueryLegalDocumentsUseCase(
            hybrid,
            chunk_repository,
        )

        self.main_menu = MainMenu()

        self.query_view = QueryView()

        self.documents_view = DocumentsView()

        self.statistics_view = StatisticsView()

        self.rebuild_index_view = RebuildIndexView()

    def run(self):

        while True:

            option = self.main_menu.show()

            match option:

                case "1":

                    self.query_view.show(
                        self.query_use_case,
                    )

                case "2":

                    self.documents_view.show(
                        self.documents,
                    )

                case "3":

                    self.statistics_view.show(
                        self.documents,
                        self.chunk_repository,
                        self.vector_store,
                    )

                case "4":

                    self.rebuild_index_view.show()

                case "5":

                    print("\nHasta pronto.")

                    break

                case _:

                    print("\nOpción no válida.")