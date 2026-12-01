from ollama import chat

from .cleaning import clean_response


class LLM:
    def __init__(self, model: str):
        self.model = model

    def generate(
        self,
        system_prompt: str,
        conversation: str,
    ) -> str:

        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": conversation,
                },
            ],
        )

        content = response["message"]["content"]

        return clean_response(content)