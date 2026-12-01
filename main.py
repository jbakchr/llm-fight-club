from src.debate import Debate
from src.transcript import TranscriptWriter


def main():

    topic = "Will AI help humanity?"

    debate = Debate(
        model="llama3.2",
        topic="Will AI help humanity?",
        rounds=5,
    )

    transcript = debate.run()

    file_path = TranscriptWriter.save(
        topic=topic,
        transcript=transcript,
    )

    print(
        f"\nDebate saved to: {file_path}"
    )


if __name__ == "__main__":
    main()