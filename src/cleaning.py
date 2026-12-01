import re


def clean_response(text: str) -> str:
    """
    Cleans common LLM formatting artifacts while preserving
    the actual content of the response.
    """

    if not text:
        return ""

    text = text.strip()

    #
    # Remove common markdown wrappers
    #

    text = text.replace("**", "")
    text = text.replace("__", "")
    text = text.replace("*", "")
    text = text.replace("_", "")

    #
    # Remove surrounding quotes only
    #

    text = text.strip('"')
    text = text.strip("'")

    #
    # Remove escaped markdown characters
    #

    text = text.replace("\\!", "!")
    text = text.replace('\\"', '"')
    text = text.replace("\\*", "*")

    #
    # Remove speaker prefixes ONLY at start of response
    #
    # Examples:
    #
    #   Yoda: Hello
    #   Vader: Hello
    #   Darth Vader: Hello
    #   Yoda - Hello
    #
    # Will NOT remove:
    #
    #   Vader's pessimism...
    #   Yoda's optimism...
    #

    speaker_pattern = re.compile(
        r"""
        ^
        \s*
        (?:yoda|vader|darth\s+vader)
        \s*
        (?::|-|>)
        \s*
        """,
        re.IGNORECASE | re.VERBOSE,
    )

    text = speaker_pattern.sub("", text)

    #
    # Some models generate:
    #
    # Yoda:**Hello there
    # Vader:**Machines rise
    #

    text = re.sub(
        r"^(?:yoda|vader|darth\s+vader)\s*:\s*",
        "",
        text,
        flags=re.IGNORECASE,
    )

    #
    # Collapse whitespace
    #

    text = re.sub(r"\s+", " ", text)

    #
    # Final cleanup
    #

    return text.strip()
