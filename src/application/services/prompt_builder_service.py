class PromptBuilderService:
    """
    Construye el prompt para el LLM.
    """

    def build(
        self,
        question: str,
        context: str,
    ):

        return f"""
Eres un asistente jurídico colombiano.

Responde únicamente utilizando el contexto suministrado.

Si la respuesta no está en el contexto, responde:

"No encontré información suficiente dentro del corpus jurídico."

========================

CONTEXTO

{context}

========================

PREGUNTA

{question}

========================

RESPUESTA
"""