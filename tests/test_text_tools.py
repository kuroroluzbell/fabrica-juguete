"""Unit tests for the toy project's ``slugify`` function."""

import pytest

import text_tools

NON_STRING_MESSAGE = "text must be a string"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hola Mundo", "hola-mundo"),
        ("Árbol de Navidad", "arbol-de-navidad"),
        ("  ¡Hola,   mundo!  ", "hola-mundo"),
        ("ya-esta-bien", "ya-esta-bien"),
        ("", ""),
        ("   ", ""),
        ("---", ""),
        ("a--b", "a-b"),
    ],
)
def test_slugify_normalizes_text(text, expected):
    result = text_tools.slugify(text)

    assert result == expected


@pytest.mark.parametrize("value", [None, 42, b"bytes", ["a"]])
def test_slugify_rejects_non_string_input(value):
    with pytest.raises(TypeError, match=NON_STRING_MESSAGE):
        text_tools.slugify(value)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hola mundo cruel", 3),
        ("  hola \t mundo\ncruel  ", 3),
        ("hola", 1),
        ("", 0),
        ("   ", 0),
    ],
)
def test_count_words_counts_whitespace_separated_words(text, expected):
    result = text_tools.count_words(text)

    assert result == expected


@pytest.mark.parametrize("value", [None, 42, b"bytes", ["a"]])
def test_count_words_rejects_non_string_input(value):
    with pytest.raises(TypeError, match=NON_STRING_MESSAGE):
        text_tools.count_words(value)
