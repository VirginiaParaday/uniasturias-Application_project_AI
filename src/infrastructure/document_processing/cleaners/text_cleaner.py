import re


class TextCleaner:
    """
    Limpia el texto del documento.
    """

    def clean(self, text: str) -> str:

        # Eliminar espacios múltiples
        text = re.sub(r"\s+", " ", text)

        # Eliminar espacios al inicio y al final
        return text.strip()