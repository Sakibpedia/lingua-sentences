from lingua_sentences import split


def test_simple_two_sentences():
    assert split("Hello there. How are you?") == ["Hello there.", "How are you?"]


def test_abbreviation_does_not_split():
    result = split("Dr. Smith arrived. He was late.")
    assert result == ["Dr. Smith arrived.", "He was late."]


def test_eg_does_not_split():
    result = split("Use a tool, e.g. a hammer. Then hit the nail.")
    assert len(result) == 2


def test_empty_and_whitespace():
    assert split("") == []
    assert split("   ") == []
