"""Lesson 15.6: count words without sharing state between calls."""


def count_words(text: str) -> dict[str, int]:
    """Return case-insensitive counts of whitespace-separated words."""
    counts: dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    first = count_words("Red red blue")
    second = count_words("red")
    print(first)
    print(second)
