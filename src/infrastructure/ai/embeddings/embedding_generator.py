from sentence_transformers import SentenceTransformer


class EmbeddingGenerator:
    """
    Genera embeddings utilizando Sentence Transformers.
    """

    def __init__(self):

        self.model = SentenceTransformer(
            "paraphrase-multilingual-MiniLM-L12-v2"
        )

    def generate(self, text: str):

        return self.model.encode(text)