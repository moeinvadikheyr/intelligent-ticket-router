import re


def normalize_text(text: str) -> str:
    """
    Normalize text by lowercasing and standardizing whitespace.
    """
    message_lower = text.lower()
    message_sub = re.sub(r"\s+", " ", message_lower)
    normalized_text = message_sub.strip()
    return normalized_text