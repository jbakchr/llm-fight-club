import time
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

            #
            # Round Header
            #

            print(
                f"\n----- Round {round_number} -----\n"
            )

            #
            # Yoda Speaks
            #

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

            print(
                f"Yoda:\n"
                f"{yoda_response}\n"
            )

            conversation_history += (
                f"\n\nYoda:\n{yoda_response}"
            )

            #
            # Darth Vader Responds
            #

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

            print(
                f"Darth Vader:\n"
                f"{vader_response}"
            )

            conversation_history += (
                f"\n\nDarth Vader:\n{vader_response}"
            )

            #
            # Dynamic Reading Pause
            #

            words = (
                len(yoda_response.split())
                + len(vader_response.split())
            )

            pause_seconds = max(
                2,
                min(8, words / 3.5)
            )

            #
            # Visual Divider Between Rounds
            #

            if round_number < self.rounds:

                print(
                    "\n"
                    + "-" * 50
                )

                time.sleep(pause_seconds)

        return transcript