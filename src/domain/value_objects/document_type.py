from enum import Enum


class DocumentType(Enum):
    """
    Tipos de documentos jurídicos admitidos por JustIA Colombia.
    """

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

    CONCEPTO_JURIDICO = "Concepto Jurídico"

    JURISPRUDENCIA = "Jurisprudencia"

    ACUERDO = "Acuerdo"

    ORDENANZA = "Ordenanza"

    DIRECTIVA = "Directiva"

    AUTO = "Auto"

    ACTO_ADMINISTRATIVO = "Acto Administrativo"

    REGLAMENTO = "Reglamento"

    TRATADO = "Tratado Internacional"