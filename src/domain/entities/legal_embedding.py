from dataclasses import dataclass

from src.domain.entities.base_entity import BaseEntity


@dataclass
class LegalEmbedding(BaseEntity):
    """
    Representa el embedding de un fragmento jurídico.
    """

    chunk_id: str

    vector: list[float]