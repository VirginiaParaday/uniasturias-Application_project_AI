from enum import Enum


class DocumentType(Enum):
    CONSTITUCION = "Constitución"
    CODIGO = "Código"
    LEY = "Ley"
    DECRETO = "Decreto"
    DECRETO_LEY = "Decreto Ley"
    DECRETO_REGLAMENTARIO = "Decreto Reglamentario"
    RESOLUCION = "Resolución"
    CIRCULAR = "Circular"
    SENTENCIA = "Sentencia"
    CONCEPTO = "Concepto"