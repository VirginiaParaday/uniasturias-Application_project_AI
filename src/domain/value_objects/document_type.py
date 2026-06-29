from enum import Enum


class DocumentType(Enum):
    CONSTITUCION = "Constitución"
    CODIGO = "Código"
    LEY = "Ley"
    DECRETO = "Decreto"
    RESOLUCION = "Resolución"
    SENTENCIA = "Sentencia"
    CONCEPTO = "Concepto"
    CIRCULAR = "Circular"