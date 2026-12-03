import pytest

def test_addition():
    result = 2 + 3
    assert result == 5


def test_more_assertions():
    language = "Python"
    languages = ["Python", "JavaScript", "TypeScript"]

    assert language == "Python"
    assert language != "Java"
    assert language in languages
    assert len(languages) == 3


@pytest.mark.parametrize(
    "number, expected",
    [
        (2, 4),
        (3, 9),
        (4, 16),
        (5, 25),
    ],
)
def test_square(number, expected):
    assert number * number == expected
