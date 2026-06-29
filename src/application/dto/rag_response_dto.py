from dataclasses import dataclass


@dataclass
class RagResponseDTO:

    answer: str

    context: str

    sources: list