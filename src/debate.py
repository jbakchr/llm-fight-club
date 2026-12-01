from pathlib import Path

from src.llm import LLM


class Debate:
    def __init__(
        self,
        model: str,
        topic: str,
        rounds: int = 10,
    ):
        self.model = model
        self.topic = topic
        self.rounds = rounds

        self.llm = LLM(model)

        self.yoda_prompt = Path(
            "personas/yoda.txt"
        ).read_text()

        self.vader_prompt = Path(
            "personas/vader.txt"
        ).read_text()

    def run(self):

        transcript = []

        conversation_history = (
            f"Debate Topic: {self.topic}\n\n"
            "Begin the debate."
        )

        for round_number in range(1, self.rounds + 1):

            print(f"\nRound {round_number}")

            # YODA SPEAKS

            yoda_response = self.llm.generate(
                system_prompt=self.yoda_prompt,
                conversation=conversation_history,
            )

            transcript.append(
                {
                    "speaker": "Yoda",
                    "message": yoda_response,
                }
            )

            print(f"\nYoda:\n{yoda_response}")

            conversation_history += (
                f"\n\nYoda:\n{yoda_response}"
            )

            # VADER RESPONDS

            vader_response = self.llm.generate(
                system_prompt=self.vader_prompt,
                conversation=conversation_history,
            )

            transcript.append(
                {
                    "speaker": "Darth Vader",
                    "message": vader_response,
                }
            )

            print(f"\nVader:\n{vader_response}")

            conversation_history += (
                f"\n\nDarth Vader:\n{vader_response}"
            )

        return transcript