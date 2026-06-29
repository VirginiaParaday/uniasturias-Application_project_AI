from dataclasses import dataclass

from src.domain.entities.base_entity import BaseEntity


@dataclass
class LegalChunk(BaseEntity):
    """
    Representa un fragmento de un documento jurídico.
    """

    document_id: str

    document_title: str

    document_type: str

    legal_area: str

    source: str

    chunk_index: int

    content: str