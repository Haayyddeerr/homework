"""Lesson 15.4: validate that an integer score is between 0 and 100."""


def is_valid_score(score: int) -> bool:
    """Return whether score is in the inclusive range 0..100."""
    return 0 <= score <= 100


if __name__ == "__main__":
    for value in (0, 100, -1, 101):
        print(f"{value} -> {is_valid_score(value)}")
