from dataclasses import dataclass


@dataclass
class SearchResultDTO:
    """
    Resultado de una búsqueda semántica.
    """

    document_title: str

    document_type: str

    legal_area: str

    source: str

    similarity: float

    content: str