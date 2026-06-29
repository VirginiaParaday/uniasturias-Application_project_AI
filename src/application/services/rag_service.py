from src.application.services.prompt_builder_service import (
    PromptBuilderService,
)

from src.infrastructure.ai.llm.ollama_service import (
    OllamaService,
)


class RAGService:

    def __init__(self):

        self.prompt_builder = PromptBuilderService()

        self.llm = OllamaService()

    def answer(
        self,
        question,
        context,
    ):

        prompt = self.prompt_builder.build(
            question,
            context,
        )

        return self.llm.generate(prompt)