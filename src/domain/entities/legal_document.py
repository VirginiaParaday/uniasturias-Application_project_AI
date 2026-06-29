from dataclasses import dataclass

from src.domain.entities.base_entity import BaseEntity


# @dataclass: Python genera automáticamente una representación legible del objeto.
@dataclass # Esta clase solo almacena datos.
class LegalDocument(BaseEntity):
    """
    Representa un documento jurídico colombiano.
    """

    title: str
    document_type: str
    topic: str
    content: str
    source: str