from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


@dataclass
class BaseEntity:
    """
    Entidad base del dominio.
    Proporciona un identificador único y campos de auditoría
    para todas las entidades del sistema.
    """

    id: str = field(default_factory=lambda: str(uuid4()), init=False)

    created_at: datetime = field(default_factory=datetime.now, init=False)

    updated_at: datetime = field(default_factory=datetime.now, init=False)