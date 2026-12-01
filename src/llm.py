from ollama import chat

from src.cleaning import clean_response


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
            options={
                # Higher = more creative / weird
                "temperature": 1.3,

                # Strict output limit
                "num_predict": 60,

                # Slightly encourages focused output
                "top_p": 0.95,
            },
        )

        content = response["message"]["content"]

        return clean_response(content)