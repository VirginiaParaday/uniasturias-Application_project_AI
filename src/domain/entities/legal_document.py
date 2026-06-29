from dataclasses import dataclass

# @dataclass: Python genera automáticamente una representación legible del objeto.
@dataclass # Esta clase solo almacena datos.
class LegalDocument:
    """
    Representa un documento jurídico colombiano.
    """

    id: str
    title: str
    document_type: str
    topic: str
    content: str
    source: str