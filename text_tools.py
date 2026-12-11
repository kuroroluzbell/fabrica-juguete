"""Text helpers for the toy project used to exercise the software factory."""

import re
import unicodedata

NON_STRING_MESSAGE = "text must be a string"
SEPARATOR = "-"
NON_ALPHANUMERIC_PATTERN = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Convert text into a lowercase, accent-free, hyphen-separated slug.

    Args:
        text: Text to convert.

    Returns:
        The slug, with runs of non-alphanumeric characters collapsed into a
        single hyphen and no leading or trailing hyphens. Empty if nothing
        alphanumeric remains.

    Raises:
        TypeError: If ``text`` is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(NON_STRING_MESSAGE)
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_text = decomposed.encode("ascii", "ignore").decode("ascii")
    return NON_ALPHANUMERIC_PATTERN.sub(SEPARATOR, ascii_text.lower()).strip(SEPARATOR)


def count_words(text: str) -> int:
    """Count the words of a text, separated by whitespace.

    Args:
        text: Text whose words are counted.

    Returns:
        The number of whitespace-separated words; zero if the text is empty
        or contains only whitespace.

    Raises:
        TypeError: If ``text`` is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(NON_STRING_MESSAGE)
    return len(text.split())
