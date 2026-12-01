from ollama import chat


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
                "temperature": 1.0,
                "num_predict": 20,
            }
        )

        return response["message"]["content"]