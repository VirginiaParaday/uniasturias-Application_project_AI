from enum import Enum


class DocumentStatus(Enum):
    VIGENTE = "Vigente"
    DEROGADO = "Derogado"
    MODIFICADO = "Modificado"
    SUSPENDIDO = "Suspendido"