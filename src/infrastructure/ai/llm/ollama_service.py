import requests

from src.config.ai_settings import AISettings


class OllamaService:

    def __init__(self):

        self.url = AISettings.OLLAMA_URL

        self.model = AISettings.MODEL

    def generate(self, prompt):

        try:

            response = requests.post(

                self.url,

                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": AISettings.TEMPERATURE,
                    },
                },

                timeout=120,
            )

            response.raise_for_status()

            return response.json()["response"]

        except Exception as error:

            return f"Error al conectar con Ollama:\n\n{error}"