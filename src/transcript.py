from datetime import datetime
from pathlib import Path


class TranscriptWriter:

    @staticmethod
    def save(
        topic: str,
        transcript: list,
    ) -> str:

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        output_file = (
            f"debates/{timestamp}.md"
        )

        lines = []

        lines.append("# LLM Fight Club")
        lines.append("")
        lines.append("## Topic")
        lines.append("")
        lines.append(topic)
        lines.append("")

        for entry in transcript:

            lines.append(
                f"### {entry['speaker']}"
            )

            lines.append("")
            lines.append(entry["message"])
            lines.append("")

        Path(output_file).write_text(
            "\n".join(lines),
            encoding="utf-8",
        )

        return output_file