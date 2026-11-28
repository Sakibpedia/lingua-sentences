import re

ABBREVIATIONS = frozenset(
    ["mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st",
     "e.g", "i.e", "etc", "vs", "u.s", "u.k", "no"]
)


def split(text: str) -> list[str]:
    """Split text into sentences, keeping abbreviations intact."""
    raw = [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]
    sentences: list[str] = []
    for part in raw:
        if sentences:
            previous = sentences[-1]
            last_word = re.search(r"([A-Za-z.]+)\.$", previous)
            if last_word and last_word.group(1).lower() in ABBREVIATIONS:
                sentences[-1] = previous + " " + part
                continue
        sentences.append(part)
    return sentences
