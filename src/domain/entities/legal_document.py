from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


# @dataclass: Python genera automáticamente una representación legible del objeto.
@dataclass # Esta clase solo almacena datos.
class LegalDocument:
    """
    Representa un documento jurídico colombiano.
    """

    title: str
    document_type: str
    topic: str
    content: str
    source: str

    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)