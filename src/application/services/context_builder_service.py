class ContextBuilderService:
    """
    Construye el contexto que utilizará el LLM.
    """

    def build(self, results):

        context = []

        for result in results:

            chunk = result["chunk"]

            context.append(
                f"""
Documento: {chunk.document_title}

Área: {chunk.legal_area}

Contenido:
{chunk.content}
"""
            )

        return "\n\n".join(context)